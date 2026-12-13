"""One line to your boss you'd never send: the meeting about meetings."""

import os

LINE = (
    "Thanks for the 90-minute meeting about reducing meetings and tomorrow's "
    "follow-up to discuss it; congratulations, you're the calendar invite "
    "the rest of us are all trying to decline."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
