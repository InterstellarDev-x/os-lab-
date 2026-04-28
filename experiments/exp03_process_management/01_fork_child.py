#!/usr/bin/env python3
"""Create a child process using os.fork()."""

import os
import time


def main() -> None:
    if not hasattr(os, "fork"):
        raise SystemExit("os.fork() is available only on Unix-like systems.")

    pid = os.fork()
    if pid == 0:
        print(f"Child process: PID={os.getpid()}, parent PID={os.getppid()}")
        time.sleep(1)
        os._exit(0)

    print(f"Parent process: PID={os.getpid()}, child PID={pid}")
    os.waitpid(pid, 0)
    print("Child finished.")


if __name__ == "__main__":
    main()
