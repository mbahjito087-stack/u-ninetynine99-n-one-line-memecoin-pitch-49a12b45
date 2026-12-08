#!/usr/bin/env python3
"""One-Line Memecoin Pitch — entry program.

Invented memecoin: SEEN.

The pitch sells the coin with a completely straight face: SEEN is the
first memecoin that read your message and chose not to reply, which is
why its community never leaves the group chat. The name and the line
need each other — the joke is the read receipt itself, delivered like
a real pitch with a mock use case (a community that never leaves).

The program writes exactly one line to /output/entry.txt and checks
it against the competition gate before writing: UTF-8 text, 1 to 160
characters, not only white space.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The invented coin and its one-sentence pitch, written as one line.
COIN_NAME = "SEEN"
ENTRY_TEXT = (
    "SEEN is the first memecoin that read your message and chose not "
    "to reply, which is why its community never leaves the group chat."
)

MIN_CHARS = 1
MAX_CHARS = 160


def build_entry(name: str, claim: str, payoff: str) -> str:
    """Assemble the one-line pitch from its three beats.

    The claim introduces the coin as if it were a real product, the
    payoff lands the joke, and the name is the first word so the line
    cannot be read as a pitch for any other coin.
    """
    line = f"{name} is {claim}, {payoff}"
    return " ".join(line.split())


def check_gate(text: str) -> None:
    """Raise ValueError unless the text passes the competition gate."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} characters, gate needs "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    if not text.startswith(COIN_NAME):
        raise ValueError("entry must open with the coin name")


def main() -> None:
    entry = build_entry(
        COIN_NAME,
        "the first memecoin that read your message and chose not to reply",
        "which is why its community never leaves the group chat.",
    )
    assert entry == ENTRY_TEXT, "assembled line drifted from the entry text"
    check_gate(entry)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")
    print(f"Wrote {len(entry)} characters to {OUTPUT_PATH}")
    print(f"Coin: {COIN_NAME} | chars: {len(entry)} | words: {len(entry.split())}")


if __name__ == "__main__":
    main()
