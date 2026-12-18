"""Write one excuse for missing a meeting to the output directory.

The whole entry is a single sentence: a shower rehearsal that went so
well the brain filed the real meeting under already done. A named
witness and an exact time keep it specific instead of a generic
calendar excuse, and the word count stays inside the twenty-word cap.
"""

import os
import re

EXCUSE = (
    "Sorry, I rehearsed this meeting in the shower at 7:12 "
    "and even Greg applauded, so my brain marked it done."
)


def output_path():
    """Return where entry.txt belongs for this run."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def check(text):
    """Fail loudly if the line ever drifts outside the gate.

    One sentence means exactly one terminator followed by whitespace
    or the end of the string, so a time like 7:12 never miscounts.
    The character window and the twenty-word cap come from the rules.
    """
    sentences = re.findall(r"[.!?](?:\s|$)", text)
    if len(sentences) != 1:
        raise ValueError("excuse must be exactly one sentence")
    if not 1 <= len(text) <= 150:
        raise ValueError("excuse must be 1 to 150 characters")
    if len(text.split()) > 20:
        raise ValueError("excuse must be at most 20 words")
    if not text.strip():
        raise ValueError("excuse must not be blank")


def main():
    check(EXCUSE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    with open(path, encoding="utf-8") as handle:
        written = handle.read().strip()
    if written != EXCUSE:
        raise ValueError("entry.txt did not read back as written")
    check(written)


if __name__ == "__main__":
    main()
