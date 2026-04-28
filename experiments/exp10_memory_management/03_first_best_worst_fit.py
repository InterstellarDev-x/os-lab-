#!/usr/bin/env python3
"""Simulate First-Fit, Best-Fit, and Worst-Fit allocation strategies."""

blocks = [100, 500, 200, 300, 600]
processes = [212, 417, 112, 426]


def allocate(strategy: str) -> list[int | None]:
    remaining = blocks[:]
    result: list[int | None] = []
    for process in processes:
        candidates = [i for i, block in enumerate(remaining) if block >= process]
        if not candidates:
            result.append(None)
            continue
        if strategy == "first":
            index = candidates[0]
        elif strategy == "best":
            index = min(candidates, key=lambda i: remaining[i])
        elif strategy == "worst":
            index = max(candidates, key=lambda i: remaining[i])
        else:
            raise ValueError(strategy)
        remaining[index] -= process
        result.append(index)
    return result


for name in ("first", "best", "worst"):
    print(f"{name.title()} Fit:", allocate(name))
