#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off.

The joke: "My cubicle is so small that leaning back counts as
attending the meeting behind me."
Why it wins head-to-head: it turns a cramped cubicle into a punchline
with one physical image everyone in an open-plan office knows — lean
back and you are sitting in someone else's meeting. The twist lands
on the last five words, the part people repeat by the coffee machine.
One line, 83 characters, inside the 1-200 character gate.
"""
import os
from pathlib import Path

LINE = "My cubicle is so small that leaning back counts as attending the meeting behind me."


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
