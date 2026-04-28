#!/usr/bin/env python3
"""Visualize fragmentation via graphs or a text fallback."""

from pathlib import Path

partitions = [
    ("P1", 120, 100),
    ("P2", 200, 160),
    ("P3", 150, 150),
    ("P4", 300, 220),
]
labels = [item[0] for item in partitions]
sizes = [item[1] for item in partitions]
used = [item[2] for item in partitions]
fragmentation = [size - use for size, use in zip(sizes, used)]

try:
    import matplotlib.pyplot as plt
except ImportError:
    print("matplotlib is not installed; showing text graph.")
    for label, free in zip(labels, fragmentation):
        print(f"{label}: {'#' * free} ({free})")
else:
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(labels, used, label="Used")
    ax.bar(labels, fragmentation, bottom=used, label="Fragmentation")
    ax.set_ylabel("Memory units")
    ax.set_title("Internal Fragmentation")
    ax.legend()
    output = Path("fragmentation_graph.png")
    fig.tight_layout()
    fig.savefig(output)
    print(f"Saved graph to {output.resolve()}")
