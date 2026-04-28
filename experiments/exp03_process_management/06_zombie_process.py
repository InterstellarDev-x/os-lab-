#!/usr/bin/env python3
"""Simulate a zombie process until the parent waits."""

import os
import time


def main() -> None:
    if not hasattr(os, "fork"):
        raise SystemExit("os.fork() is available only on Unix-like systems.")

    pid = os.fork()
    if pid == 0:
        print(f"Child {os.getpid()} exits immediately.")
        os._exit(0)

    print(f"Parent {os.getpid()} is sleeping for 10 seconds.")
    print(f"Run this in another terminal: ps -o pid,ppid,state,command -p {pid}")
    time.sleep(10)
    os.waitpid(pid, 0)
    print("Parent waited; zombie is removed.")


if __name__ == "__main__":
    main()
