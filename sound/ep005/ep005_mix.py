"""Ep. 005 (10 Oct 2025 crash, the account that deposited 28 hours early) sound plan, same engine as ep. 001-004.

  - teaser: heist piece in full, a bass hit on every cut, black + sub drop + title
  - narration: music only in places, every stop a smooth fade that ends before the next line (never under Thomas)
  - act 1: pulse; act 2 (the notice): dry explainer; act 3: drums build, out + hit on the T-minus cards
  - act 4 (the fall): 'vault_run' at 'key', fades before d10; act 5 (the exit): dry, hits on the numbers
  - act 6 (the name): memory_piano; acts 7-8: dry; finale: the heist piece returns, fades on the end card

Usage: python3 sound/ep005/ep005_mix.py <voice_dir> <out.wav>   (writes <out>.timeline.json too)
"""
import json
import os
import sys

import numpy as np
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import episode_mix as EM  # noqa: E402
from sting_design import SR  # noqa: E402

V = lambda i, p=0.5: [("voice", i), ("pause", p)]
SECTION = 1.2
FADE = ("music", "fade:4.0", -2.8)   # starts 2.8 s before the end of the line, ends before the next one

P = []
# ---------------- TEASER ----------------
P += [("level", "teaser"), ("music", "full"), ("pause", 1.2)]
P += [("voice", "t1"), ("hit",), ("pause", 0.9), ("card", 2.0)]          # the deposit line
P += [("voice", "t2"), ("hit",), ("pause", 0.9)]
P += [("voice", "t3"), ("hit",), ("pause", 0.9)]
P += [("voice", "t4"), ("hit",), ("pause", 0.9)]
P += [("voice", "t5"), ("hit",), ("pause", 0.9), ("card", 1.6)]          # $19 BILLION
P += [("voice", "t6"), ("hit",), ("pause", 0.9)]
P += [("voice", "t7"), ("pause", 0.25), ("hit",), ("music", "fade")]
P += [("pause", 1.4), ("drop",), ("card", 4.6)]                          # title
# ---------------- THOMAS (intro, dry) ----------------
P += V("i1", .5) + V("i2", .6) + [("voice", "i3"), ("hit",), ("pause", SECTION + .4)]
# ---------------- ACT 1: THE DEPOSIT ----------------
P += [("card", 1.5), ("level", "narration"), ("music", "pulse@3")] \
    + V("a1", .7) + V("a2", .7) + V("a3", .6) + V("a4", .7) + V("a5", .6) + V("a6", .6) \
    + [("voice", "a7"), ("hit",), ("pause", .8)] + [("voice", "a8")] + [FADE] + [("pause", .9)] \
    + V("a9", .6) + [("voice", "a10"), ("hit",), ("pause", SECTION)]
# ---------------- ACT 2: THE NOTICE (dry, the explainer) ----------------
P += [("hit",), ("card", 2.8)] + V("b1", .6) + V("b2", .6) + V("b2b", .6) + V("b3", .6) \
    + [("voice", "b4"), ("pause", .3), ("card", 2.4)] + V("b5", .7) + V("b6", .7) \
    + [("voice", "b7"), ("hit",), ("pause", .3), ("card", 2.0)] \
    + V("b8", .6) + [("voice", "b9"), ("hit",), ("pause", .9)] + V("b10", SECTION)
# ---------------- ACT 3: THE COUNTDOWN ----------------
P += [("hit",), ("card", 3.2), ("track", "heist"), ("level", "narration"), ("music", "drums@3")] \
    + V("c1", .6) + V("c2", .7) + V("c3", .6) + V("c3b", .6) + [("voice", "c4")] + [FADE] + [("pause", .6)] \
    + [("hit",), ("card", 3.2)] + V("c5", .8) + [("voice", "c6"), ("pause", .5)] \
    + [("hit",), ("card", 2.4)] + V("c7", .9) + V("c8", .7) + [("voice", "c9"), ("hit",), ("pause", SECTION)]
# ---------------- ACT 4: THE FALL ----------------
P += [("track", "vault_run"), ("level", "key"), ("music", "full")] \
    + V("d1", .6) + V("d2", .7) + V("d3", .6) + V("d4", .8) + V("d5", .6) + V("d6", .6) + V("d7", .6) + V("d8", .7) + V("d9", .7) \
    + [("voice", "d9b"), ("music", "fade:4.0", -2.8), ("pause", 1.0)] \
    + V("d10", .6) + [("voice", "d11"), ("hit",), ("pause", 1.0)] \
    + [("voice", "d12"), ("pause", .3), ("card", 2.0)] + V("d13", .8) + V("d14", SECTION)
# ---------------- ACT 5: THE EXIT (dry, hits on the numbers) ----------------
P += [("card", 1.5)] + V("e1", .7) + V("e2", .7) + [("voice", "e3"), ("hit",), ("pause", .3), ("card", 2.4)] \
    + V("e4", .8) + [("voice", "e5"), ("hit",), ("pause", .9)] + V("e6", .9) + [("voice", "e7"), ("hit",), ("pause", SECTION)]
# ---------------- ACT 6: THE NAME (memory_piano) ----------------
P += [("hit",), ("card", 2.8), ("track", "memory_piano"), ("level", "feature"), ("music", "full@3")] \
    + V("f1", .7) + V("f2", .7) + V("f3", .7) + V("f4", .7) + V("f5", .7) + [("voice", "f6")] + [FADE] + [("pause", .9)] \
    + V("f7", .7) + V("f8", SECTION)
# ---------------- ACT 7: THE BILL (dry) ----------------
P += [("card", 2.4)] + V("g1", .6) + V("g1b", .7) + V("g2", .7) + V("g3", .7) + V("g4", SECTION)
# ---------------- ACT 8: THE LETTER (dry) ----------------
P += [("hit",), ("card", 2.8)] + V("h1", .6) + V("h2", .7) + V("h3", .6) + V("h3b", .7) + V("h4", .8) \
    + [("voice", "h5"), ("hit",), ("pause", .9)] + V("h6", .8) + V("h7", SECTION)
# ---------------- FINALE ----------------
P += [("card", 1.5), ("track", "heist"), ("level", "key"), ("music", "full@3")] \
    + V("k1", .7) + V("k2", .7) + V("k3", .7) + V("k4", .8) + V("k5", 1.0) + V("k6", 1.0) + V("k7", 1.2) \
    + [("music", "fade"), ("pause", EM.END_FADE + 0.5)]

PLAN = P

if __name__ == "__main__":
    mix, total = EM.render(sys.argv[1], PLAN)
    wavfile.write(sys.argv[2], SR, (np.stack([mix, mix], 1) * 32767).astype(np.int16))
    json.dump(EM.LAST_TIMELINE, open(os.path.splitext(sys.argv[2])[0] + ".timeline.json", "w"), indent=1)
    print("wrote", sys.argv[2], f"{total:.1f}s")
