"""L01 check: reproduces every number in lista-L01-measure-conditional-expectation (answer key).

Run: python Listas/check/L01-check.py   (deterministic: exact quadrature + seeded simulation; asserts only).
"""
import numpy as np
from scipy.integrate import quad

# Q1: ||f_{i,n}||_p^p = ||g_n||_p^p = n^{p-1};  ||h_n||_p^p = a_n^p / (n (p+1))
for n in (3, 10, 50):
    for p in (1.0, 2.0, 3.0):
        g = quad(lambda x: n**p, 0, 1 / n)[0]
        assert abs(g - n**(p - 1)) < 1e-9 * n**p
        a = np.sqrt(n)
        h = quad(lambda x: (a * max(1 - n * x, 0.0))**p, 0, 1, points=[1 / n])[0]
        assert abs(h - a**p / (n * (p + 1))) < 1e-9 * max(1, a**p)
assert abs(quad(lambda x: n * (1 - n * x), 0, 1 / n)[0] - 0.5) < 1e-12        # a_n = n -> 1/2 (n = 50)

# Q2: counterexample on {1,2,3,4}
P = np.array([.25, .25, .25, .25]); Qm = np.array([.5, 0, 0, .5])
for S in ([0, 1], [0, 2]):
    assert abs(P[S].sum() - Qm[S].sum()) < 1e-15
assert P[0] != Qm[0]

# Q6: two unit exponentials, seeded simulation
rng = np.random.default_rng(20261212)
N = 1_000_000
X1, X2 = rng.exponential(size=N), rng.exponential(size=N)
S = X1 + X2

def binned_check(cond, target, value, nbins=10):
    """Within each quantile bin of `cond`, mean(target) must match mean(value) within 3 SE + bin-width slack."""
    edges = np.quantile(cond, np.linspace(0, 1, nbins + 1))
    idx = np.clip(np.searchsorted(edges, cond, side="right") - 1, 0, nbins - 1)
    for b in range(nbins):
        m = idx == b
        d = target[m] - value[m]
        assert abs(d.mean()) < 3 * d.std() / np.sqrt(m.sum()) + 1e-12, (b, d.mean())

binned_check(S, X1, S / 2)                                   # (a)
binned_check(S, (X1 < 3).astype(float), np.minimum(3 / S, 1))  # (b)
t = 1.0
Y = np.minimum(X1, t)                                        # (c): exact off the atom {X1 >= t}
assert np.all((Y + (X1 >= t))[X1 < t] == X1[X1 < t])
atom = 1 - t / np.expm1(t)
assert abs(atom - 0.41802) < 5e-6                                        # (d) atom value, t = 1
assert abs(atom - quad(lambda x: x * np.exp(-x), 0, t)[0] / (1 - np.exp(-t))) < 1e-12
m = X1 <= t
se = X1[m].std() / np.sqrt(m.sum())
assert abs(X1[m].mean() - atom) < 3 * se
assert abs(X1[~m].mean() - (t + 1)) < 3 * X1[~m].std() / np.sqrt((~m).sum())   # memorylessness in (c)

print("L01 checks passed")
