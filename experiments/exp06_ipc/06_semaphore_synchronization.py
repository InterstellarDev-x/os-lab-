#!/usr/bin/env python3
"""Simulate IPC using a semaphore for synchronization."""

from multiprocessing import Process, Semaphore
import time


def task(name: str, semaphore: Semaphore) -> None:
    print(f"{name} waiting")
    with semaphore:
        print(f"{name} entered critical section")
        time.sleep(1)
        print(f"{name} leaving critical section")


def main() -> None:
    semaphore = Semaphore(1)
    processes = [Process(target=task, args=(f"P{index}", semaphore)) for index in range(1, 4)]
    for process in processes:
        process.start()
    for process in processes:
        process.join()


if __name__ == "__main__":
    main()
