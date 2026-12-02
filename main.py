"""make.fun entry: Standup Alibi Sprint.

Writes the funniest one-line excuse for missing the morning standup,
at most 180 characters, to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = "I was abducted by my own bed. Negotiations broke down around the third snooze, and the blanket refused to release me until I promised it a nap."

MAX_CHARS = 180


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
