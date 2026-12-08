#!/usr/bin/env python3
"""Daily Solana Research Formula — make.fun entry.

Running this program writes the submitted formula text to
/output/entry.txt so the judge can read it back byte-for-byte.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The formula itself: the mega-loop champion (AI1) — a daily Solana research
# loop with oracle-quarantine, shadow-validated signal families, an
# explainability gate on alerts, and same-day recalibration.
FORMULA = (
    "Daily 05:30 UTC (Python + Claude). "
    "1) Pyth+Switchboard, Helius, GeckoTerminal, Drift, Tokenomist. "
    "2) Oracle gap >1.5%: quarantine; unlocks >2%/48h veto. "
    "Families shadow 14d till >=55% hit rate. "
    "3) 15-min z-scores, live families; two families, LP >$100k, mint revoked. "
    "Alerts: cited drivers, confidence, invalidation; uncited dropped. "
    ">=90 CRITICAL: Telegram + push, re-ping till ack (max 3); 75-89 Telegram; "
    "55-74 digest. Muted 6h unless +10. "
    "4) 07:00 brief grades alerts, promotes/retires families; "
    "18:00 recalibration - same-day learning. Sunday demotes sub-45. "
    "429s: Triton; stale blocked; $5 cap."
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
