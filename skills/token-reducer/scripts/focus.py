"""Read a local text file in summary, literal search, or line-range mode."""
import argparse
import heapq
import re
import sys
from collections import deque
from pathlib import Path

SIGNAL = re.compile(
    r"\b(errors?|fatal|fail(?:ed|ure|ures)?|warn(?:ing)?s?|skipped|skip|"
    r"passed|panic|traceback|exception|timeout|assertionerror)\b", re.I
)
FAILURE = re.compile(r"\b(errors?|fatal|fail(?:ed|ure|ures)?|panic|traceback|exception|timeout|assertionerror)\b", re.I)
ANSI = re.compile(r"\x1b\[[0-9;]*m")


def lines(path):
    with path.open("rb") as source:
        encoding = "utf-16" if source.read(2) in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"
    with path.open(encoding=encoding, errors="backslashreplace") as source:
        for number, line in enumerate(source, 1):
            yield number, line.rstrip("\n")


def summary(rows, limit):
    groups = {}
    small = []
    size = 0
    ordinary = deque()
    tail = deque(maxlen=3)
    total = hits = overflow = 0
    for total, line in rows:
        size += len(line) + 1
        if size <= 240:
            small.append(line)
        tail.append((total, line))
        key = ANSI.sub("", line)
        if not SIGNAL.search(key):
            continue
        hits += 1
        if key in groups:
            groups[key][1] += 1
            groups[key][2] = total
            continue
        failure = FAILURE.search(key)
        if len(groups) == limit:
            if not failure or not ordinary:
                overflow += 1
                continue
            # Keep late failures visible even after many distinct warnings.
            overflow += groups.pop(ordinary.pop())[1]
        groups[key] = [total, 1, total]
        if not failure:
            ordinary.append(key)
    if total and size <= 240 and total <= 3 and total <= limit:
        print("\n".join(small))
        return
    print(f"{total} lines | {hits} signal lines | {overflow} unlisted occurrences")
    for key, (first, count, last) in groups.items():
        print(f"L{first} x{count} last=L{last} | {key[:240]}{' [clipped]' if len(key)>240 else ''}")
    for number, line in tail:
        if ANSI.sub("", line) not in groups:
            print(f"L{number} | {line[:240]}{' [clipped]' if len(line)>240 else ''}")


def rank(rows, terms, limit):
    """Keep a bounded set of lines matching the most distinct literal terms."""
    terms = {term.casefold() for term in terms}
    best = []
    hits = 0
    for number, line in rows:
        folded = line.casefold()
        score = sum(term in folded for term in terms)
        if not score:
            continue
        hits += 1
        candidate = (score, -number, line)
        if len(best) < limit:
            heapq.heappush(best, candidate)
        else:
            heapq.heappushpop(best, candidate)
    for score, negative_number, line in sorted(best, reverse=True):
        print(f"L{-negative_number} [{score}/{len(terms)}] {line[:240]}{' [clipped]' if len(line)>240 else ''}")
    print(f"{len(best)} of {hits} matching lines")


def search(rows, query, start, limit):
    hits = 0
    resume = None
    needle = query.casefold()
    for number, line in rows:
        if number < start:
            continue
        pos = line.casefold().find(needle)
        if pos < 0:
            continue
        hits += 1
        if hits > limit:
            resume = resume or number
            continue
        left = max(0, pos - 80)
        right = left + 240
        print(f"L{number} | {'[...]' if left else ''}{line[left:right]}{'[...]' if right<len(line) else ''}")
    print(f"{hits} matching lines from L{start}")
    if resume:
        print(f"Continue with --start {resume}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--find", help="case-insensitive literal")
    mode.add_argument("--rank", nargs="+", metavar="TERM", help="rank by distinct literal matches")
    mode.add_argument("--lines", nargs=2, type=int, metavar=("FIRST", "LAST"))
    parser.add_argument("--start", type=int, default=1, help="first search line")
    parser.add_argument("--limit", type=int, default=12, help="groups or matches per preview")
    args = parser.parse_args()
    if min(args.limit, args.start) < 1 or args.find == "" or any(not t.strip() for t in args.rank or []):
        parser.error("use positive limits and a nonempty query")
    if args.start != 1 and args.find is None:
        parser.error("--start requires --find")
    if not args.path.is_file():
        parser.error("expected a regular file")
    rows = lines(args.path)
    if args.lines:
        first, last = args.lines
        if first < 1 or last < first:
            parser.error("expected 1 <= FIRST <= LAST")
        seen = 0
        for number, line in rows:
            seen = number
            if number >= first:
                print(f"L{number} | {line}")
            if number == last:
                break
        if seen < last:
            parser.error(f"file ends at L{seen}")
    elif args.find:
        search(rows, args.find, args.start, args.limit)
    elif args.rank:
        rank(rows, args.rank, args.limit)
    else:
        summary(rows, args.limit)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        main()
    except OSError as error:
        sys.exit(str(error))
