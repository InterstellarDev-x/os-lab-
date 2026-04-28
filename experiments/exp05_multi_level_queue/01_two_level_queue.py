#!/usr/bin/env python3
"""Two-level queue: system processes use FCFS, user processes use Round Robin."""

from collections import deque

system_queue = deque([
    {"pid": "S1", "burst": 4},
    {"pid": "S2", "burst": 3},
])
user_queue = deque([
    {"pid": "U1", "burst": 5, "remaining": 5},
    {"pid": "U2", "burst": 2, "remaining": 2},
])
quantum = 2
time = 0

print("System queue with FCFS:")
while system_queue:
    process = system_queue.popleft()
    start = time
    time += process["burst"]
    print(f"{start:2} | {process['pid']} | {time:2}")

print("User queue with Round Robin:")
while user_queue:
    process = user_queue.popleft()
    run = min(quantum, process["remaining"])
    start = time
    time += run
    process["remaining"] -= run
    print(f"{start:2} | {process['pid']} | {time:2}")
    if process["remaining"] > 0:
        user_queue.append(process)
