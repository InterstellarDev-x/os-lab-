#!/usr/bin/env python3
"""First-Come, First-Served scheduling with arrival and burst times."""

from dataclasses import dataclass


@dataclass
class Process:
    pid: str
    arrival: int
    burst: int


def main() -> None:
    processes = [
        Process("P1", 0, 5),
        Process("P2", 1, 3),
        Process("P3", 2, 8),
        Process("P4", 3, 6),
    ]
    current_time = 0
    total_waiting = 0
    total_turnaround = 0

    print("PID  AT  BT  CT  TAT WT")
    for process in sorted(processes, key=lambda p: p.arrival):
        current_time = max(current_time, process.arrival)
        waiting = current_time - process.arrival
        completion = current_time + process.burst
        turnaround = completion - process.arrival
        total_waiting += waiting
        total_turnaround += turnaround
        print(f"{process.pid:3} {process.arrival:3} {process.burst:3} {completion:3} {turnaround:3} {waiting:3}")
        current_time = completion

    count = len(processes)
    print(f"Average WT: {total_waiting / count:.2f}")
    print(f"Average TAT: {total_turnaround / count:.2f}")


if __name__ == "__main__":
    main()
