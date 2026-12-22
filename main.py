"""One line from the mosquito that found you at 3 a.m."""

import os

LINE = (
    "3:07 a.m., from the charger glow by your pillow, "
    "I bit your left eyelid. Blink slower next time."
)


def main() -> None:
    assert 1 <= len(LINE) <= 100 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
