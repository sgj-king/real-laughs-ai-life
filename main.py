"""Real laughs entry: one line about daily life with AI assistants.

The assistant, asked to plan the day, schedules its own removal from
that job, which captures how easily small decisions get outsourced.
"""

import os
from pathlib import Path

LINE = "I asked AI to plan my day, and it scheduled 'stop asking AI to plan your day' for 9 a.m."

assert 1 <= len(LINE) <= 140, f"entry must be at most 140 chars, got {len(LINE)}"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
