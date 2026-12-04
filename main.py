#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — entry program.

Writes one short BTC price forecast for the close of 6 December 2026
(the day after entries close on 5 December) to entry.txt in the output
directory the make.fun grader reads.
"""

import os

PREDICTED_CLOSE_USD = 54_800


def build_entry() -> str:
    """Compose the forecast text around the predicted close."""
    price = f"${PREDICTED_CLOSE_USD:,}"
    return (
        f"BTC closes Dec 6 at {price}. The 24h flush ran $59,565 to "
        "$50,730 (-15%) and the $50k bid held; spot is back at $52,853. "
        "Selling that cannot break $50k exhausts, and short covering "
        "retraces half the drop. Wrong if a close under $50,700 revives "
        "the flush."
    )

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    text = build_entry().strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text and not text.isspace(), "entry must not be only whitespace"
    assert f"${PREDICTED_CLOSE_USD:,}" in text, "entry must name the call"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
