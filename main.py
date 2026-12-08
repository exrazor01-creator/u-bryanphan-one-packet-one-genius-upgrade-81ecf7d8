"""One Packet, One Genius Upgrade entry.

One vivid sentence naming the single best real-world upgrade for a
packet of instant noodles.

The upgrade is a jammy soy-marinated egg (ajitama): a chef recognises
it as the genuine ramen-bar trick, and the molten yolk does real work —
it enriches the thin, salty broth into something silk. One ingredient,
no extra cooking, and the bowl stops tasting like a 50-cent packet.

Pure Python standard library only.
"""

import os

MAX_CHARS = 180

LINE = (
    "Drop in a jammy soy-marinated egg — its molten yolk turns the salty "
    "broth silk, and suddenly a 50-cent packet eats like a ramen bar's "
    "signature bowl."
)


def validate(line: str) -> None:
    """Validate the entry line against the bounty rules."""
    if not line:
        raise ValueError("LINE must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"LINE is {len(line)} chars, over the {MAX_CHARS}-char limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("LINE must not contain control characters")
    if line != line.strip():
        raise ValueError(
            "LINE must not have leading/trailing whitespace "
            "(single line, 1-180 chars, no trailing newline)"
        )
    if "egg" not in line.lower():
        raise ValueError("LINE must name the upgrade (the egg)")


def main() -> None:
    validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written and confirm it is exactly the validated
    # line: the grader reads this file, so a partial or altered write must
    # fail loudly here instead of shipping a broken entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError(f"{path} does not contain the validated line")
    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
