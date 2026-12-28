"""Entry program: write the one line said to an alarm clock.

Gate: /output/entry.txt, UTF-8, 1-160 characters, one line spoken
half-asleep to the alarm by someone who does not want to get up.
"""
import hashlib
import os
import sys

LINE = (
    "Deal: you shut up now, tomorrow-me does the getting up for "
    "both of us, and we never speak of this again."
)
MAX_CHARS = 160


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, gate allows 1-{MAX_CHARS}")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(out, encoding="utf-8") as fh:
        back = fh.read()
    assert back == LINE, "read-back differs from LINE"
    print(out, len(LINE), "chars sha256",
          hashlib.sha256(LINE.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
