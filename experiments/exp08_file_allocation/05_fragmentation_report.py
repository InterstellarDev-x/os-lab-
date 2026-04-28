#!/usr/bin/env python3
"""Report and visualize fragmentation."""

disk = ["A", "A", None, "B", None, None, "C", "C", None, "D", None, None, None]

free_runs = []
start = None
for index, block in enumerate(disk + ["END"]):
    if block is None and start is None:
        start = index
    elif block is not None and start is not None:
        free_runs.append((start, index - start))
        start = None

free_blocks = sum(length for _, length in free_runs)
largest_run = max((length for _, length in free_runs), default=0)
external_fragmentation = free_blocks - largest_run

visual = "".join("." if block is None else str(block) for block in disk)
print(f"Disk map: {visual}")
print(f"Free runs: {free_runs}")
print(f"Free blocks: {free_blocks}")
print(f"Largest contiguous free run: {largest_run}")
print(f"External fragmentation blocks: {external_fragmentation}")
