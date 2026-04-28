#!/usr/bin/env python3
"""Simulate Banker's Algorithm for deadlock avoidance."""

allocation = [
    [0, 1, 0],
    [2, 0, 0],
    [3, 0, 2],
    [2, 1, 1],
    [0, 0, 2],
]
maximum = [
    [7, 5, 3],
    [3, 2, 2],
    [9, 0, 2],
    [2, 2, 2],
    [4, 3, 3],
]
available = [3, 3, 2]


def subtract(row_a: list[int], row_b: list[int]) -> list[int]:
    return [a - b for a, b in zip(row_a, row_b)]


def is_safe() -> tuple[bool, list[int]]:
    need = [subtract(maximum[i], allocation[i]) for i in range(len(allocation))]
    work = available[:]
    finish = [False] * len(allocation)
    sequence = []

    while len(sequence) < len(allocation):
        progressed = False
        for index, row in enumerate(need):
            if not finish[index] and all(row[j] <= work[j] for j in range(len(work))):
                work = [work[j] + allocation[index][j] for j in range(len(work))]
                finish[index] = True
                sequence.append(index)
                progressed = True
        if not progressed:
            return False, sequence
    return True, sequence


safe, safe_sequence = is_safe()
print(f"System safe: {safe}")
print("Safe sequence:", " -> ".join(f"P{pid}" for pid in safe_sequence))
