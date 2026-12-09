"""A dog's one-line Yelp review of dropped cheese.

Writes the winning review (chosen in CANDIDATES.md) to /output/entry.txt.
Deterministic, Python 3 stdlib only, no network.
"""

import os

REVIEW = (
    "Five stars. The cheese hit the floor and I ate it "
    "before the human could blink. Best restaurant on the floor."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main():
    # The gate requires 1 to 200 characters of UTF-8 text, not only whitespace.
    # Verified length: 109 chars, so it sits comfortably inside the gate.
    review = REVIEW
    assert 1 <= len(review) <= MAX_CHARS, f"review is {len(review)} chars"
    assert review.strip(), "review must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(review)
    print(f"wrote {len(review)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
