"""Bitcoin Price Tomorrow: one number, one reason.

Writes the call to /output/entry.txt (UTF-8, 1-280 chars).
Settlement: Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07.
"""

import os

ENTRY = (
    "Bitcoin: $43,000 at the Dec 6 daily close "
    "(Binance BTC/USDT, 00:00 UTC Dec 7). "
    "The Dec 4 low broke intraday and leverage is flushed, "
    "so with the daily RSI at 11 the selling exhausts and "
    "price steadies just above the broken level on thin "
    "weekend liquidity."
)


def main():
    # Gate self-check: 1-280 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
