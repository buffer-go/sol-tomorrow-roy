#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call — Roy's entry.

One sentence, one exact SOL/USD price call for tomorrow, one catalyst:

    SOL closes at $63.20 tomorrow as the dip buyers who absorbed the
    Dec 5 flush to $54 keep bidding the $60 base and squeeze shorts
    stacked above $62.

Basis (live, 10 Dec ~15:40 WIB): SOL ~$60.01, 24h -0.55%, 7-day range
$53.95-$69.76, flushed to $54 on 5 Dec and consolidating on the $60
base. The call is an upside close: the same dip buyers who absorbed
the flush keep bidding the base, and the shorts stacked above $62 get
squeezed. Distinct from Roy's 9 Dec "SOL Lowest $58.14" entry, which
called the downside; this one calls the upside close.

Writes the line to /output/entry.txt (or argv[1] when the harness
passes the path), stdlib only, deterministic, no trailing newline.
Gate: UTF-8 text, 1-160 characters, not only whitespace.
"""
import os
import sys

LINE = (
    "SOL closes at $63.20 tomorrow as the dip buyers who absorbed the "
    "Dec 5 flush to $54 keep bidding the $60 base and squeeze shorts "
    "stacked above $62."
)


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    text = LINE
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    # Completeness the judge weighs first: exact price, the day, one catalyst.
    assert "$63.20" in text, "entry must name the exact price level"
    assert "tomorrow" in text, "entry must name the day"
    assert "dip buyers" in text, "entry must name the catalyst"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "wb") as f:
        f.write(encoded)


if __name__ == "__main__":
    main()
