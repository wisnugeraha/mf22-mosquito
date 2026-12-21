"""One line from the mosquito that found you at 3 a.m."""

import os

LINE = (
    "3:07 a.m., from the charger glow by your pillow, "
    "I bit your left eyelid. Blink slower next time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
