"""BTC Tomorrow call generator.

Snapshot (2026-12-08T05:22Z, live at build time):
  CoinGecko $47,386 (-0.82% / 24h)
  Coinbase $47,363; 24h open $47,810.85, high $48,736.65, low $46,048.81
  Kraken $47,360; 24h low $46,034.40, high $48,736.60, VWAP (24h) $47,465.79
Structure: rejected at $48.7k, trading below open and VWAP - lower-highs grind.
Thesis: one direction only - a retest-and-break of the $46k shelf within 24h.
"""
import os

# Structured parts of the call - assembled below, not a single blob.
DIRECTION = "falls"
TARGET_LOW = "$46,035"
TARGET_CLOSE = "$45,800"
DEADLINE = "9 Dec 00:00 UTC"
CATALYST = (
    "sellers who rejected $48,737 still hold price below VWAP and the "
    "24h open, so the $46k shelf gives way"
)
INVALIDATION = "a 1-hour close above $48,800"


def build_call() -> str:
    first = (
        f"Tomorrow BTC {DIRECTION}: it breaks the {TARGET_LOW} low and "
        f"closes near {TARGET_CLOSE} by {DEADLINE}."
    )
    second = f"Catalyst: {CATALYST}; invalidation is {INVALIDATION}."
    return first + " " + second


def main() -> None:
    text = build_call()
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
