#!/usr/bin/env python3
"""Implement unnamed pipes using os.pipe()."""

import os


def main() -> None:
    if not hasattr(os, "fork"):
        raise SystemExit("Unnamed pipe fork demo requires a Unix-like system.")

    read_fd, write_fd = os.pipe()
    pid = os.fork()
    if pid == 0:
        os.close(read_fd)
        message = b"Hello from child through unnamed pipe"
        os.write(write_fd, message)
        os.close(write_fd)
        os._exit(0)

    os.close(write_fd)
    data = os.read(read_fd, 1024)
    os.close(read_fd)
    os.waitpid(pid, 0)
    print(data.decode())


if __name__ == "__main__":
    main()
