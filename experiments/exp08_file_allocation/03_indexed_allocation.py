#!/usr/bin/env python3
"""Simulate indexed file allocation."""

free_blocks = list(range(1, 16))
directory: dict[str, dict[str, object]] = {}


def allocate(name: str, data_blocks_needed: int) -> None:
    required = data_blocks_needed + 1
    if required > len(free_blocks):
        print(f"Not enough space for {name}")
        return
    index_block = free_blocks.pop(0)
    data_blocks = [free_blocks.pop(0) for _ in range(data_blocks_needed)]
    directory[name] = {"index_block": index_block, "data_blocks": data_blocks}
    print(f"{name}: index={index_block}, data={data_blocks}")


allocate("report.pdf", 5)
allocate("image.png", 3)
print(directory)
