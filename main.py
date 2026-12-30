#!/usr/bin/env python3
"""Bus Past My Stop: one sentence, waved goodbye by my own hand.

The excuse flips the raised hand at the stop into the cause: the
driver read the signal as a farewell, returned it warmly, and the
bus carried the morning away. Writes the sentence plus one trailing
newline to entry.txt in the output directory (default /output,
override MAKEFUN_OUTPUT_DIR), then reads it back and asserts the
one-sentence contract.
"""

import os
from pathlib import Path

SENTENCE = (
    "The bus did not drive past my stop \u2014 the driver mistook my "
    "raised hand for a goodbye wave, politely waved back, and "
    "carried my whole morning away without me."
)


def output_path() -> Path:
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return directory / "entry.txt"


def write_entry(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SENTENCE + "\n", encoding="utf-8")


def verify(path: Path) -> None:
    raw = path.read_bytes()
    assert raw == (SENTENCE + "\n").encode("utf-8")
    text = raw.decode("utf-8")
    assert text.count("\n") == 1
    stripped = text.strip()
    assert stripped == SENTENCE
    assert 1 <= len(stripped) <= 280
    assert stripped.endswith(".")
    assert stripped.count(".") == 1
    assert "!" not in stripped and "?" not in stripped


def main() -> None:
    path = output_path()
    write_entry(path)
    verify(path)
    print(SENTENCE)


if __name__ == "__main__":
    main()
