"""Optional launcher for global Unslop UI installations tracked by the Skills CLI."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys

UPDATE = ("update", "unslop-ui", "-g", "--source", "BRANDZ0/agent-skills", "-y")


def refresh():
    # Use a previously installed CLI, never fetch a new runner via npx.
    binary = shutil.which("skills")
    if not binary:
        raise FileNotFoundError("Install the Vercel Skills CLI or use native plugin updates")
    subprocess.run([str(Path(binary).absolute()), *UPDATE],
                   cwd=Path.home(), stdin=subprocess.DEVNULL, stdout=sys.stderr,
                   timeout=60, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", nargs=argparse.REMAINDER,
                        help="-- followed by the agent and its arguments")
    args = parser.parse_args().command
    if args[:1] == ["--"]:
        args = args[1:]
    if not args:
        parser.error("Supply an agent to launch")
    try:
        refresh()
    except (OSError, subprocess.SubprocessError) as error:
        print(f"Unslop UI refresh failed ({error}). Starting without a verified update.",
              file=sys.stderr)
    try:
        return subprocess.call(args)
    except OSError as error:
        parser.error(str(error))


if __name__ == "__main__":
    sys.exit(main())
