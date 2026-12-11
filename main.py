#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD closing price
for tomorrow (Friday 2026-12-11) and the single catalyst behind it.

The call, grounded in the market as of Thursday 2026-12-10:
- BTC traded near $47,870 after spiking to $51,100 on Fed day (Dec 9),
  when the Fed hiked 25bp to 4.00-4.25%.
- US spot Bitcoin ETFs absorbed $809.12M across three straight days
  (Mon $213.88M, Tue $418.13M, Wed $177.11M, Farside Investors) -- the
  first steady demand after roughly $7.8B of outflows over six weeks,
  led by Fidelity's FBTC and BlackRock's IBIT.
- The flow is spot, not leverage: open interest is flat and funding is
  near zero, so ETF desks buying spot to create shares is the buyer
  that lifts price back to the Fed-day high.

The program is fully deterministic: the same sentence is written on
every run. It reads nothing from the network, the environment, or the
filesystem, and needs nothing beyond the Python 3 standard library.
"""

import os

# The entry: one sentence, 139 characters, exact price, tomorrow,
# one catalyst (the $809M three-day spot-ETF inflow streak).
CALL = (
    "BTC closes tomorrow at $51,100, rising as spot ETF desks extend "
    "their $809M three-day inflow streak, lifting spot back to the "
    "Fed-day high."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check the gate before writing anything: the sealed scorer
    # accepts 1-160 UTF-8 characters, not only whitespace, in one text.
    # Fail loudly here rather than ship an entry the gate rejects.
    assert 1 <= len(CALL) <= 160, f"call is {len(CALL)} chars, gate allows 1-160"
    assert CALL.strip() == CALL, "call has leading/trailing whitespace"
    assert "\n" not in CALL, "call must be a single line"
    assert CALL.count(".") == 1 and CALL.endswith("."), "call must be one sentence"
    assert "$51,100" in CALL and "tomorrow" in CALL, "call needs price and day"
    os.makedirs("/output", exist_ok=True)
    # Write the sentence exactly, with no trailing newline: the gate
    # counts every character, and the file must be 1-160 characters.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)
    # The grader reads outputs as another user: leave the file readable
    # by everyone (0644), never the 0600 a tempfile would give it.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
