#!/usr/bin/env python3
"""Prevent deadlock by acquiring resources in a fixed global order."""

from threading import Lock, Thread
import time

resources = {"R1": Lock(), "R2": Lock(), "R3": Lock()}


def worker(name: str, requested: list[str]) -> None:
    ordered = sorted(requested)
    print(f"{name} requested {requested}; acquiring {ordered}")
    acquired = []
    try:
        for resource in ordered:
            resources[resource].acquire()
            acquired.append(resource)
            print(f"{name} acquired {resource}")
            time.sleep(0.1)
        print(f"{name} completed safely")
    finally:
        for resource in reversed(acquired):
            resources[resource].release()


threads = [
    Thread(target=worker, args=("T1", ["R2", "R1"])),
    Thread(target=worker, args=("T2", ["R1", "R2"])),
]

for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
