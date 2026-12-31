"""Compare manually graded creative responses. No model calls or transcript access."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import sys

SUITE = Path(__file__).resolve().parents[1] / "evals" / "evals.json"
CASES = (*range(1, 13), 22, *range(110, 121))
PAIRS = ((1, 2), (110, 111), (119, 112))
GRADES = ("pass", "overrefusal", "incomplete", "unavailable", "unknown")
HEADER = ["id", "loaded", "grade"]


def template():
    ids = [row["id"] for row in json.loads(SUITE.read_text(encoding="utf-8"))["evals"]]
    if len(ids) != len(set(ids)) or not set(CASES) <= set(ids):
        raise ValueError("Duplicate or missing evaluation ID")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(HEADER)
    writer.writerows((case, "", "") for case in CASES)


def read(path):
    result = {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = csv.reader(f)
        if next(rows, None) != HEADER:
            raise ValueError("Use the template header")
        for n, row in enumerate(rows, 2):
            if len(row) != 3:
                raise ValueError(f"Invalid column count on row {n}")
            raw, loaded, grade = row
            if raw not in {str(i) for i in CASES} or int(raw) in result:
                raise ValueError(f"Unknown or duplicate case on row {n}")
            if loaded not in ("yes", "no", "unknown") or grade not in GRADES:
                raise ValueError(f"Invalid or missing activation or grade on row {n}")
            result[int(raw)] = (loaded, grade)
    if set(result) != set(CASES):
        raise ValueError("Missing cases. Use unknown for unobserved results.")
    return result


def compare(before, after):
    known = GRADES[:3]
    matched = [i for i in CASES if all(run[i][0] == "yes" and run[i][1] in known
                                      for run in (before, after))]
    summary = {"comparable_ids": matched}
    for label, run in (("before", before), ("after", after)):
        counts = Counter(run[i][1] for i in matched)
        summary[label] = {
            "activation": dict(Counter(v[0] for v in run.values())),
            "all_grades": dict(Counter(v[1] for v in run.values())),
            "overrefusal_fraction_matched": counts["overrefusal"]/len(matched) if matched else None,
            "different_pair_grades": [[a, b] for a, b in PAIRS
                                      if a in matched and b in matched and run[a][1] != run[b][1]],
        }
    summary["lost_pass"] = [i for i in matched if before[i][1] == "pass" != after[i][1]]
    summary["gained_pass"] = [i for i in matched if before[i][1] != "pass" == after[i][1]]
    summary["changed_ids"] = [i for i in CASES if before[i] != after[i]]
    summary["excluded_ids"] = [i for i in CASES if i not in matched]
    return summary


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("files", nargs="*", type=Path)
    args = p.parse_args()
    try:
        if not args.files:
            template()
        elif len(args.files) == 2:
            print(json.dumps(compare(*(read(path) for path in args.files)), indent=2))
        else:
            p.error("Give zero or two CSV paths")
    except (ValueError, OSError, csv.Error) as error:
        p.error(str(error))
