#!/usr/bin/env python3
"""Simulate dynamic request/release and update resource matrices."""

allocation = [[0, 1, 0], [2, 0, 0], [3, 0, 2]]
maximum = [[7, 5, 3], [3, 2, 2], [9, 0, 2]]
available = [3, 3, 2]


def need() -> list[list[int]]:
    return [
        [maximum[i][j] - allocation[i][j] for j in range(len(available))]
        for i in range(len(allocation))
    ]


def safe_after(candidate_allocation: list[list[int]], candidate_available: list[int]) -> bool:
    candidate_need = [
        [maximum[i][j] - candidate_allocation[i][j] for j in range(len(candidate_available))]
        for i in range(len(candidate_allocation))
    ]
    work = candidate_available[:]
    finish = [False] * len(candidate_allocation)
    changed = True
    while changed:
        changed = False
        for index, row in enumerate(candidate_need):
            if not finish[index] and all(row[j] <= work[j] for j in range(len(work))):
                work = [work[j] + candidate_allocation[index][j] for j in range(len(work))]
                finish[index] = True
                changed = True
    return all(finish)


def request(pid: int, resources: list[int]) -> bool:
    current_need = need()
    if any(resources[j] > current_need[pid][j] for j in range(len(resources))):
        print("Request exceeds declared maximum need.")
        return False
    if any(resources[j] > available[j] for j in range(len(resources))):
        print("Request must wait because resources are unavailable.")
        return False

    candidate_allocation = [row[:] for row in allocation]
    candidate_available = available[:]
    for j, amount in enumerate(resources):
        candidate_allocation[pid][j] += amount
        candidate_available[j] -= amount

    if not safe_after(candidate_allocation, candidate_available):
        print("Request denied because it would make the state unsafe.")
        return False

    allocation[:] = candidate_allocation
    available[:] = candidate_available
    print(f"Request granted to P{pid}: {resources}")
    return True


def release(pid: int, resources: list[int]) -> None:
    for j, amount in enumerate(resources):
        released = min(amount, allocation[pid][j])
        allocation[pid][j] -= released
        available[j] += released
    print(f"P{pid} released {resources}")


request(1, [1, 0, 2])
release(1, [1, 0, 1])
print("Allocation:", allocation)
print("Available:", available)
print("Need:", need())
