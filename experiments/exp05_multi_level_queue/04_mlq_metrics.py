#!/usr/bin/env python3
"""Calculate response time, throughput, and context switches for MLQ scheduling."""

from collections import deque

jobs = [
    {"pid": "S1", "queue": "system", "arrival": 0, "burst": 3, "remaining": 3},
    {"pid": "U1", "queue": "user", "arrival": 0, "burst": 5, "remaining": 5},
    {"pid": "U2", "queue": "user", "arrival": 1, "burst": 4, "remaining": 4},
]
ready = {"system": deque(), "user": deque()}
time = 0
completed = 0
context_switches = 0
last_pid = None
quantum = {"system": 3, "user": 2}

while completed < len(jobs):
    for job in jobs:
        if job["arrival"] == time:
            ready[job["queue"]].append(job)

    queue_name = "system" if ready["system"] else "user"
    if not ready[queue_name]:
        time += 1
        continue

    job = ready[queue_name].popleft()
    if job.get("first_start") is None:
        job["first_start"] = time
    if last_pid and last_pid != job["pid"]:
        context_switches += 1
    last_pid = job["pid"]

    run = min(quantum[queue_name], job["remaining"])
    for _ in range(run):
        time += 1
        for new_job in jobs:
            if new_job["arrival"] == time:
                ready[new_job["queue"]].append(new_job)
    job["remaining"] -= run

    if job["remaining"]:
        ready[job["queue"]].append(job)
    else:
        job["completion"] = time
        completed += 1

total_time = max(job["completion"] for job in jobs) - min(job["arrival"] for job in jobs)
print("PID Response Completion")
for job in jobs:
    response = job["first_start"] - job["arrival"]
    print(f"{job['pid']:3} {response:8} {job['completion']:10}")
print(f"Throughput: {len(jobs) / total_time:.2f} jobs/unit")
print(f"Context switches: {context_switches}")
