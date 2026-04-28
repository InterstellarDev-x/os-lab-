#!/usr/bin/env python3
"""Display a Gantt chart using matplotlib."""

from pathlib import Path

segments = [
    ("P1", 0, 4),
    ("P2", 4, 7),
    ("P3", 7, 11),
    ("P1", 11, 13),
]


def text_chart() -> None:
    print("Text Gantt chart:")
    for pid, start, end in segments:
        print(f"{start:2} | {pid} | {end:2}")


def main() -> None:
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib is not installed; showing a text chart instead.")
        text_chart()
        return

    fig, ax = plt.subplots(figsize=(8, 2.5))
    for index, (pid, start, end) in enumerate(segments):
        ax.barh(0, end - start, left=start, height=0.35, edgecolor="black")
        ax.text((start + end) / 2, 0, pid, ha="center", va="center", color="white")
    ax.set_yticks([])
    ax.set_xlabel("Time")
    ax.set_title("CPU Scheduling Gantt Chart")
    ax.set_xlim(0, max(end for _, _, end in segments) + 1)
    output = Path("gantt_chart.png")
    fig.tight_layout()
    fig.savefig(output)
    print(f"Saved chart to {output.resolve()}")


if __name__ == "__main__":
    main()
