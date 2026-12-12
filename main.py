"""Funniest loading screen tip for real life — make.fun one-liner entry.

Writes the single-sentence tip to /output/entry.txt.
Gate: /output/entry.txt, 1-160 chars, single sentence, max 25 words.
"""

import os

TIP = "Tip: Keep one clean shirt for emergencies; the laundry chair is not a wardrobe, it's where clean clothes go to become laundry again."


def check_gate(text: str) -> None:
    """Enforce the competition gate before writing the entry."""
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert len(text.split()) <= 25, f"entry must be max 25 words, got {len(text.split())}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line, no newline"


def main() -> None:
    check_gate(TIP)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
