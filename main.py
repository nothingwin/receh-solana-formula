#!/usr/bin/env python3
"""Daily Solana Research Formula — make.fun entry.

Running this program writes the submitted formula text to
/output/entry.txt so the judge can read it back byte-for-byte.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The formula itself: a daily, self-grading Solana research loop.
FORMULA = (
    "Sentinel, daily 05:30 UTC. "
    "1) Stream Pyth prices, Helius webhooks for labeled exchange/smart wallets, "
    "GeckoTerminal trades, Drift funding/OI to Postgres. "
    "2) Every 15 min compute return, volume/flow z-scores vs 30d, liquidity change. "
    "3) Require two signal families + LP >$100k, mint revoked; Claude ranks "
    "candidates, cites drivers, rejects unsupported narratives. "
    "4) Score >=80: Telegram watch alert; 60-79 dashboard; 07:00 brief grades "
    "outcomes, recalibrates weights. "
    "Same mint muted 6h unless +10. "
    "Retry with jitter; 3/4 source quorum; stale >5m flagged; per-source budgets; "
    "price-only fallback."
)


def render() -> str:
    """Return the formula as a single line of plain text."""
    return " ".join(FORMULA.split())


def main() -> None:
    text = render()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
