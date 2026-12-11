#!/usr/bin/env python3
"""flash-log-doctor: diagnose embedded boot/flash logs, offline."""
import argparse
import re
import tomllib
from pathlib import Path

RULES_FILE = Path(__file__).resolve().parent / "rules" / "rules.toml"


def load_rules():
    with open(RULES_FILE, "rb") as f:
        return tomllib.load(f)["rule"]


def diagnose(lines, rules):
    findings = []
    for rule in rules:
        pattern = re.compile(rule["match"], re.IGNORECASE)
        for lineno, line in enumerate(lines, start=1):
            if pattern.search(line):
                findings.append((rule, lineno, line.strip()))
                break
    return sorted(findings, key=lambda f: f[0]["confidence"], reverse=True)


def main():
    parser = argparse.ArgumentParser(description="Diagnose an embedded boot/flash log.")
    parser.add_argument("logfile", help="path to the log file")
    args = parser.parse_args()

    text = Path(args.logfile).read_text(encoding="utf-8", errors="replace")
    findings = diagnose(text.splitlines(), load_rules())

    if not findings:
        print("No known problem found in this log.")
        return

    for rule, lineno, evidence in findings:
        print(f"[{rule['confidence']:.0%}] {rule['title']}")
        print(f"  line {lineno}: {evidence}")
        for fix in rule["fix"]:
            print(f"  -> {fix}")
        print()


if __name__ == "__main__":
    main()