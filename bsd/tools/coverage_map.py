"""Coverage map (round 215): for each section n.m of a paper, the numbered results stated in it, the number of
citations it receives from the other papers of the release (from dependency_audit's parsing), and the rounds of
ROUNDS.md that name the section or one of its results with the paper's prefix (e.g. "RH Lemma 6.62", "Ш §7.3.4").
A round "names" a result if the label appears within 60 characters after the prefix in the same paragraph.
Usage: coverage_map.py PAPER.txt PREFIX_REGEX ROUNDS.md (e.g. "Ш|Sha") [CITING.txt KEY]...
This is a finding aid: a section with no naming round may still have been read inside a broader round, and a
naming round may only have read it. The hand-written DEPENDENCIES.md is the reviewed version.
"""
import re, sys, collections
paper, prefix, rounds_path = sys.argv[1:4]; pairs = list(zip(sys.argv[4::2], sys.argv[5::2]))
lines = open(paper).read().split("\n")
end = max(i for i, l in enumerate(lines) if l.strip() == "References")
sec_re = re.compile(r"^\s*(\d+)\.(\d+)\. [A-Z]"); res_re = re.compile(r"^\s*(Theorem|Proposition|Lemma|Corollary|Definition|Example) (\d+)\.(\d+)\b")
sections = []; cur = None
for i, l in enumerate(lines[:end]):
    m = sec_re.match(l)
    if m and i > 800:
        cur = f"{m.group(1)}.{m.group(2)}"; sections.append([cur, i, l.strip()[:70], []])
    r = res_re.match(l)
    if r and sections: sections[-1][3].append(f"{r.group(2)}.{r.group(3)}")
# citations into each section
cites = collections.Counter()
for path, key in pairs:
    t = open(path).read(); t = t[:t.rfind("References")]; t = re.sub(r"-\s*\n\s*", "", t); t = re.sub(r"\s+", " ", t)
    for m in re.finditer(r"\[" + re.escape(key) + r", ([^\]]*)\]", t):
        for part in re.split(r";|, (?=[A-Z§])| and ", m.group(1)):
            is_sec = bool(re.search(r"Section|§|Chapter", part))
            for num in re.findall(r"\d+\.\d+(?:\.\d+)*", part):
                if is_sec or num.count(".") >= 2: cites[("S", ".".join(num.split(".")[:2]))] += 1
                else: cites[("R", num)] += 1
# map results to their section
res2sec = {r: s[0] for s in sections for r in s[3]}
cites2 = collections.Counter()
for (kind, k), v in cites.items():
    cites2[k if kind == "S" else res2sec.get(k, "?" + k)] += v
rounds = re.split(r"\n(?=## Round |\*\*Round )", open(rounds_path).read())
def rnum(block):
    m = re.match(r"(?:## |\*\*)Round (\d+)", block); return m.group(1) if m else "pre"
named = collections.defaultdict(set)
for b in rounds:
    flat = re.sub(r"\s+", " ", b)
    for m in re.finditer(r"(?:" + prefix + r")\b", flat):
        window = flat[m.end():m.end() + 60]
        for mm in re.finditer(r"(§§?\s*)?(\d+\.\d+(?:\.\d+)*)", window):
            lab = mm.group(2)
            if mm.group(1) or lab.count(".") >= 2: named[".".join(lab.split(".")[:2])].add(rnum(b))
            elif lab in res2sec: named[res2sec[lab]].add(rnum(b))
print(f"{'section':8s} {'cited':>5s}  rounds naming it   title")
for s, i, title, res in sections:
    rr = sorted(named.get(s, set()), key=lambda x: (x == 'pre', int(x) if x.isdigit() else 0))
    print(f"{s:8s} {cites2.get(s, 0):5d}  {','.join(rr)[:30]:30s} {title}")
