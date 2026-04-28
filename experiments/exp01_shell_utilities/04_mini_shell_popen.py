#!/usr/bin/env python3
"""Create a mini shell using subprocess.Popen()."""

from pathlib import Path
import os
import shlex
import subprocess


def main() -> None:
    print("Mini shell. Built-ins: cd, exit. External commands run through Popen.")
    while True:
        try:
            line = input(f"{Path.cwd()} $ ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not line:
            continue
        if line == "exit":
            break

        parts = shlex.split(line)
        if parts[0] == "cd":
            try:
                os.chdir(Path(parts[1] if len(parts) > 1 else "~").expanduser())
            except OSError as exc:
                print(f"cd: {exc}")
            continue

        try:
            process = subprocess.Popen(parts)
            process.wait()
        except OSError as exc:
            print(f"{parts[0]}: {exc}")


if __name__ == "__main__":
    main()
