"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence to /output/entry.txt naming the single best
real-world upgrade that turns packet noodles restaurant-grade:
tahini whisked with black vinegar into the hot broth.

Deterministic, standard library only, no network, no randomness.

Why this sentence: tahini plus black vinegar is a real, cheap,
tonight-doable trick a well-travelled cook would not reach for first —
the tahini gives the broth a silky, nutty body and the black vinegar
cuts it with tang, so the bowl reads restaurant-grade without the
obvious egg, cheese or chili-oil move. The wording stays concrete
(silky broth, glistening noodles, nutty tangy gloss) so a chef can
cook it and a food writer can taste it.
"""

import os
import re
import sys

# The entry: one sentence, 152 characters, within the 1-180 gate.
LINE = (
    "Whisk tahini and black vinegar into the hot broth until it turns "
    "silky, and each noodle glistens with a nutty, tangy gloss no packet "
    "seasoning can fake."
)

MIN_CHARS = 1
MAX_CHARS = 180

_SENTENCE_END = re.compile(r"[.!?]")


def count_sentences(text: str) -> int:
    """Count sentence-ending punctuation marks in the text."""
    return len(_SENTENCE_END.findall(text))


def validate(text: str) -> None:
    """Validate the entry text against the competition gate.

    Raises ValueError with a clear message on any failure.
    """
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    # The file holds the sentence plus exactly one trailing newline.
    if not text.endswith("\n") or text.endswith("\n\n"):
        raise ValueError("entry must end with exactly one trailing newline")
    body = text[:-1]
    if body != body.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not body.strip():
        raise ValueError("entry is only whitespace")
    if not (MIN_CHARS <= len(body) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(body)} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )
    if any(ord(ch) < 0x20 and ch != "\n" for ch in text):
        raise ValueError("entry contains control characters")
    if "  " in body:
        raise ValueError("entry contains double spaces")
    if not body[0].isupper():
        raise ValueError("entry must start with a capital letter")
    if count_sentences(body) != 1:
        raise ValueError("entry must be exactly one sentence")
    if not _SENTENCE_END.search(body[-1:]):
        raise ValueError("entry must end with sentence-ending punctuation")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    content = LINE + "\n"
    validate(content)

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(content)

    # Re-read the written file and re-validate it, byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != content:
        raise ValueError("written entry.txt does not match the entry text")
    validate(written)

    print(f"wrote {path} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
