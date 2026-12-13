"""Bitcoin next Friday: one number, one reason, picked from five calls."""

import os

# Scoring notes (wit / voice / twist, each out of 5):
# 0: wit 3, voice 3, twist 2 - round number, reason is vague.
# 1: wit 4, voice 4, twist 3 - ETF flow angle, a little crowded.
# 2: wit 5, voice 5, twist 5 - winner: extreme fear after a brutal year, crowded shorts, one green US session forces covering.
# 3: wit 3, voice 4, twist 3 - miner selling, timing is loose.
# 4: wit 4, voice 3, twist 4 - weekend gap idea, voice is dry.
CANDIDATES = [
    "$48,000 next Friday: buyers keep defending the same shelf, so sellers run out of patience first.",
    "$54,500 next Friday: steady ETF inflows meet thin weekend books, so modest demand moves price fast.",
    "$51,240 next Friday: sentiment at extreme fear after a brutal year leaves shorts crowded, so one green US session forces covering into thin liquidity.",
    "$46,800 next Friday: miners sell into weak bids while macro data keeps risk appetite on hold.",
    "$52,750 next Friday: a quiet week compresses range until Friday options expiry pulls price to the magnet strike.",
]

BEST_INDEX = 2


def main():
    line = CANDIDATES[BEST_INDEX]
    assert "\n" not in line
    assert len(line) <= 160
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
