"""One percent left, and the tabs are being judged."""

import os

LAST = "At 1% I am not dying, I am choosing which of your 47 open tabs deserves to hear my last words, and it is not the work chat."


def deliver():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LAST + "\n")


if __name__ == "__main__":
    deliver()
