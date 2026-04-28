#!/usr/bin/env python3
"""Execute a new command using os.execvp()."""

import os
import sys


def main() -> None:
    if not hasattr(os, "fork"):
        raise SystemExit("fork/exec demo requires a Unix-like system.")

    command = sys.argv[1:] or ["ls", "-l"]
    pid = os.fork()
    if pid == 0:
        print(f"Child PID {os.getpid()} executing: {' '.join(command)}")
        os.execvp(command[0], command)

    _, status = os.waitpid(pid, 0)
    print(f"Parent PID {os.getpid()} observed exit status {status}")


if __name__ == "__main__":
    main()
