# Test of the two-variable Poisson step in ZP prop:windowconcentration (TeX ~L10540):
# for V = log|f| with f holomorphic on the bidisk of radii (r1, r2) and L >= sup of V on
# the torus T0 (radii r1, r2), check c^2 * E_{T0}(L - V) <= L - sup_{T1} V,
# where T1 has radii (r1/e, r2/e) and c = (e-1)/(e+1).
import numpy as np
rng = np.random.default_rng(7)
c = (np.e - 1) / (np.e + 1)
worst = np.inf; fails = 0; trials = 0
M = 128
th = 2 * np.pi * np.arange(M) / M
for t in range(400):
    deg = rng.integers(1, 7)
    coef = rng.normal(size=(deg + 1, deg + 1)) + 1j * rng.normal(size=(deg + 1, deg + 1))
    coef *= rng.exponential(1.0, size=coef.shape) ** 3
    r1, r2 = np.exp(-rng.uniform(0, 3)), np.exp(-rng.uniform(0, 3))
    def V(a, b):
        s = a[:, None]; w = b[None, :]
        tot = np.zeros((len(a), len(b)), dtype=complex)
        for i in range(deg + 1):
            for j in range(deg + 1):
                tot += coef[i, j] * s ** i * w ** j
        return np.log(np.abs(tot) + 1e-300)
    V0 = V(r1 * np.exp(1j * th), r2 * np.exp(1j * th))
    V1 = V(r1 / np.e * np.exp(1j * th), r2 / np.e * np.exp(1j * th))
    L = V0.max()
    lhs = c ** 2 * np.mean(L - V0)
    rhs = L - V1.max()
    trials += 1
    worst = min(worst, rhs - lhs)
    if lhs > rhs + 1e-6: fails += 1
print("trials", trials, "failures", fails, "min(rhs - lhs)", round(worst, 4))
