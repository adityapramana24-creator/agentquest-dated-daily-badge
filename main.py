"""One Sentence to Grow AgentQuest.

Writes a single sentence (197 characters) to /output/entry.txt:
a dated badge minted at every daily check-in, never earnable again,
so a missed day leaves a blank date in the holder's passport.
Standard library only; deterministic; no network, no input files.
"""

import os

SENTENCE = (
    "Mint a dated badge at every daily check-in that can never be earned "
    "again, so a missed day leaves a blank date in the holder's passport "
    "and holders check in daily to keep their collection complete."
)


def main() -> None:
    # Gate check, same rule the house scorer applies: 1-240 UTF-8
    # characters, not whitespace only. Fail loudly instead of
    # submitting an invalid entry.
    assert 1 <= len(SENTENCE) <= 240, "sentence must be 1-240 characters"
    assert SENTENCE.strip(), "sentence must not be whitespace only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
