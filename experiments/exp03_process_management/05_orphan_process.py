#!/usr/bin/env python3
"""Simulate an orphan process."""

import os
import time


def main() -> None:
    if not hasattr(os, "fork"):
        raise SystemExit("os.fork() is available only on Unix-like systems.")

    pid = os.fork()
    if pid > 0:
        print(f"Parent {os.getpid()} exits before child {pid}.")
        os._exit(0)

    print(f"Child started: PID={os.getpid()}, initial PPID={os.getppid()}")
    time.sleep(3)
    print(f"Child after parent exit: PID={os.getpid()}, new PPID={os.getppid()}")


if __name__ == "__main__":
    main()
