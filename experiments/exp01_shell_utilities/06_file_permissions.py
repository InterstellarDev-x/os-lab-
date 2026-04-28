#!/usr/bin/env python3
"""View and modify file permissions using os.chmod()."""

from pathlib import Path
import argparse
import os
import stat


def describe(path: Path) -> None:
    mode = path.stat().st_mode
    print(f"File: {path}")
    print(f"Symbolic: {stat.filemode(mode)}")
    print(f"Octal: {oct(stat.S_IMODE(mode))[2:].zfill(3)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="View or modify permissions")
    parser.add_argument("file", type=Path)
    parser.add_argument("mode", nargs="?", help="octal mode such as 644 or 755")
    args = parser.parse_args()

    if args.mode:
        os.chmod(args.file, int(args.mode, 8))
        print(f"Updated permissions to {args.mode}")
    describe(args.file)


if __name__ == "__main__":
    main()
