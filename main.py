#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — the ajitama egg.

Ask a ramen cook how to rescue a 50-cent packet of instant noodles
and the answer is one ingredient: a jammy soy-marinated egg. The yolk
is still molten when you cut it open, and it melts into the thin salty
broth and turns it silk. Nothing else changes — same packet, same
three minutes — but the bowl suddenly tastes like the house special
at a ramen bar.

The script below keeps that one sentence honest: it runs the line
through a row of small independent checks (length, single line,
whitespace, control characters, no links, no wallet strings, and the
egg actually named), writes it to /output/entry.txt, then reads the
file back and refuses to finish unless it matches exactly.
"""

from pathlib import Path

CHAR_LIMIT = 180
SENTENCE = "Drop in a jammy soy-marinated egg — its molten yolk turns the salty broth silk, and suddenly a 50-cent packet eats like a ramen bar's signature bowl."
MUST_NAME = "egg"
LINK_MARKERS = ("http://", "https://", "www.", "0x")


def check_length(text):
    if len(text) > CHAR_LIMIT:
        return f"too long: {len(text)} chars, limit {CHAR_LIMIT}"
    return None


def check_not_empty(text):
    if not text:
        return "sentence is empty"
    return None


def check_no_double_space(text):
    if "  " in text:
        return "sentence contains a double space"
    return None


def check_single_line(text):
    if "\n" in text or "\r" in text:
        return "sentence must fit on one line"
    return None


def check_whitespace(text):
    if text != text.strip():
        return "sentence has leading or trailing whitespace"
    return None


def check_no_control_chars(text):
    if any(ord(ch) < 32 for ch in text):
        return "sentence contains a control character"
    return None


def check_no_links_or_wallets(text):
    for marker in LINK_MARKERS:
        if marker in text:
            return f"sentence contains forbidden marker {marker!r}"
    return None


def check_names_upgrade(text):
    if MUST_NAME not in text.lower():
        return "sentence must name the upgrade (the egg)"
    return None


CHECKS = (
    check_not_empty,
    check_length,
    check_single_line,
    check_no_double_space,
    check_whitespace,
    check_no_control_chars,
    check_no_links_or_wallets,
    check_names_upgrade,
)


def pick_output_path():
    try:
        Path("/output").mkdir(parents=True, exist_ok=True)
        return Path("/output/entry.txt")
    except OSError:
        return Path("entry.txt")


def main():
    failures = [msg for fn in CHECKS if (msg := fn(SENTENCE)) is not None]
    if failures:
        raise SystemExit("entry rejected: " + "; ".join(failures))
    path = pick_output_path()
    path.write_text(SENTENCE, encoding="utf-8")
    if path.read_text(encoding="utf-8") != SENTENCE:
        raise SystemExit(f"read-back mismatch in {path}")
    print(f"Wrote {len(SENTENCE)} characters to {path}")
    print(SENTENCE)


if __name__ == "__main__":
    main()
