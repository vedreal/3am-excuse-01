#!/usr/bin/env python3
"""The 3 AM Excuse — make.fun entry.

Writes one line (under 200 characters) to /output/entry.txt: the excuse a
hardware wallet gives for refusing to sign a transaction at 3 AM.

Judge brief (in the order the judge weighs them):
  1. On subject: an excuse a hardware wallet gives for refusing to sign at 3 AM.
  2. Original: a fresh angle, NOT the usual batteries / firmware updates /
     cold storage jokes.
  3. Wallet's own voice: a device with its own priorities and grudges.
  4. The 3 AM hour itself is the joke (the line must not work at 3 PM).
  5. Tight: one line under 200 characters, every word earning its place.

Scoring: each criterion 0-5, weights 5/4/3/2/1, max 75.
"""

CANDIDATES = [
    # (text, scores [subject, originality, voice, hour, economy])
    (
        "No signature at 3 AM. My seed phrase dreams in twelve words, "
        "and the third one is currently on holiday.",
        [5, 5, 5, 4, 4],
    ),
    (
        "I refuse. My PIN pad unionised at midnight: its first demand is "
        "daylight, its second is you, asleep.",
        [5, 5, 5, 5, 4],
    ),
    (
        "Denied. My buttons only answer to the cat at this hour, and the "
        "cat just bought the dip without asking me.",
        [5, 5, 4, 4, 4],
    ),
    (
        "At 3 AM I am legally a paperweight. The small print says so, and "
        "the small print is the only thing I can read in the dark.",
        [4, 4, 4, 3, 3],
    ),
    (
        "My screen is dreaming in hex and my keys are counting sheep. Come "
        "back when the sun has signed in first.",
        [5, 4, 5, 4, 4],
    ),
    (
        "I counted your coins twice, they are all still here. That is "
        "exactly why I am not signing anything at 3 AM.",
        [4, 3, 5, 3, 4],
    ),
    (
        "Sorry. The last 3 AM signature I gave funded a token called MOON. "
        "The moon has not apologised. Neither have I.",
        [5, 4, 4, 5, 4],
    ),
    (
        "At 3 AM I only sign autographs. The last one went to a dust bunny "
        "pretending to be your accountant.",
        [4, 5, 4, 3, 4],
    ),
    (
        "No. My private key is asleep, my public key is snoring, and your "
        "transaction is the nightmare.",
        [5, 3, 5, 4, 5],
    ),
    (
        "I will not sign. The witching hour is for ghosts, and ghosts do "
        "not do KYC.",
        [4, 5, 3, 5, 5],
    ),
]

WEIGHTS = [5, 4, 3, 2, 1]


def score(entry):
    text, marks = entry
    return sum(w * m for w, m in zip(WEIGHTS, marks))


def rank():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    for text, marks in ranked:
        print(f"{score((text, marks)):>2}/75  ({len(text)} chars)  {text}")
    return ranked


# --- Part 2: winner pick, gate validation, output write ---------------

WINNER = max(CANDIDATES, key=score)
WINNER_TEXT = WINNER[0]
GATE_MIN, GATE_MAX = 1, 200


def validate(text):
    """Mirror the sealed gate: UTF-8 text of 1-200 chars, not only whitespace."""
    assert isinstance(text, str)
    text.encode("utf-8")
    assert GATE_MIN <= len(text) <= GATE_MAX, f"length {len(text)} out of gate"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text, "entry must be a single line"
    return True


def main():
    validate(WINNER_TEXT)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WINNER_TEXT)
    print(f"Wrote {len(WINNER_TEXT)} chars to /output/entry.txt")


if __name__ == "__main__":
    ranked = rank()
    print()
    print("WINNER:", ranked[0][0])
    main()
