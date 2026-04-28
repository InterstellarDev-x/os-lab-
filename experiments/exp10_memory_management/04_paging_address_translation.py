#!/usr/bin/env python3
"""Simulate paging and logical-to-physical address translation."""

page_size = 1024
page_table = {0: 5, 1: 9, 2: 1, 3: 7}
logical_addresses = [100, 1300, 2500, 4095]

for logical in logical_addresses:
    page = logical // page_size
    offset = logical % page_size
    if page not in page_table:
        print(f"Logical address {logical}: page fault")
        continue
    frame = page_table[page]
    physical = frame * page_size + offset
    print(f"Logical {logical} -> page {page}, offset {offset}, frame {frame}, physical {physical}")
