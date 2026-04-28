#!/usr/bin/env python3
"""Add starvation prevention logic to a multi-level queue."""

from collections import deque

high = deque([
    {"pid": "H1", "burst": 3, "wait": 0},
    {"pid": "H2", "burst": 4, "wait": 0},
])
low = deque([
    {"pid": "L1", "burst": 2, "wait": 0},
    {"pid": "L2", "burst": 3, "wait": 0},
])
aging_threshold = 4
time = 0

while high or low:
    for process in low:
        process["wait"] += 1
    promoted = [process for process in low if process["wait"] >= aging_threshold]
    low = deque(process for process in low if process["wait"] < aging_threshold)
    high.extend(promoted)

    queue = high if high else low
    process = queue.popleft()
    start = time
    time += process["burst"]
    print(f"{start:2} | {process['pid']} | {time:2}")

print("Low-priority jobs were promoted after waiting too long.")
