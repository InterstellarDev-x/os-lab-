#!/usr/bin/env python3
"""Use os.wait() and os._exit() to collect a child process."""

import os


def main() -> None:
    if not hasattr(os, "fork"):
        raise SystemExit("os.fork() is available only on Unix-like systems.")

    pid = os.fork()
    if pid == 0:
        print(f"Child {os.getpid()} exits with code 7")
        os._exit(7)

    finished_pid, status = os.wait()
    exit_code = os.waitstatus_to_exitcode(status)
    print(f"Parent collected PID {finished_pid} with exit code {exit_code}")


if __name__ == "__main__":
    main()
