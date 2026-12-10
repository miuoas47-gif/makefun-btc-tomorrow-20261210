"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt): an exact BTC/USD closing price for Friday
2026-12-11 and the one catalyst behind it.

Grounded on 2026-12-10 facts: BTC reclaimed $50,000, trading near
$50,200 and up about 6% in 24 hours, while US spot Bitcoin ETFs took
in $632 million across two straight inflow sessions (Dec 7: +$214M,
Dec 8: +$418.1M), with BlackRock's IBIT returning to inflows.
"""

import os

CALL = (
    "BTC closes tomorrow at $52,000 as two straight days of $632 million "
    "in spot ETF inflows keep the breakout above $50,000 alive."
)


def validate(text: str) -> None:
    """Self-check: the call must be one sentence, 1-160 chars, UTF-8."""
    text.encode("utf-8")
    assert 1 <= len(text) <= 160, f"call is {len(text)} chars, must be 1-160"
    assert text.strip(), "call must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), (
        "call must be exactly one sentence ending with a single period"
    )


def main() -> int:
    validate(CALL)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
