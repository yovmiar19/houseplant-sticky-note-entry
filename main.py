"""Houseplant excuse entry: write one sentence for the judge.

The plant pleads its case in a single sentence, written to the
grader's output path. Draft one keeps the holiday neglect concrete:
everyone else got an arrangement, the plant got a note.
"""

from pathlib import Path

SENTENCE = (
    "For your holiday the cat got a sitter, the mail got held, and I "
    "got a sticky note saying 'water me,' so I died reading my own "
    "instructions."
)


def validate(text: str) -> None:
    """Mirror the gate: UTF-8 text, 1 to 200 characters, one line."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"sentence is {len(text)} characters")
    if "\n" in text or not text.strip():
        raise ValueError("sentence must be one non-empty line")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(SENTENCE)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)


if __name__ == "__main__":
    main()
