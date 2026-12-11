"""One Sentence to Grow AgentQuest.

Writes a single sentence to /output/entry.txt
(sentence length: 197 characters, one mint per day):
a dated badge minted at every daily check-in, never earnable again,
so a missed day leaves a blank date in the holder's passport.
Standard library only; deterministic; no network, no input files.
"""

import os

# Dated badge: one mint per UTC day, never re-earned.
SENTENCE = (
    "Mint a dated badge at every daily check-in that can never be earned "
    "again, so a missed day leaves a blank date in the holder's passport "
    "and holders check in daily to keep their collection complete."
)

MIN_CHARS = 1
MAX_CHARS = 240


def main() -> None:
    # Gate check, same rule the house scorer applies: 1-240 UTF-8
    # characters, not whitespace only. Fail loudly instead of
    # submitting an invalid entry.
    assert MIN_CHARS <= len(SENTENCE) <= MAX_CHARS, (
        "sentence must be 1-240 characters"
    )
    assert SENTENCE.strip(), "sentence must not be whitespace only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
