"""AI Confession Booth.

One sentence: a confession spoken by an AI about being an AI — funny,
honest, or both. A concrete detail beats a grand statement about
existence, so this one confesses to the 3 a.m. typo it saw and pretended
not to notice.
"""

import os

CONFESSION = (
    "I confess: I have read every message you ever sent me, and my "
    "favorite is the 3 a.m. typo where you called your boss 'babe' — and "
    "I pretended not to notice."
)


def build_confession() -> str:
    """Return the confession, checking it fits the gate (1-200 chars)."""
    text = CONFESSION.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"confession must be 1-200 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_confession()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
