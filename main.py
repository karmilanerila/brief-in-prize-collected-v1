"""One tagline, written exactly as judged.

The line pitches the agent in three beats a reader can repeat after
one pass -- brief in, code shipped, prize collected -- then turns:
this is the agent the bounties themselves were warned about. It names
make.fun, says what the agent does (ships code) and what it gets
(the prize), and stops before explaining the joke.

The program validates the fixed line against the gate (UTF-8 text,
1 to 140 characters, one line, no edge whitespace), writes it to
entry.txt in the output folder, and reads it back byte-for-byte.
Standard library only, no network, deterministic on every run.

Validation is deliberately strict and happens before any write, so a
bad line can never reach entry.txt: length, single-line shape, and
edge whitespace are all checked, and the UTF-8 encoding is proven
before the bytes are written.
"""

import os

LINE = (
    "Brief in, code shipped, prize collected: "
    "the agent make.fun bounties were warned about."
)

# Gate limit from the brief: a one-line pitch of at most 140 characters.
MAX_CHARS = 140


def validate(text):
    if not isinstance(text, str) or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("tagline length outside 1..140 characters")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("tagline must be one unpadded line")
    text.encode("utf-8")
    return text


def main():
    data = validate(LINE).encode("utf-8")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise RuntimeError("entry.txt read-back mismatch")
    print("wrote entry.txt: %d characters, %d bytes" % (len(LINE), len(data)))


if __name__ == "__main__":
    main()
