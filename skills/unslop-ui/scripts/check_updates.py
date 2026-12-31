"""Read-only Unslop UI update notices. No host hooks, installers or project scans."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
from http.client import HTTPException
import tempfile
import time
from urllib.request import build_opener, HTTPRedirectHandler, Request

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "skills/unslop-ui/"
API = "https://api.github.com/repos/BRANDZ0/agent-skills/"
WEB = "https://github.com/BRANDZ0/agent-skills/"
DAY = 86400


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def fetch(path):
    req = Request(API + path, headers={"User-Agent": "unslop-ui-update-check"})
    with build_opener(NoRedirect).open(req, timeout=3) as response:
        data = response.read(6000001)
    if len(data) > 6000000:
        raise ValueError("response too large")
    return json.loads(data)


def snapshot(root):
    # Only fingerprint public skill payload formats. Never follow a symlink.
    result = {}
    for folder in ("scripts", "references", "hooks", "evals", ".codex-plugin", ".claude-plugin", ""):
        parent = root / folder
        if parent.is_symlink() or not parent.is_dir():
            continue
        for base, dirs, files in os.walk(parent, followlinks=False):
            dirs[:] = [d for d in dirs if not d.startswith((".", "__"))] if folder else []
            for name in files:
                path = Path(base) / name
                if not payload(path.relative_to(root).as_posix()) or path.is_symlink() or not path.is_file():
                    continue
                data = path.read_bytes().replace(b"\r\n", b"\n")
                blob = b"blob %d\0" % len(data) + data
                result[path.relative_to(root).as_posix()] = hashlib.sha1(blob, usedforsecurity=False).hexdigest()
    return result


def payload(name):
    return name == "SKILL.md" or (name.startswith(("scripts/", "references/", "hooks/", "evals/",
                                                  ".codex-plugin/", ".claude-plugin/"))
                                  and name.endswith((".md", ".py", ".json", ".js", ".sh", ".ts")))


def remote_tree(sha, get, historical=False):
    tree = get("git/trees/" + sha + "?recursive=1")
    if tree["truncated"]:
        raise ValueError("incomplete tree")
    result = {}
    for item in tree["tree"]:
        if item["type"] == "blob" and item["mode"] != "120000" and item["path"].startswith(PREFIX):
            name = item["path"][len(PREFIX):]
            if payload(name):
                result[name] = item["sha"]
    if "SKILL.md" not in result or (not historical and "scripts/check_updates.py" not in result):
        raise ValueError("missing release files")
    return result


def cache_key(root):
    # Claude may rotate version directories. Separate host profiles and loose copies.
    if root.parent.parts[-4:] == ("plugins", "cache", "brandz0-skills", "unslop-ui"):
        root = root.parent
    return hashlib.sha256(str(root).encode()).hexdigest()[:20]


def inspect(local, get, previous=None, prior_install=None):
    commits = get("commits?sha=main&path=skills%2Funslop-ui&per_page=30")
    if not isinstance(commits, list) or not commits:
        raise ValueError("missing history")
    ids = [c["sha"] for c in commits]
    if not all(re.fullmatch("[0-9a-f]{40}", s) for s in ids):
        raise ValueError("invalid revision")
    head = ids[0]
    # An earlier exact snapshot speeds up checks after several pushes.
    if previous == head:
        return {"status": "current", "latest": head}
    current = remote_tree(head, get)
    refreshed = current == local
    if refreshed:
        if prior_install not in ids or prior_install == head:
            return {"status": "current", "latest": head}
        previous = prior_install
    index = ids.index(previous) if previous in ids else None
    if index is None:
        for i in range(1, min(5, len(ids))):
            if remote_tree(ids[i], get, historical=True) == local:
                index = i
                break
    changed = sorted(k for k in set(current) | set(local) if current.get(k) != local.get(k))
    result = dict(latest=head, status="available" if index else "different",
                  changed=changed[:10], count=len(changed), review=WEB + "commits/main/" + PREFIX)
    if index:
        result.update(installed=ids[index], review=WEB + "compare/" + ids[index] + "..." + head)
    titles = []
    for c in commits[:index or 3]:
        title = " ".join(c["commit"]["message"].split())[:150]
        if title and title not in titles:
            titles.append(title)
        if len(titles) == 4:
            break
    result["untrusted_commit_summaries"] = titles
    if refreshed:
        result = dict(status="refreshed", latest=head, previous=previous,
                      review=result["review"], untrusted_commit_summaries=titles)
    return result


def save(path, value):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as f:
        json.dump(value, f)
    os.replace(f.name, path)


def run(root, path, get, now, force=False):
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(state, dict):
            state = {}
    except (OSError, ValueError):
        state = {}
    if not force and 0 <= now - state.get("checked", -DAY) < DAY:
        return {"status": "cached"}
    local = snapshot(root)
    fingerprint = hashlib.sha256(json.dumps(local, sort_keys=True).encode()).hexdigest()
    if state.get("fingerprint") != fingerprint:
        prior = state.get("matched") or state.get("prior")
        state = {"fingerprint": fingerprint, "prior": prior}
    else:
        prior = state.get("prior")
    state["checked"] = now
    save(path, state)
    result = inspect(local, get, state.get("matched"), prior)
    if result["status"] in {"current", "refreshed"}:
        state.pop("prior", None)
        state["matched"] = result["latest"]
    elif result["status"] == "available":
        state["matched"] = result["installed"]
        if state.get("notified") == result["latest"] and not force:
            return {"status": "already_notified"}
        state["notified"] = result["latest"]
    elif state.get("notified") == result["latest"] and not force:
        return {"status": "already_notified"}
    else:
        state["notified"] = result["latest"]
    save(path, state)
    return result


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--now", action="store_true", help="explicitly requested recheck")
    args = cli.parse_args()
    try:
        if os.environ.get("UNSLOP_UI_UPDATE_CHECK", "").lower() in {"off", "0", "false"}:
            result = {"status": "disabled"}
        else:
            key = cache_key(ROOT)
            cache = Path.home() / ".cache" / "unslop-ui" / (key + ".json")
            result = run(ROOT, cache, fetch, time.time(), args.now)
    except (HTTPException, OSError, ValueError, TypeError, KeyError, RuntimeError, AttributeError, IndexError):
        result = {"status": "unavailable"}
    print(json.dumps(result, ensure_ascii=True))
