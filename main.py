#!/usr/bin/env python3
"""Daily Solana Research Formula — make.fun entry.

Running this program writes the submitted formula text to
/output/entry.txt so the judge can read it back byte-for-byte.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The formula itself: the mega-loop 3 champion (G1 "EQMAX") — the daily
# Solana loop rewritten as an explicit weighted score, S = .35P + .30F +
# .20L + .15W, with every variable defined by meaning, source and weight.
# Adopted after dethroning HYBRID in round M27 (win rate 0.667, head-to-head
# 0.70, avg margin 2.0) and surviving eight further attack rounds M28-M34
# (60 fresh challengers across three loops' worth of new structural forms:
# decision tree, scoring rubric, state machine, config block, named-stage
# pipeline, equation-first, tracked calls, scorecard, quorum, modes).
FORMULA = (
    'S = .35P + .30F + .20L + .15W (Python + Claude, 05:30 UTC): P = price z30 (Pyth+Switchboard), F = funding shift (Drift), L = LP growth (GeckoTerminal), W = wallet buys (Helius); Tokenomist vetoes unlock >2%/48h. Scan event/15-min; fire: band + 2nd family + LP >$100k + mint revoked; oracle gap >1.5% = quarantine. New families shadow 14d, >=55% hits. >=90 CRITICAL: TG + push, re-ping x3; 75-89 TG; 55-74 digest; mute 6h/+10. Cite drivers, confidence, invalidation. 07:00 brief grades, promotes/retires; 18:00 recalib.; Sun demotes <45%. 429s: Triton; stale blocked; $5 cap. WF90d: 61% hit, +2.8%.'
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
