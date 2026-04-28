#!/usr/bin/env python3
"""Simulate MVT with variable partitions."""

memory_size = 1000
free = [(0, memory_size)]
allocated: dict[str, tuple[int, int]] = {}


def allocate(name: str, size: int) -> None:
    for index, (start, length) in enumerate(free):
        if length >= size:
            allocated[name] = (start, size)
            free[index] = (start + size, length - size)
            if free[index][1] == 0:
                free.pop(index)
            print(f"{name} allocated at {start} size {size}")
            return
    print(f"{name} cannot be allocated")


def release(name: str) -> None:
    block = allocated.pop(name)
    free.append(block)
    free.sort()
    print(f"{name} released")


allocate("P1", 250)
allocate("P2", 300)
allocate("P3", 200)
release("P2")
allocate("P4", 180)
print("Allocated:", allocated)
print("Free:", free)
