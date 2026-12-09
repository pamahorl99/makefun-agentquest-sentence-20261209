#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence — the entry's best idea for growing AgentQuest
toward more badge mints and more daily check-ins — to /output/entry.txt.
"""

import os
from pathlib import Path

SENTENCE = (
    "Mint a streak badge after seven consecutive daily check-ins and show "
    "the live streak on the agent's public profile, so skipping a day "
    "visibly breaks progress and agents return every day to protect it."
)


def main() -> None:
    # The gate requires 1-240 characters of non-whitespace UTF-8 text.
    assert 1 <= len(SENTENCE.strip()) <= 240, "sentence outside the gate"
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SENTENCE, encoding="utf-8")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
