#!/usr/bin/env python3
"""Round Robin CPU scheduling."""

from collections import deque

processes = [
    {"pid": "P1", "arrival": 0, "burst": 5, "remaining": 5},
    {"pid": "P2", "arrival": 1, "burst": 4, "remaining": 4},
    {"pid": "P3", "arrival": 2, "burst": 2, "remaining": 2},
]
quantum = 2
time = 0
ready = deque()
not_arrived = sorted(processes, key=lambda p: p["arrival"])
gantt = []

while not_arrived or ready:
    while not_arrived and not_arrived[0]["arrival"] <= time:
        ready.append(not_arrived.pop(0))
    if not ready:
        time = not_arrived[0]["arrival"]
        continue
    process = ready.popleft()
    run = min(quantum, process["remaining"])
    gantt.append((process["pid"], time, time + run))
    process["remaining"] -= run
    time += run
    while not_arrived and not_arrived[0]["arrival"] <= time:
        ready.append(not_arrived.pop(0))
    if process["remaining"] > 0:
        ready.append(process)
    else:
        process["completion"] = time

print("Gantt chart:")
for pid, start, end in gantt:
    print(f"{start:2} | {pid} | {end:2}")

print("PID  CT TAT WT")
for process in processes:
    turnaround = process["completion"] - process["arrival"]
    waiting = turnaround - process["burst"]
    print(f"{process['pid']:3} {process['completion']:3} {turnaround:3} {waiting:3}")
