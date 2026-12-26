"""An empty mug files its afternoon refill request."""

import os

TEXT = "3 p.m. refill request: I held your morning together, now I am empty and your productivity is filing for divorce."


def run():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    run()
