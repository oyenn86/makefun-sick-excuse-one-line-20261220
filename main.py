"""Write the one-line sick-day excuse to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry boss, I can't come in—my immune system called in sick, my "
    "thermometer is screaming, and my bed refuses to release the hostage."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
