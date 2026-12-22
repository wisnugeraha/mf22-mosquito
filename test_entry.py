"""Checks: one line, 1-100 chars, names time + room place + bite spot."""

from main import LINE


def test_line() -> None:
    assert 1 <= len(LINE) <= 100, len(LINE)
    assert "\n" not in LINE
    assert LINE.strip()
    assert "3:07 a.m." in LINE            # the time
    assert "charger glow by your pillow" in LINE  # place in the room
    assert "left eyelid" in LINE          # where it bit
    print(f"OK: {len(LINE)} chars")
    print(LINE)


if __name__ == "__main__":
    test_line()
