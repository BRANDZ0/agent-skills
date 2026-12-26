"""Compare single-stream CSV frame intervals. Exit 0 within chosen limits, 1 over, 2 invalid."""
import argparse
import csv
import json
import math
import sys


def positive(value):
    value = float(value)
    if not math.isfinite(value) or value <= 0:
        raise ValueError("expected a finite positive number")
    return value


def intervals(path, column):
    values = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = csv.DictReader(f, strict=True)
        fields = rows.fieldnames or []
        if column not in fields or len(fields) != len(set(fields)):
            raise ValueError(f"{path}: missing {column} or duplicate headers")
        streams = set()
        for row in rows:
            if None in row or None in row.values():
                raise ValueError(f"{path}:{rows.line_num}: malformed row")
            streams.add(tuple(row.get(k) for k in ("Application", "ProcessID", "SwapChainAddress")))
            if len(streams) > 1:
                raise ValueError(f"{path}: select one application, process and swap chain")
            try:
                values.append(positive(row[column]))
            except ValueError:
                raise ValueError(f"{path}:{rows.line_num}: expected a positive interval in ms") from None
    if not values:
        raise ValueError(f"{path}: empty capture")
    return values


def summarize(values, budget, hitch):
    ordered = sorted(values)
    n = len(values)
    total = math.fsum(values)
    longest = run = 0
    for ms in values:
        run = run + 1 if ms > budget else 0
        longest = max(longest, run)
    result = dict(frames=n, seconds=total / 1000, mean_fps=1000*n/total,
                  max_ms=ordered[-1], worst_frame_1based=values.index(ordered[-1])+1,
                  over_budget_pct=100*sum(ms > budget for ms in values)/n,
                  consecutive_over_budget=longest, hitch_frames=sum(ms >= hitch for ms in values))
    for p in (50, 95, 99):
        result[f"p{p}_ms"] = ordered[(p*n-1)//100]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture")
    parser.add_argument("--baseline")
    parser.add_argument("--column", default="frame_ms")
    parser.add_argument("--fps", type=positive, required=True)
    parser.add_argument("--p99-ms", type=positive)
    parser.add_argument("--hitch-ms", type=positive)
    parser.add_argument("--max-hitches", type=int, default=0)
    parser.add_argument("--max-regression-pct", type=float, help="relative p99 increase vs baseline")
    parser.add_argument("--min-seconds", type=positive)
    args = parser.parse_args()
    regression = args.max_regression_pct
    if args.max_hitches < 0 or (regression is not None and (
            not args.baseline or not math.isfinite(regression) or regression < 0)):
        parser.error("use nonnegative limits and supply a baseline for regression checks")
    budget = 1000 / args.fps
    hitch = args.hitch_ms or 2 * budget
    cap = args.p99_ms or budget
    failures, warnings = [], []
    report = dict(column=args.column, budget_ms=budget, p99_limit_ms=cap,
                  hitch_ms=hitch, max_hitches=args.max_hitches, failures=failures, warnings=warnings)
    for name, path in (("current", args.capture), ("baseline", args.baseline)):
        if not path:
            continue
        stats = summarize(intervals(path, args.column), budget, hitch)
        report[name] = stats
        if stats["frames"] < 1000:
            warnings.append(f"{name}: fewer than 1000 frames, collect a longer sample for p99")
        if args.min_seconds and stats["seconds"] < args.min_seconds:
            failures.append(f"{name} shorter than minimum duration")
    now = report["current"]
    if now["p99_ms"] > cap:
        failures.append("p99 above limit")
    if now["hitch_frames"] > args.max_hitches:
        failures.append("hitch count above limit")
    if args.baseline:
        before = report["baseline"]
        change = 100*(now["p99_ms"] - before["p99_ms"])/before["p99_ms"]
        report["p99_change_pct"] = change
        if regression is not None and change > regression:
            failures.append("p99 regression above limit")
        if abs(now["seconds"] - before["seconds"]) > 0.05*before["seconds"]:
            warnings.append("durations differ by over 5%, check route and compare hitch rates")
    print(json.dumps(report, indent=2, allow_nan=False))
    return int(bool(failures))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, OverflowError, csv.Error) as exc:
        print(exc, file=sys.stderr)
        sys.exit(2)
