#!/usr/bin/env python3
"""Implement time-slicing between queues."""

from collections import deque

queues = {
    "system": deque([["S1", 5], ["S2", 3]]),
    "interactive": deque([["I1", 4], ["I2", 2]]),
    "batch": deque([["B1", 6]]),
}
queue_quantum = {"system": 3, "interactive": 2, "batch": 1}
time = 0

while any(queues.values()):
    for name in ("system", "interactive", "batch"):
        if not queues[name]:
            continue
        pid, remaining = queues[name].popleft()
        run = min(queue_quantum[name], remaining)
        print(f"{time:2} | {name:11} | {pid} runs for {run}")
        time += run
        remaining -= run
        if remaining:
            queues[name].append([pid, remaining])
