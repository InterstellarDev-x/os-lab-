#!/usr/bin/env python3
"""Check and print the safety sequence for a resource allocation state."""

available = [1, 5, 2]
allocation = [[0, 0, 1], [1, 0, 0], [1, 3, 5], [0, 6, 3]]
need = [[0, 0, 0], [1, 7, 5], [2, 3, 5], [0, 6, 5]]

work = available[:]
finish = [False] * len(allocation)
sequence = []

while len(sequence) < len(allocation):
    found = False
    for index, request in enumerate(need):
        if finish[index]:
            continue
        if all(request[resource] <= work[resource] for resource in range(len(work))):
            work = [work[resource] + allocation[index][resource] for resource in range(len(work))]
            finish[index] = True
            sequence.append(index)
            found = True
            break
    if not found:
        break

if all(finish):
    print("Safe sequence:", " -> ".join(f"P{pid}" for pid in sequence))
else:
    print("No complete safe sequence exists.")
