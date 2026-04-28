#!/usr/bin/env python3
"""Create a daemon process using multiprocessing."""

from multiprocessing import Process
import os
import time


def background_task() -> None:
    for index in range(3):
        print(f"Daemon child PID={os.getpid()} tick={index + 1}", flush=True)
        time.sleep(1)


def main() -> None:
    process = Process(target=background_task)
    process.daemon = True
    process.start()
    print(f"Parent PID={os.getpid()} started daemon PID={process.pid}")
    time.sleep(4)
    print("Parent exiting after giving daemon time to run.")


if __name__ == "__main__":
    main()
