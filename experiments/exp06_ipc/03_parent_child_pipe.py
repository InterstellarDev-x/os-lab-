#!/usr/bin/env python3
"""Demonstrate parent-child communication using two pipes."""

import os


def main() -> None:
    if not hasattr(os, "fork"):
        raise SystemExit("Pipe communication demo requires a Unix-like system.")

    parent_read, child_write = os.pipe()
    child_read, parent_write = os.pipe()
    pid = os.fork()

    if pid == 0:
        os.close(parent_read)
        os.close(parent_write)
        question = os.read(child_read, 1024).decode()
        os.write(child_write, f"Child received: {question}".encode())
        os.close(child_read)
        os.close(child_write)
        os._exit(0)

    os.close(child_read)
    os.close(child_write)
    os.write(parent_write, b"ping from parent")
    os.close(parent_write)
    print(os.read(parent_read, 1024).decode())
    os.close(parent_read)
    os.waitpid(pid, 0)


if __name__ == "__main__":
    main()
