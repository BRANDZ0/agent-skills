"""Check a project regression report against an independent case list. No engine access."""
import argparse
import csv
from pathlib import Path


def read(path, required):
    with path.open(encoding="utf-8-sig", newline="") as src:
        reader = csv.DictReader(src, strict=True)
        fields = reader.fieldnames or []
        if len(fields) != len(set(fields)) or not set(required.split()) <= set(fields):
            raise ValueError(f"{path} needs unique columns including {required}")
        rows = {}
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"{path} malformed row at line {reader.line_num}")
            row = {key: value.strip() for key, value in row.items()}
            key = row["id"]
            if not key or key in rows or not row["scenario"] or not row["systems"]:
                raise ValueError(f"{path} missing case data or duplicate ID at line {reader.line_num}")
            rows[key] = row
        if not rows:
            raise ValueError(f"{path} has no cases")
        return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", type=Path)
    parser.add_argument("report", type=Path)
    parser.add_argument("--build", required=True)
    parser.add_argument("--systems", nargs="+", help="Exact tags for partial review only")
    args = parser.parse_args()
    if not args.build.strip() or args.cases.resolve() == args.report.resolve():
        parser.error("Use separate baseline and report files and a nonempty build ID")
    try:
        cases = read(args.cases, "id systems scenario")
        results = read(args.report, "id systems scenario status build evidence")
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))
    tags = set(args.systems or [])
    unknown = tags - {tag for row in cases.values() for tag in row["systems"].split()}
    if unknown:
        parser.error(f"Unknown systems {sorted(unknown)}")
    extra = results.keys() - cases.keys()
    if extra:
        parser.error(f"Unregistered cases {sorted(extra)}")
    count = passed = 0
    for key, case in cases.items():
        if tags and tags.isdisjoint(case["systems"].split()):
            continue
        count += 1
        row = results.get(key)
        if row is None:
            reason = "missing result"
        elif any(row[k] != case[k] for k in ("scenario", "systems")):
            reason = "case changed"
        elif row["status"] != "verified":
            reason = row["status"] or "pending"
        elif row["build"] != args.build:
            reason = "stale build"
        elif not row["evidence"] or row["evidence"].lower() in {"todo", "pending", "-", "n/a", "none"}:
            reason = "missing evidence reference"
        else:
            passed += 1
            continue
        print(f"{key} [{reason}] {case['scenario']}")
    scope = "PARTIAL" if tags else "FULL"
    print(f"{scope} report: {passed}/{count} documented, {count-passed} remaining. Evidence contents require review.")
    return int(passed != count)


if __name__ == "__main__":
    raise SystemExit(main())
