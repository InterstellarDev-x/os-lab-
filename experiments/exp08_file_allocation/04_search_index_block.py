#!/usr/bin/env python3
"""Search for a file using its index block."""

directory = {
    "report.pdf": {"index_block": 1, "data_blocks": [2, 3, 4, 5]},
    "image.png": {"index_block": 6, "data_blocks": [7, 8, 9]},
}


def find_by_index(index_block: int) -> str | None:
    for name, metadata in directory.items():
        if metadata["index_block"] == index_block:
            return name
    return None


for index in (1, 6, 10):
    match = find_by_index(index)
    if match:
        print(f"Index block {index} belongs to {match}: {directory[match]}")
    else:
        print(f"Index block {index} not found")
