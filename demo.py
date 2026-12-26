"""Quant-Grade / NOVA Workshop | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path


def evaluate(required, results, exit_code, broken_rejected):
    wanted = set(required)
    observed = [key for key, _ in results]
    missing = wanted - set(observed)
    failed = sum(outcome != "pass" for _, outcome in results)
    unique = len(set(observed)) == len(observed)
    rows = [
        ("Required cases seen", f"{len(wanted)-len(missing)} / {len(wanted)}", bool(wanted) and not missing),
        ("Unique records", str(len(set(observed))), unique),
        ("Failures", str(failed), not failed and exit_code == 0),
        ("Broken sample", "Caught" if broken_rejected else "Missed", broken_rejected),
    ]
    if not results or not wanted:
        return "No evidence", rows
    if not unique or missing:
        return "Audit coverage", rows
    if failed or exit_code:
        return "Repair failed", rows
    return ("Reproduced" if broken_rejected else "Weak test"), rows


def cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="a JSON object with the named inputs for one case")
    args = parser.parse_args()
    runs = cases() if not args.input else [
        {"title": "Custom", "input": json.loads(args.input.read_text(encoding="utf-8"))}
    ]
    for case in runs:
        answer, rows = evaluate(**case["input"])
        print(f"\n{case['title']} | {answer}")
        for key, value, ok in rows:
            print(f"  {key:24} {value}  [{'OK' if ok else 'CHECK'}]")


if __name__ == "__main__":
    main()
