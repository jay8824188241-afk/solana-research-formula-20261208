#!/usr/bin/env python3
"""Daily Solana Research Formula — writes the contest entry to /output/entry.txt."""
import sys
from pathlib import Path

ENTRY = (
    "Daily Solana Loop, 07:00 UTC cron + 15-min polls: "
    "1) Ingest: Helius RPC/webhooks (whale flows, TPS), Birdeye+Dune (price/liquidity), "
    "Pyth (oracle check), LunarCrush (sentiment). "
    "2) Score: Muse Spark tags narratives; Python: 30d z-scores, liquidity-adjusted momentum. "
    "3) Signal iff |price z|>2.5 AND volume>3x median AND inflow>$500k/1h AND Pyth agrees <1%. "
    "4) Alert Telegram/Slack by severity; 4h hash dedupe, re-alert iff score +20%; log Postgres, 08:00 digest reviews hits. "
    "5) Survive: token-bucket limits, $5/day LLM cap, backoff retries, Birdeye->Jupiter fallback, stale>15min pages on-call."
)

def gate_check(text: str) -> None:
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside 1-600"
    assert "\n" not in text, "entry must be single-line"

def main() -> None:
    gate_check(ENTRY)
    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {dest}")

if __name__ == "__main__":
    main()
