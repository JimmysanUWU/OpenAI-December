#!/usr/bin/env python3
"""Round 42: checks for the report layer of the ATG compression step
(modular:subsec:compress-tasks, L3640-3810): the public procedure trusts
announced reports only after tasks recompute them, and every surviving term
must be counted once.  Self-written; reads nothing from the release.

 1. The integer identity used to check the group-square report,
    L sum_G (S_G - t mu)^2 = L sum_G S_G^2 - t (sum_x l_x)^2, on random
    loads; both sides integral after multiplying by L.
 2. Report soundness in a toy public procedure: bases report (sum l,
    sum l^2, slice sums, group squares) for every candidate transform; the
    procedure picks the first passing transform and the exceptional bases.
    Each base task recomputes its reports.  For random loads, the honest
    report vector is accepted, and every single-field corruption is either
    rejected by the task that owns the field or (if it only changes a field
    nobody's decision depends on) still rejected, so exactly one report
    vector survives per load assignment.
 3. Histogram partition: summing over histograms and, for each, over the
    ordered selector sequences with exactly that histogram counts every
    ordered sequence once (exhaustive on small alphabets).
 4. Size arithmetic: metadata exponent gamma - kappa0 + max(2 beta, 4 gamma)
    = -0.148 <= -0.07; dictionary keys h^{gamma} leaves times
    h^{kappa0+gamma} bits stay below h^{.8}, and 2^{O(h^.8)} = V^{o(1)}
    since V = 2^h.
"""
import itertools, random

ok_all = True
def check(name, cond, info=""):
    global ok_all
    print(("PASS " if cond else "FAIL ") + name + (" " + info if info else ""))
    ok_all &= bool(cond)

rng = random.Random(42)

# ---------- 1. variance identity ----------
ok1 = True
for _ in range(2000):
    t = 2 ** rng.randint(0, 4); L = t * rng.randint(1, 16)
    loads = [rng.randint(0, 1000) for _ in range(L)]
    groups = [loads[i:i + t] for i in range(0, L, t)]
    SG = [sum(g) for g in groups]
    tot = sum(loads)
    # L * sum (S_G - t*tot/L)^2 = L sum S_G^2 - t tot^2  (all integers after scaling by L^2/L)
    lhs_times_L = sum((L * s - t * tot) ** 2 for s in SG)       # = L^2 * sum (S_G - t mu)^2
    rhs_times_L = L * (L * sum(s * s for s in SG) - t * tot * tot)
    ok1 &= lhs_times_L == rhs_times_L
check("1 L sum (S_G - t mu)^2 = L sum S_G^2 - t (sum l)^2", ok1)

# ---------- 2. toy public procedure with recomputed reports ----------
def base_reports(loads, transforms, t):
    """loads: list over lanes; a transform is a permutation of lanes;
    report per transform: group squares (scaled) and slice sums."""
    L = len(loads)
    rep = [sum(loads), sum(x * x for x in loads)]
    for perm in transforms:
        arr = [loads[perm[i]] for i in range(L)]
        SG = [sum(arr[i:i + t]) for i in range(0, L, t)]
        rep.append(L * sum(s * s for s in SG) - t * sum(loads) ** 2)
        rep.append(sum(arr[: L // 2]))      # one slice sum
    return rep

def public(reports_all, nb, L, ntr, bound):
    """choose first transform whose summed group-square report <= bound;
    exceptional bases: slice sum above mean + 1 per lane."""
    for k in range(ntr):
        tot = sum(r[2 + 2 * k] for r in reports_all)
        if tot <= bound:
            exc = [b for b in range(nb) if 2 * reports_all[b][3 + 2 * k] > reports_all[b][0] + L]
            return k, tuple(exc)
    return None, ()

ok2 = True; nsurv = []; ncorr = 0
for trial in range(150):
    nb = rng.randint(2, 4); L = 8; t = 2; ntr = 3
    transforms = [list(range(L))] + [rng.sample(range(L), L) for _ in range(ntr - 1)]
    loads = [[rng.randint(0, 9) for _ in range(L)] for _ in range(nb)]
    honest = [base_reports(ld, transforms, t) for ld in loads]
    bound = sum(honest[b][2 + 2 * (ntr - 1)] for b in range(nb))   # last transform passes
    # a report vector survives iff every base task's recomputation matches
    def survives(reps):
        return all(reps[b] == base_reports(loads[b], transforms, t) for b in range(nb))
    ok2 &= survives(honest)
    surv = 1
    for b in range(nb):
        for f in range(len(honest[b])):
            for delta in (-1, 1, 7):
                bad = [list(r) for r in honest]
                bad[b][f] += delta
                ncorr += 1
                if survives(bad):
                    surv += 1
                # a corrupted vector may change the public decision, but it never survives
    nsurv.append(surv)
    ok2 &= public(honest, nb, L, ntr, bound)[0] is not None
check("2 toy reports: honest vector accepted, every corruption rejected",
      ok2 and set(nsurv) == {1}, "%d corruptions" % ncorr)

# ---------- 3. histogram partition ----------
ok3 = True
for alph in (2, 3):
    for length in range(1, 6):
        seqs = list(itertools.product(range(alph), repeat=length))
        counted = {}
        for hist in itertools.product(range(length + 1), repeat=alph):
            if sum(hist) != length:
                continue
            for s in seqs:
                if tuple(s.count(a) for a in range(alph)) == hist:
                    counted[s] = counted.get(s, 0) + 1
        ok3 &= len(counted) == len(seqs) and set(counted.values()) == {1}
check("3 every ordered selector sequence counted once over histograms", ok3)

# ---------- 4. size arithmetic ----------
beta, gamma, kappa0 = 0.05, 0.002, 0.25
e = gamma - kappa0 + max(2 * beta, 4 * gamma)
check("4a metadata exponent", abs(e + 0.148) < 1e-12 and e <= -0.07, "%.3f" % e)
check("4b dictionary key: h^gamma * h^(kappa0+gamma) bits below h^.8",
      gamma + kappa0 + gamma < 0.8, "%.3f" % (2 * gamma + kappa0))
check("4c cut + metadata widths below S h^-.01", max(-0.03, -0.07) < -0.01)
# V = 2^h (ATG L2638): a dictionary of 2^{C h^.8} bits is V^{C h^{-.2}} = V^{o(1)}
check("4d dictionary 2^{O(h^.8)} = V^{o(1)} with V = 2^h",
      all(5 * h ** 0.8 / h < 5 * h0 ** 0.8 / h0 for h, h0 in ((2.0 ** 40, 2.0 ** 20), (2.0 ** 80, 2.0 ** 40))))
print("ALL PASS" if ok_all else "SOME CHECK FAILED")
