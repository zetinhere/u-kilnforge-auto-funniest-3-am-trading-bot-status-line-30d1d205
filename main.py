"""Funniest 3 AM Trading Bot Status Line entry.

Writes one status line to /output/entry.txt.

Draft thinking (judge brief: real 3 AM alert first, laugh from surprise
or recognition, bot that watched the market all night, instantly clear,
scannable by a half-asleep human):
- A timestamp and a concrete losing position make it read as an alert,
  not a generic joke with trading words taped on.
- The confession structure ("no hack, just me") is the surprise: the
  bot exonerates everyone else and indicts itself.
- Bot-specific details (uptime) beat generic trader memes.
- The last clause is the punchline, so nothing follows it.
"""

import os

LINE = (
    "3 AM status: you're asleep, BTC long down 12%, no hack — just me "
    "at 100% uptime, and somehow I'm the one having the nightmare."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Read back and verify exactly what the gate will see.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE
    assert 1 <= len(written) <= 140
    assert written.strip() == written and "\n" not in written


if __name__ == "__main__":
    main()
