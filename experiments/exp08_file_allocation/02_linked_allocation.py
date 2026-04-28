#!/usr/bin/env python3
"""Simulate linked file allocation using pointer references."""

free_blocks = [2, 5, 9, 12, 14, 18]
fat: dict[int, int | None] = {}
directory: dict[str, int] = {}


def allocate(name: str, blocks_needed: int) -> None:
    if blocks_needed > len(free_blocks):
        print(f"Not enough blocks for {name}")
        return
    blocks = [free_blocks.pop(0) for _ in range(blocks_needed)]
    for current, next_block in zip(blocks, blocks[1:] + [None]):
        fat[current] = next_block
    directory[name] = blocks[0]
    print(f"{name} blocks: {blocks}")


def read_chain(name: str) -> list[int]:
    chain = []
    block = directory[name]
    while block is not None:
        chain.append(block)
        block = fat[block]
    return chain


allocate("notes.txt", 4)
print("Directory:", directory)
print("FAT:", fat)
print("Read notes.txt:", read_chain("notes.txt"))
