"""2030 forecast: smart appliances, one lost charger."""

import os

PREDICTION = "By 2030 your fridge will negotiate with your doctor, your car will gossip with your calendar, and you will still be the only one who cannot find the charger."


def emit():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(PREDICTION + "\n")


if __name__ == "__main__":
    emit()
