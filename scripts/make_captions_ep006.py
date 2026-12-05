"""English captions (SRT) for ep. 006, from the exact voice timeline + the spoken lines turned back into
written form (digits, names, tickers). Timing: graphics/motion/ep006_full.timeline.json (voice events).
Usage: python3 scripts/make_captions_ep006.py  ->  episodes/publish/006-captions-en.srt
"""
import json
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
R = [("thirteen percent", "13%"), ("thirty-five minutes", "35 minutes"), ("almost three years", "almost 3 years"),
     ("forty-two thousand dollars", "$42,000"), ("forty-two thousand", "$42,000"),
     ("December the fifth, twenty twenty-six", "5 December 2026"),
     ("Thirteen years ago today, on December the fifth, twenty thirteen", "13 years ago today, on 5 December 2013"),
     ("a thousand dollars", "$1,000"), ("Mt. Gox", "Mt. Gox"), ("January twenty fifteen", "January 2015"),
     ("two hundred dollars", "$200"), ("eighty-five percent", "85%"), ("September twenty seventeen", "September 2017"),
     ("forty percent", "40%"), ("twenty thousand dollars", "$20,000"), ("eighty-four percent", "84%"),
     ("March twenty twenty", "March 2020"), ("May twenty twenty-one", "May 2021"),
     ("November twenty twenty-two", "November 2022"), ("fifteen thousand", "$15,000"),
     ("seventy-seven percent", "77%"), ("Sixteen months", "16 months"),
     ("December the first", "1 December"), ("four hundred and eighty-six times", "486 times"),
     ("October twenty twenty-five", "October 2025"), ("a hundred and twenty-six thousand dollars", "$126,000"),
     ("In twenty eighteen and twenty twenty-two", "In 2018 and 2022"),
     ("the autumn of twenty twenty-six", "the autumn of 2026"), ("nineteen seventies", "1970s"),
     ("November the twenty-fifth", "25 November"), ("November the thirtieth", "30 November"),
     ("December the second", "2 December"), ("Thursday, December the third", "Thursday, 3 December"),
     ("fourteen percent", "14%"), ("fifty thousand eight hundred dollars", "$50,800"),
     ("BIP three-sixty", "BIP-360"), ("Bit Paine", "BitPaine"), ("about seventeen years", "about 17 years"),
     ("Nearly three thousand coins", "Nearly 3,000 coins"), ("RSA two thousand and forty-eight", "RSA-2048"),
     ("fifty thousand dollars", "$50,000"), ("four billion dollars", "$4 billion"), ("fifty bitcoin", "50 bitcoin"),
     ("eighty percent", "80%"), ("end of January twenty twenty-seven", "end of January 2027"),
     ("sixty-four bytes", "64 bytes"), ("six and a half to seven million", "6.5 to 7 million"),
     ("Eight of the biggest", "8 of the biggest"), ("nine Bitcoin developers", "9 Bitcoin developers"),
     ("The nine developers", "The 9 developers"), ("in six words", "in 6 words"),
     ("published four papers", "published 4 papers"),
     ("he replies: there are things worse than that.", "he replies: \"There are things worse than that.\""),
     ("Then he writes: do not ignore this. Yes, we were briefed on something. Yes, it's a big deal.",
      "Then he writes: \"Do not ignore this. Yes, we were briefed on something. Yes, it's a big deal.\""),
     ("he wrote: assume anything", "he wrote: \"Assume anything"), ("elliptic curve cryptography.", "elliptic curve cryptography.\"")]
TEXT = {}
for d in json.load(open(os.path.join(ROOT, "sound/ep006/ep006_lines.json"))):
    t = d["text"]
    for a, b in R:
        t = t.replace(a, b)
    TEXT[d["id"]] = t
TL = json.load(open(os.path.join(ROOT, "graphics/motion/ep006_full.timeline.json")))
OUT = os.path.join(ROOT, "episodes/publish/006-captions-en.srt")
MAX = 84


def chunks(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    out = []
    for p in parts:
        while len(p) > MAX:
            cut = max(p.rfind(", ", 0, MAX), p.rfind(": ", 0, MAX), p.rfind("; ", 0, MAX))
            if cut < 20:
                cut = p.rfind(" ", 0, MAX)
            out.append(p[:cut + 1].strip())
            p = p[cut + 1:].strip()
        if p:
            out.append(p)
    # merge very short neighbours when they fit on one cue
    merged = []
    for c in out:
        if merged and len(merged[-1]) + 1 + len(c) <= MAX and (len(c) < 30 or len(merged[-1]) < 30):
            merged[-1] = merged[-1] + " " + c
        else:
            merged.append(c)
    return merged


def ts(t):
    t = max(0.0, t)
    h, r = divmod(int(round(t * 1000)), 3600000)
    m, r = divmod(r, 60000)
    s, ms = divmod(r, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    voices = [e for e in TL["events"] if e["kind"] == "voice"]
    cues = []
    for e in voices:
        text = TEXT[e["id"]]
        cs = chunks(text)
        total = sum(len(c) for c in cs)
        t = e["t"]
        for c in cs:
            d = e["dur"] * len(c) / total
            cues.append((t, t + d, c))
            t += d
    # no overlaps, small gap
    fixed = []
    for i, (a, b, c) in enumerate(cues):
        if i + 1 < len(cues):
            b = min(b, cues[i + 1][0] - 0.04)
        fixed.append((a, max(b, a + 0.6), c))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        for i, (a, b, c) in enumerate(fixed, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{c}\n\n")
    print(len(fixed), "cues ->", OUT)


if __name__ == "__main__":
    main()
