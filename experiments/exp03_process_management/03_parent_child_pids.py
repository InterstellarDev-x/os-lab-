#!/usr/bin/env python3
"""Display parent and child PIDs using getpid() and getppid()."""

import os


def main() -> None:
    if not hasattr(os, "fork"):
        raise SystemExit("os.fork() is available only on Unix-like systems.")

    pid = os.fork()
    if pid == 0:
        print(f"Child: getpid()={os.getpid()}, getppid()={os.getppid()}")
        os._exit(0)

    print(f"Parent: getpid()={os.getpid()}, child PID={pid}")
    os.waitpid(pid, 0)


if __name__ == "__main__":
    main()
