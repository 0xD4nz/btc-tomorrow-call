#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one single-sentence, exact BTC/USD close call for tomorrow
(2026-12-11) to /output/entry.txt.

Anchor (checked 2026-12-10, ~05:24 UTC):
  - BTC ~$48,900-$49,700, +3% on the day; 24h range $47,333-$50,990
    (CoinGecko via Bybit/MetaMask price pages; Finnhub Binance BTC/USDT
    $48,754 at 05:21 UTC).
  - Dec 5 capitulation low $43,018, Dec 3 close $52,761, Dec 9 close
    $49,342-$50,420 (CoinMarketCap / Finnhub).
  - Fear & Greed 5 (Extreme Fear).
Thesis: the flush to $43,018 trapped shorts; the bounce is a squeeze,
and tomorrow it clears the $51,000 round number / Dec 10 high.
Invalidation: a close under the $47,333 24h low kills the call.
"""

import os

ENTRY = (
    "BTC closes tomorrow at $51,250, clearing $51,000 as shorts trapped by "
    "the Dec 5 flush to $43,018 cover through the $50,990 high, invalid "
    "below $47,333."
)

MAX_CHARS = 160


def main() -> None:
    text = ENTRY.strip()
    # Gate: /output/entry.txt is UTF-8 text of 1 to 160 characters,
    # not only white space; one sentence, one line.
    assert text, "entry must not be empty"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over {MAX_CHARS}"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "$51,250" in text, "entry must state the exact close price"
    assert "tomorrow" in text, "entry must date the call to tomorrow"
    text.encode("utf-8")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

    print(f"{len(text)}/{MAX_CHARS} chars")
    print(text)


if __name__ == "__main__":
    main()
