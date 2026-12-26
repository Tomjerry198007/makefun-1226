"""Miso ramen in one line, steam and all."""

import os

RECIPE = "Simmer miso and sesame in rich pork broth, add springy noodles, a jammy egg, chili oil and scallions, then slurp before the steam fogs your glasses."


def plate():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    plate()
