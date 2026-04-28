#!/usr/bin/env python3
"""Simulate basic grep and wc command functionality."""

from pathlib import Path
import argparse
import re


def grep(pattern: str, file_path: Path, ignore_case: bool) -> None:
    flags = re.IGNORECASE if ignore_case else 0
    regex = re.compile(pattern, flags)
    for number, line in enumerate(file_path.read_text().splitlines(), start=1):
        if regex.search(line):
            print(f"{number}: {line}")


def wc(file_path: Path) -> None:
    data = file_path.read_bytes()
    text = data.decode(errors="ignore")
    lines = text.count("\n")
    words = len(text.split())
    print(f"{lines:8d} {words:8d} {len(data):8d} {file_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="grep/wc simulator")
    subparsers = parser.add_subparsers(dest="command", required=True)

    grep_parser = subparsers.add_parser("grep")
    grep_parser.add_argument("pattern")
    grep_parser.add_argument("file", type=Path)
    grep_parser.add_argument("-i", "--ignore-case", action="store_true")

    wc_parser = subparsers.add_parser("wc")
    wc_parser.add_argument("file", type=Path)

    args = parser.parse_args()
    if args.command == "grep":
        grep(args.pattern, args.file, args.ignore_case)
    elif args.command == "wc":
        wc(args.file)


if __name__ == "__main__":
    main()
