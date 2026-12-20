"""Round 193: which parts of the Sha paper ([34] in BSD) does BSD cite, how often, and which have a
scripted round in this review. Usage: python3 bsd_sha_import_coverage.py <BSD paper text>
A citation counts as scripted if one of its numbered locations starts with a prefix that a round
scripted (table below, maintained by hand from ROUNDS.md), and as partly scripted if it names only the
whole of §7.3 or §7.5, of which some subsections are scripted. Everything else is read only.
"""
import re, sys, collections
scripted = {  # prefix -> rounds
    "7.3.6": "171", "7.3.7": "169", "7.3.8": "170", "7.5.3": "168", "7.5.4": "168", "7.18": "171",
    "16.1": "184", "16.3": "172", "17.1": "185-186", "17.2": "173", "17.3": "187", "17.5": "186",
    "17.15": "187", "13.1": "179", "13.3": "179", "13.2.5": "190", "4": "101-104", "14": "189",
    "18.1": "192", "18.5": "192", "21": "126, 160-163", "15.21": "188", "25": "88-96, 138, 161",
    "22.2": "collision theorem", "3.12": "earlier", "3.20": "179", "3.22": "179", "24": "84-91",
    "26": "93-96, 139", "27": "90", "28": "91",
}
partial = {"7.3", "7.5"}
text = open(sys.argv[1]).read()
text = re.sub(r"-\s*\n\s*", "", text); text = re.sub(r"\s+", " ", text)
cites = [m.strip() for m in re.findall(r"\[34, ([^\]]*)\]", text)]
cnt = collections.Counter(cites)
def status(loc):
    nums = re.findall(r"\d+(?:\.\d+)*", loc)
    hits = [n for n in nums if any(n == p or n.startswith(p + ".") for p in scripted)]
    if hits: return "scripted"
    if nums and all(n in partial for n in nums): return "partly"
    return "read"
tot = collections.Counter()
for loc, n in cnt.most_common():
    s = status(loc); tot[s] += n
    print(f"{n:3d}  {s:8s} {loc}")
T = sum(tot.values())
print(f"\n{T} citations of [34] in BSD: scripted {tot['scripted']} ({100*tot['scripted']/T:.0f}%), "
      f"partly (whole of 7.3 or 7.5) {tot['partly']} ({100*tot['partly']/T:.0f}%), read only {tot['read']} ({100*tot['read']/T:.0f}%)")
read_only = collections.Counter()
for loc, n in cnt.items():
    if status(loc) == "read":
        for num in re.findall(r"\d+(?:\.\d+)*", loc): read_only[num] += n
print("read-only locations by citations:", ", ".join(f"{k} ({v})" for k, v in read_only.most_common(15)))
print("PASS (audit printed)")
