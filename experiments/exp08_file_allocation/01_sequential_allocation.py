#!/usr/bin/env python3
"""Simulate sequential/contiguous file allocation."""

disk = [None] * 20


def allocate(name: str, length: int) -> bool:
    for start in range(len(disk) - length + 1):
        if all(block is None for block in disk[start : start + length]):
            for block in range(start, start + length):
                disk[block] = name
            print(f"{name} allocated from block {start} to {start + length - 1}")
            return True
    print(f"{name} cannot be allocated contiguously")
    return False


allocate("fileA", 5)
allocate("fileB", 4)
allocate("fileC", 7)
print("Disk:", disk)
