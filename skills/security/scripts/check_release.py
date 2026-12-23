"""Validate a redacted release record locally. No network or deployment."""
import argparse
import json
from pathlib import Path

AREAS = {
    "identity", "data_isolation", "inputs_clients", "transactions_realtime",
    "ai_cost", "supply_chain", "secrets", "infrastructure", "recovery",
    "privacy", "journeys", "monitoring",
}


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key")
        result[key] = value
    return result


def present(value):
    return isinstance(value, str) and bool(value.strip())


def evaluate(record, revision, environment):
    if not isinstance(record, dict) or set(record) != {
        "revision", "environment", "checks", "findings"
    }:
        raise ValueError("invalid record")
    checks = record["checks"]
    findings = record["findings"]
    if not isinstance(checks, dict) or not isinstance(findings, list):
        raise ValueError("invalid sections")
    if set(checks) - AREAS:
        raise ValueError("unknown check")

    blockers = []
    if not present(revision) or record["revision"] != revision:
        blockers.append("revision mismatch")
    if not present(environment) or record["environment"] != environment:
        blockers.append("environment mismatch")
    passed = 0
    for area in sorted(AREAS):
        check = checks.get(area, {})
        if not isinstance(check, dict):
            raise ValueError("invalid check")
        if check.get("status") not in ("pass", "na") or not present(check.get("evidence")):
            blockers.append(area)
        elif check["status"] == "pass":
            passed += 1
    if not passed:
        blockers.append("no verified checks")

    for index, item in enumerate(findings, 1):
        if not isinstance(item, dict) or item.get("severity") not in (
            "critical", "high", "medium", "low"
        ) or item.get("status") not in ("open", "fixed"):
            raise ValueError("invalid finding")
        fields = ["summary", "evidence"]
        if item["status"] == "open":
            fields.extend(["owner", "follow_up"])
            if item["severity"] in ("critical", "high"):
                blockers.append(f"unresolved finding {index}")
        if not all(present(item.get(key)) for key in fields):
            blockers.append(f"incomplete finding {index}")
    return blockers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("--revision", required=True)
    parser.add_argument("--environment", required=True)
    args = parser.parse_args()
    try:
        data = json.loads(args.record.read_text(encoding="utf-8-sig"),
                          object_pairs_hook=unique_pairs)
        blockers = evaluate(data, args.revision, args.environment)
    except (OSError, ValueError, RecursionError):
        parser.error("unreadable or invalid release record")
    if blockers:
        print("HOLD - " + ", ".join(blockers))
        return 1
    print("READY FOR HUMAN REVIEW - record only")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
