"""Christmas Day Bitcoin Call entry.

Writes one short English Bitcoin analysis ending in a concrete
Christmas Day 2026 price call to /output/entry.txt.

Stdlib only, no network, deterministic.
"""

import os

ENTRY_PARTS = [
    "Bitcoin fell off a cliff and is bouncing.",
    "December opened at $58,914, hit $61,500, then crashed to $40,884.",
    "On 4 December it opened at $52,853, printed a $42,000 low and closed at $45,500.",
    "It now trades near $46,500, down 21% month to date and up 6-8% in 24 hours on $46 billion volume.",
    "The bounce is real but capped: US spot ETFs lost $1.38 billion in December, $715.6 million on 3 December alone, after a record $5.78 billion November outflow.",
    "New supply is thin \u2014 the April 2024 halving cut issuance to about 450 BTC a day.",
    "Call: $48,000 on Christmas Day, range $43,000-$54,000, confidence 55%.",
    "Wrong if a daily close falls below $43,000 (retest $41,000) or above $52,000 (squeeze to $55,000+).",
]


def build_entry():
    """Join the entry parts into the single submitted text."""
    return " ".join(part.strip() for part in ENTRY_PARTS)


def validate(text):
    """Gate check: 1-800 UTF-8 characters, not whitespace only."""
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if not 1 <= len(text) <= 800:
        raise ValueError("entry must be 1-800 characters, got %d" % len(text))
    return text


def main():
    text = validate(build_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
