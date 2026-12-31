"""Local Git marketplace smoke test using a disposable Codex home and no model."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
import sys

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = "unslop-ui@brandz0-skills"


def smoke(home):
    source = home / "fixture.git"
    codex = home / ".codex"
    codex.mkdir()
    env = dict(os.environ, HOME=str(home), USERPROFILE=str(home), CODEX_HOME=str(codex),
               GIT_CONFIG_GLOBAL=str(home / ".gitconfig"), GIT_CONFIG_NOSYSTEM="1",
               GIT_ALLOW_PROTOCOL="file", GIT_TERMINAL_PROMPT="0")
    for key in ("OPENAI_API_KEY", "CODEX_API_KEY", "GIT_DIR", "GIT_WORK_TREE",
                "GIT_INDEX_FILE", "GIT_CONFIG_COUNT"):
        env.pop(key, None)

    def run(*args):
        return subprocess.check_output(args, cwd=home, env=env, text=True, timeout=30)

    def git(*args):
        return run("git", "-C", str(source), *args)

    manifest = Path(".claude-plugin/marketplace.json")
    market = json.loads((ROOT / manifest).read_text(encoding="utf-8"))
    market["plugins"] = [p for p in market["plugins"] if p["name"] == "unslop-ui"]
    (source / manifest).parent.mkdir(parents=True)
    (source / manifest).write_text(json.dumps(market), encoding="utf-8")
    shutil.copytree(ROOT / "skills/unslop-ui", source / "skills/unslop-ui",
                    ignore=shutil.ignore_patterns("__pycache__"))
    git("init", "-q", "-b", "main")
    git("config", "user.name", "Test")
    git("config", "user.email", "test@example.invalid")
    git("config", "--global", f"url.{source.as_uri()}.insteadOf",
        "https://github.com/BRANDZ0/agent-skills.git")
    marker = source / "skills/unslop-ui/refresh-fixture.txt"
    marker.write_text("first", encoding="utf-8")
    git("add", ".")
    git("commit", "-qm", "first")
    run("codex", "plugin", "marketplace", "add", "BRANDZ0/agent-skills")
    plugin = json.loads(run("codex", "plugin", "add", PLUGIN, "--json"))
    installed = Path(plugin["installedPath"]) / marker.name
    if installed.read_text(encoding="utf-8") != "first":
        raise RuntimeError("First version missing")
    entry = installed.parent / ".codex-plugin/skills/unslop-ui/SKILL.md"
    checker = (entry.parent / "../../../scripts/check_updates.py").resolve()
    if ("../../../scripts/check_updates.py" not in entry.read_text(encoding="utf-8")
            or checker != installed.parent / "scripts/check_updates.py"):
        raise RuntimeError("Check Codex entry and update helper path")
    disabled = subprocess.check_output(
        [sys.executable, "-I", str(checker)], cwd=home, text=True, timeout=10,
        env=dict(env, UNSLOP_UI_UPDATE_CHECK="off"))
    if json.loads(disabled)["status"] != "disabled":
        raise RuntimeError("Update opt-out failed")
    marker.write_text("second", encoding="utf-8")
    git("commit", "-qam", "second")
    with subprocess.Popen(["codex", "app-server"], cwd=home, env=env, text=True,
                          stdin=subprocess.PIPE, stdout=subprocess.DEVNULL) as process:
        try:
            for message in [
                dict(method="initialize", id=1, params=dict(clientInfo=dict(name="smoke", version="1"))),
                dict(method="initialized", params={}),
            ]:
                print(json.dumps(message), file=process.stdin, flush=True)
            for _ in range(120):
                if process.poll() is not None:
                    raise RuntimeError("App server exited")
                try:
                    if installed.read_text(encoding="utf-8") == "second":
                        print("Installed plugin refreshed on startup without manual upgrade")
                        return
                except FileNotFoundError:
                    pass
                time.sleep(.1)
            raise RuntimeError("Startup refresh was not observed on this client")
        finally:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp:
        smoke(Path(temp).resolve())
