#!/usr/bin/env python3
"""Construct a page table and display page-to-frame mapping."""

pages = ["code", "data", "heap", "stack"]
free_frames = [3, 0, 5, 2]
page_table = {}

for page_number, page_name in enumerate(pages):
    frame = free_frames.pop(0)
    page_table[page_number] = {"name": page_name, "frame": frame}

print("Page  Segment Frame")
for page_number, entry in page_table.items():
    print(f"{page_number:4}  {entry['name']:7} {entry['frame']:5}")
