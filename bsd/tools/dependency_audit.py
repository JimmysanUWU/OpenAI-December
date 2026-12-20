"""Dependency audit (round 215): every citation of one paper by another, grouped by the cited location and
classified as 'compare' (the sentence before the bracket says compare/see/cf./as in/similar/analogous/also/related)
or 'use'. Usage: dependency_audit.py PAPER.txt KEY [KEY ...]   (KEY is the bracket label, e.g. 31 or AH)
Prints, per key: totals, then each cited location with its count of uses and compares, most used first.
"""
import re, sys, collections
raw = open(sys.argv[1]).read()
body = raw[:raw.rfind("References")]
txt = re.sub(r"-\s*\n\s*", "", body); txt = re.sub(r"\s+", " ", txt)
cmp_words = re.compile(r"\b(compare|Compare|see|See|cf\.|Cf\.|as in|similar|analogous|also|related|For a related|following|Following)\b")
for key in sys.argv[2:]:
    pat = re.compile(r"\[" + re.escape(key) + r"(?:, ([^\]]*))?\]")
    locs = collections.defaultdict(lambda: [0, 0]); tot = [0, 0]
    for m in pat.finditer(txt):
        i = m.start(); start = max(txt.rfind(". ", 0, i) + 2, i - 250)
        kind = 1 if cmp_words.search(txt[start:i]) else 0
        loc = (m.group(1) or "(whole paper)").strip()
        for part in re.split(r";\s*", loc):
            locs[part][kind] += 1
        tot[kind] += 1
    print(f"== [{key}]: {sum(tot)} citations, {tot[0]} use, {tot[1]} compare")
    for loc, (u, c) in sorted(locs.items(), key=lambda kv: (-kv[1][0], -kv[1][1])):
        print(f"  use {u:3d}  compare {c:3d}  {loc}")
