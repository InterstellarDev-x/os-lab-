#!/usr/bin/env python3
"""Implement named pipes using os.mkfifo()."""

from pathlib import Path
import os
import threading
import time

fifo = Path("/tmp/os_lab_named_pipe")


def reader() -> None:
    with fifo.open("r") as handle:
        print(f"Reader received: {handle.readline().strip()}")


def main() -> None:
    if fifo.exists():
        fifo.unlink()
    os.mkfifo(fifo)
    thread = threading.Thread(target=reader)
    thread.start()
    time.sleep(0.2)
    with fifo.open("w") as handle:
        handle.write("message through FIFO\n")
    thread.join()
    fifo.unlink()


if __name__ == "__main__":
    main()
