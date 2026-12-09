"""Bet-ledger formula for AI Shorts: open on the end result, then let every
claim die in the next beat. The hook is a bet the creator stakes against
their own agent, the captions are a ledger that marks each wrong number,
and the re-hooks are the forecasts failing one by one until the bet
settles and stakes tomorrow's Short. The entry text is a fixed string;
the program only writes it to the output directory named by
MAKEFUN_OUTPUT_DIR (or the current directory when that variable is
unset), so repeated runs produce identical bytes.
"""

import os

ENTRY_TEXT = (
    "06:00 balance 'This should've failed'; 'I bet it loses.' "
    "Claims die next beat; rehook 8s/16s/24s. "
    "Captions: Montserrat lines bottom, wrong no red, WRONG yellow. "
    "Kling 2.1 30fps, ElevenLabs, CapCut, Resolve 19. "
    "02:00/03:30/05:00 fail; sell fails; 'Double or nothing?' "
    "Agent 3-Me 2."
)


def main():
    assert 1 <= len(ENTRY_TEXT) <= 280, "entry must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print("wrote %d characters to %s" % (len(ENTRY_TEXT), path))


if __name__ == "__main__":
    main()
