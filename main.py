#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off.

The joke: "The printer is the only coworker who screams when you ask
it to do its job, and somehow HR still calls it essential."
Why it wins head-to-head: it turns the most universally hated office
object into a coworker with a personality — one who yells at you for
asking it to work, then gets protected by HR anyway. Everyone who has
ever stood at a jammed office printer has lived this exact scene, and
the punchline lands on the last five words, the part people repeat by
the coffee machine. One line, 116 characters, inside the 1-200
character gate.
"""
import os
from pathlib import Path

LINE = (
    "The printer is the only coworker who screams when you ask it "
    "to do its job, and somehow HR still calls it essential."
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate needs 1-200"
    assert text.isascii(), "entry must be ASCII only"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == text, "round-trip mismatch"
    assert len(written.encode("utf-8")) == len(text), "non-ASCII slipped in"
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
