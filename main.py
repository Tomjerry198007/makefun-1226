"""A two-star review of my own 2026, saved as the entry."""

import os

LINE = "Two stars: I spent 2026 refreshing dashboards, reheating coffee, and calling it a comeback arc, but the plot twist was just me finally going to bed on time."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
