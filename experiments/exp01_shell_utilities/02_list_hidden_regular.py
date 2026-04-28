#!/usr/bin/env python3
"""List hidden and regular directory entries separately using os.listdir()."""

import os
import sys


def main() -> None:
    directory = sys.argv[1] if len(sys.argv) > 1 else "."
    try:
        entries = sorted(os.listdir(directory))
    except OSError as exc:
        print(f"Cannot list {directory}: {exc}")
        raise SystemExit(1)

    hidden = [name for name in entries if name.startswith(".")]
    regular = [name for name in entries if not name.startswith(".")]

    print("Hidden files/directories:")
    print("\n".join(hidden) if hidden else "None")
    print("\nRegular files/directories:")
    print("\n".join(regular) if regular else "None")


if __name__ == "__main__":
    main()
