#!/usr/bin/env python3
"""Display running processes using subprocess and ps."""

import subprocess


def run_ps() -> subprocess.CompletedProcess[str]:
    commands = [
        ["ps", "-eo", "pid,ppid,stat,comm"],
        ["ps", "-ax", "-o", "pid,ppid,state,comm"],
    ]
    last_error: Exception | None = None
    for command in commands:
        try:
            return subprocess.run(command, text=True, capture_output=True, check=True)
        except (OSError, subprocess.CalledProcessError) as exc:
            last_error = exc
    raise RuntimeError(f"could not run ps: {last_error}")


def main() -> None:
    result = run_ps()
    print(result.stdout.rstrip())


if __name__ == "__main__":
    main()
