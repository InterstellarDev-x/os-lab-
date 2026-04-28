#!/usr/bin/env python3
"""Priority Scheduling non-preemptive. Lower priority number means higher priority."""

processes = [
    {"pid": "P1", "arrival": 0, "burst": 4, "priority": 2},
    {"pid": "P2", "arrival": 1, "burst": 3, "priority": 1},
    {"pid": "P3", "arrival": 2, "burst": 1, "priority": 4},
    {"pid": "P4", "arrival": 3, "burst": 5, "priority": 3},
]

time = 0
completed = []
pending = processes.copy()

while pending:
    available = [p for p in pending if p["arrival"] <= time]
    if not available:
        time = min(p["arrival"] for p in pending)
        continue
    process = min(available, key=lambda p: (p["priority"], p["arrival"]))
    pending.remove(process)
    start = time
    completion = start + process["burst"]
    process["completion"] = completion
    process["turnaround"] = completion - process["arrival"]
    process["waiting"] = start - process["arrival"]
    completed.append(process)
    time = completion

print("PID  AT  BT PRI  CT TAT WT")
for process in completed:
    print(
        f"{process['pid']:3} {process['arrival']:3} {process['burst']:3} "
        f"{process['priority']:3} {process['completion']:3} "
        f"{process['turnaround']:3} {process['waiting']:3}"
    )
