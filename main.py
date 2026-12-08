#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence (<=180 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Bloom black garlic oil \u2014 mayu \u2014 over the steaming noodles "
    "and the bowl turns smoky, glossy and bitter-sweet, each strand slicked "
    "with charred, nutty, almost coffee-dark heat."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} characters"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
