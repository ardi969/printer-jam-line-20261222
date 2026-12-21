"""Entry for make.fun: The Funniest One-Line Excuse Your Printer Gave for Jamming Again

Gate: /output/entry.txt is UTF-8 text of 1 to 160 characters.
Design: First-person printer voice, petty concrete detail (page 7 of 8, the total, cheap toner), punchline in the back half: it keeps receipts, literally, inside itself. No wrapping quotes.
"""
import os
from pathlib import Path

LINE = 'I jammed on page 7 of 8, right where your total was, because you bought the cheap toner — and I keep receipts. Literally. Inside me.'
LIMIT = 160

def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"{len(LINE)} chars, gate is 1-{LIMIT}"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "exactly one line"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters, {LIMIT - len(LINE)} under the gate")

if __name__ == "__main__":
    main()
