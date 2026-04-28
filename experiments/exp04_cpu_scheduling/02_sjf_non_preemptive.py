#!/usr/bin/env python3
"""Shortest Job First non-preemptive scheduling."""

processes = [
    {"pid": "P1", "arrival": 0, "burst": 7},
    {"pid": "P2", "arrival": 2, "burst": 4},
    {"pid": "P3", "arrival": 4, "burst": 1},
    {"pid": "P4", "arrival": 5, "burst": 4},
]

time = 0
completed = []
ready = processes.copy()

while ready:
    available = [p for p in ready if p["arrival"] <= time]
    if not available:
        time = min(p["arrival"] for p in ready)
        continue
    process = min(available, key=lambda p: p["burst"])
    ready.remove(process)
    start = time
    completion = start + process["burst"]
    process["completion"] = completion
    process["turnaround"] = completion - process["arrival"]
    process["waiting"] = start - process["arrival"]
    completed.append(process)
    time = completion

print("PID  AT  BT  CT  TAT WT")
for process in completed:
    print(
        f"{process['pid']:3} {process['arrival']:3} {process['burst']:3} "
        f"{process['completion']:3} {process['turnaround']:3} {process['waiting']:3}"
    )
print(f"Average WT: {sum(p['waiting'] for p in completed) / len(completed):.2f}")
print(f"Average TAT: {sum(p['turnaround'] for p in completed) / len(completed):.2f}")
