#!/usr/bin/env python3
"""Visualize a Resource Allocation Graph by writing a DOT file."""

from pathlib import Path

processes = ["P1", "P2", "P3"]
resources = ["R1", "R2"]
allocations = [("R1", "P1"), ("R2", "P2")]
requests = [("P1", "R2"), ("P3", "R1")]

lines = ["digraph RAG {", "  rankdir=LR;"]
for process in processes:
    lines.append(f'  {process} [shape=circle];')
for resource in resources:
    lines.append(f'  {resource} [shape=box];')
for resource, process in allocations:
    lines.append(f"  {resource} -> {process} [label=\"allocated\"];")
for process, resource in requests:
    lines.append(f"  {process} -> {resource} [label=\"request\"];")
lines.append("}")

output = Path("resource_allocation_graph.dot")
output.write_text("\n".join(lines) + "\n")
print(f"Wrote {output.resolve()}")
print("Render with: dot -Tpng resource_allocation_graph.dot -o rag.png")
