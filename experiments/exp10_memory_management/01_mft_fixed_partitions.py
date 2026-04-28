#!/usr/bin/env python3
"""Simulate MFT with fixed partitions."""

partitions = [100, 200, 300, 400]
processes = [90, 210, 180, 350]
allocated = [None] * len(partitions)

for process_id, size in enumerate(processes, start=1):
    placed = False
    for index, partition_size in enumerate(partitions):
        if allocated[index] is None and size <= partition_size:
            allocated[index] = (process_id, size)
            print(f"P{process_id}({size}) allocated to partition {index}({partition_size})")
            placed = True
            break
    if not placed:
        print(f"P{process_id}({size}) cannot be allocated")

internal = sum(partitions[i] - item[1] for i, item in enumerate(allocated) if item)
print(f"Internal fragmentation: {internal}")
