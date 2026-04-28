#!/usr/bin/env python3
"""Monitor process state from /proc/[pid]/status when available."""

from pathlib import Path
import os
import subprocess
import sys


def proc_status(pid: int) -> str | None:
    status_path = Path(f"/proc/{pid}/status")
    if not status_path.exists():
        return None
    wanted = ("Name:", "State:", "Pid:", "PPid:", "Threads:")
    lines = [
        line.rstrip()
        for line in status_path.read_text().splitlines()
        if line.startswith(wanted)
    ]
    return "\n".join(lines)


def ps_fallback(pid: int) -> str:
    result = subprocess.run(
        ["ps", "-o", "pid,ppid,state,comm", "-p", str(pid)],
        text=True,
        capture_output=True,
        check=False,
    )
    return result.stdout.strip() or result.stderr.strip()


def main() -> None:
    pid = int(sys.argv[1]) if len(sys.argv) > 1 else os.getpid()
    status = proc_status(pid)
    if status is None:
        print("/proc is not available on this system; using ps fallback.")
        print(ps_fallback(pid))
    else:
        print(status)


if __name__ == "__main__":
    main()
