#!/usr/bin/env python3
"""Compute turnaround time, waiting time, and averages."""

rows = [
    {"pid": "P1", "arrival": 0, "burst": 6, "completion": 6},
    {"pid": "P2", "arrival": 1, "burst": 3, "completion": 9},
    {"pid": "P3", "arrival": 2, "burst": 4, "completion": 13},
]

print("PID  AT  BT  CT  TAT WT")
for row in rows:
    row["turnaround"] = row["completion"] - row["arrival"]
    row["waiting"] = row["turnaround"] - row["burst"]
    print(
        f"{row['pid']:3} {row['arrival']:3} {row['burst']:3} "
        f"{row['completion']:3} {row['turnaround']:3} {row['waiting']:3}"
    )

print(f"Average TAT: {sum(r['turnaround'] for r in rows) / len(rows):.2f}")
print(f"Average WT: {sum(r['waiting'] for r in rows) / len(rows):.2f}")
