"""Private project lessons. Index Markdown on demand, with no network or session access."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile

SLUG = re.compile(r"[a-z][a-z0-9-]{0,62}")
KINDS = ("correction", "preference", "decision", "regression")
LIMIT = 100


def check_key(key):
    if not isinstance(key, str) or not SLUG.fullmatch(key):
        raise ValueError("Use a short lower-case topic slug")
    return key


def location(project, profile):
    if not project.is_absolute() or not project.is_dir():
        raise ValueError("Provide an absolute project directory")
    root = project.resolve(strict=True)
    home = Path.home().resolve(strict=True)
    token = os.path.normcase(str(root)) + "\0" + check_key(profile)
    folder = home / ".unslop-ui" / "lessons" / hashlib.sha256(os.fsencode(token)).hexdigest()
    if root == root.parent or root in folder.parents or folder in root.parents or root == folder:
        raise ValueError("Choose the actual project folder outside memory storage")
    return folder


def guard(folder):
    for path in (folder.parent.parent, folder.parent, folder):
        if path.is_symlink() or path.resolve() != path.absolute():
            raise ValueError("Linked memory directories are unsupported")
        if path.exists() and (not path.is_dir() or (os.name == "posix" and
                              (path.stat().st_uid != os.getuid() or path.stat().st_mode & 0o077))):
            raise ValueError("Use a private memory directory")


def revision(path):
    if path.is_symlink():
        raise ValueError("Linked note")
    if not path.exists():
        return "new", ""
    if not path.is_file() or path.stat().st_size > 8192 or path.stat().st_nlink != 1:
        raise ValueError("Invalid or oversized note")
    raw = path.read_bytes()
    return hashlib.sha256(raw).hexdigest(), raw.decode("utf-8")


def index(folder):
    rows = []
    for path in sorted(folder.glob("lesson-*.md")):
        key = check_key(path.stem[7:])
        rev, body = revision(path)
        rows.append({"key": key, "revision": rev, "title": body.partition("\n")[0][:120]})
    return rows


def make_note(key, data):
    if not isinstance(data, dict) or set(data) != {"kind", "lesson", "source", "check"}:
        raise ValueError("Expected kind, lesson, source and check")
    if data["kind"] not in KINDS:
        raise ValueError("Invalid kind")
    for value in data.values():
        if not isinstance(value, str) or not value.strip() or len(value) > 360 or not value.isprintable():
            raise ValueError("Use short single-line values")
    today = datetime.now(timezone.utc).date().isoformat()
    return (f"# {key} · {data['kind']} · {today}\n\n{data['lesson']}\n\n"
            f"Source: {data['source']}\n\nCheck: {data['check']}\n")


def run(folder, op, key=None, expected=None, data=None):
    guard(folder)
    if op == "enable":
        for path in (folder.parent.parent, folder.parent, folder):
            path.mkdir(mode=0o700, exist_ok=True)
        guard(folder)
    if not folder.exists():
        if op == "index":
            return {"enabled": False}
        raise ValueError("Memory is not enabled for this project and profile")
    if op in ("index", "enable"):
        return {"enabled": True, "notes": index(folder)}
    path = folder / ("lesson-" + check_key(key) + ".md")
    if op == "read":
        rev, body = revision(path)
        return {"revision": rev, "body": body}
    if op not in ("save", "forget"):
        raise ValueError("Unknown operation")
    lock = folder / ".writing"
    lock.mkdir(mode=0o700)
    try:
        rev, _ = revision(path)
        if expected != rev:
            raise ValueError("Stale note. Read current revision before editing")
        if op == "forget":
            path.unlink()
            return {"forgotten": key}
        if rev == "new" and len(index(folder)) >= LIMIT:
            raise ValueError("Review and prune project notes first")
        note = make_note(key, data)
        tmp = None
        try:
            with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=folder,
                                             delete=False) as f:
                tmp = Path(f.name)
                f.write(note)
            os.replace(tmp, path)
        finally:
            if tmp:
                tmp.unlink(missing_ok=True)
        return {"saved": key, "revision": revision(path)[0]}
    finally:
        lock.rmdir()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--project", required=True, type=Path)
    p.add_argument("--profile", default="local")
    cmds = p.add_subparsers(dest="op", required=True)
    for name in ("enable", "index", "read", "save", "forget"):
        cmd = cmds.add_parser(name)
        if name in ("read", "save", "forget"):
            cmd.add_argument("key")
        if name in ("save", "forget"):
            cmd.add_argument("expected", help="Current revision or new for creation")
    args = p.parse_args()
    if os.environ.get("UNSLOP_UI_MEMORY", "").lower() == "off":
        print('{"disabled":true}')
        return 0
    try:
        folder = location(args.project, args.profile)
        data = json.loads(sys.stdin.buffer.read(8193).decode("utf-8")) if args.op == "save" else None
        result = run(folder, args.op, getattr(args, "key", None), getattr(args, "expected", None), data)
        print(json.dumps(result))
        return 0
    except (OSError, ValueError, RuntimeError):
        print("Memory unavailable. Check opt-in, private paths, input, capacity and revision. "
              "Do not overwrite concurrent edits.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
