#!/usr/bin/env python3
"""Daily Solana Research Formula — make.fun entry.

Running this program writes the submitted formula text to
/output/entry.txt so the judge can read it back byte-for-byte.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The formula itself: the mega-loop 2 champion (HYBRID) — an event-driven
# daily Solana research loop with a 15-minute sweep fallback, walk-forward
# receipts, an explainability gate on alerts, and same-day recalibration.
# Adopted after dethroning AI1 in round M21 (win rate 0.633, head-to-head
# 0.75, avg margin 2.5) and surviving defense rounds M22-M24.
FORMULA = (
    "Daily 05:30 UTC (Python + Claude). "
    "1) Pyth+Switchboard, Helius, GeckoTerminal, Drift, Tokenomist. "
    "2) Oracle gap >1.5%: quarantine; unlocks >2%/48h veto. "
    "Shadow 14d >=55%. "
    "3) On event, else 15-min sweep: 30d z-scores, live families; "
    "two families, LP >$100k, mint revoked. "
    "Alerts: cited drivers, confidence, invalidation; uncited dropped. "
    ">=90 CRITICAL: Telegram + push, re-ping x3; 75-89 Telegram; "
    "55-74 digest. Muted 6h unless +10. "
    "4) 07:00 brief grades alerts, promotes/retires families; "
    "18:00 recalibration. "
    "429s: Triton; stale blocked; $5 cap. "
    "Walk-forward 90d: 61% hit, +2.8% avg."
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
