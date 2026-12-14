"""L04 check: reproduces every number in lista-L04-brownian-constructions (answer key).

Run: python Listas/check/L04-check.py   (deterministic: exact computation, quadrature, seeded simulation; asserts only).
"""
import math
import numpy as np
from scipy.integrate import quad, dblquad
from scipy.stats import binom, norm

rng = np.random.default_rng(20261212)

# Q1: E Z^{2n} = (2n-1)!! = (2n)!/(2^n n!)
for n in range(1, 7):
    m = quad(lambda z: z**(2 * n) * norm.pdf(z), -np.inf, np.inf)[0]
    assert abs(m - math.factorial(2 * n) / (2**n * math.factorial(n))) < 1e-8 * m
assert [math.factorial(2 * n) // (2**n * math.factorial(n)) for n in (1, 2, 3)] == [1, 3, 15]

# Q5: Kalman recursion vs direct projection from the covariance matrix
s, d, c, a, nmax = 1.0, 0.5, 1.0, 0.9, 7
P = [s * s]
for _ in range(nmax):
    P.append(s * s + a * a * d * d * P[-1] / (c * c * P[-1] + d * d))
assert abs(P[1] - 1.162) < 1e-12 and abs(P[2] - 1.166647) < 5e-7
Pinf = (0.9525 + math.sqrt(0.9525**2 + 1)) / 2
assert abs(Pinf - 1.166767) < 5e-7 and abs(P[-1] - Pinf) < 1e-8
# covariance of X_0..X_N: X_k = sum_{j<=k} a^{k-j} eps_j (eps_0 absent since X_0 = 0)
N = nmax
CX = np.zeros((N + 1, N + 1))
for i in range(N + 1):
    for j in range(N + 1):
        CX[i, j] = s * s * sum(a**(i - l) * a**(j - l) for l in range(1, min(i, j) + 1))
CY = c * c * CX + d * d * np.eye(N + 1)              # Cov(Y_i, Y_j)
for n in range(1, N + 1):                            # P_n = Var(X_n | Y_0..Y_{n-1})
    cxy = c * CX[n, :n]
    Pn = CX[n, n] - cxy @ np.linalg.solve(CY[:n, :n], cxy)
    assert abs(Pn - P[n - 1]) < 1e-10, (n, Pn, P[n - 1])
# filter on one seeded path equals the regression estimate
eps = rng.normal(0, s, N + 1); eta = rng.normal(0, d, N + 1)
X = np.zeros(N + 1)
for k in range(N):
    X[k + 1] = a * X[k] + eps[k + 1]
Y = c * X + eta
xpred, Pk = 0.0, s * s                               # hat X_{1/0} = 0, P_1
for n in range(1, N + 1):
    Z = Y[n] - c * xpred
    xfilt = xpred + c * Pk / (c * c * Pk + d * d) * Z
    direct = (c * CX[n, :n + 1]) @ np.linalg.solve(CY[:n + 1, :n + 1], Y[:n + 1])
    assert abs(xfilt - direct) < 1e-10
    xpred, Pk = a * xfilt, s * s + a * a * d * d * Pk / (c * c * Pk + d * d)

# Q6: bridge density g for p = 2 integrates to 1 and has covariance s^t - st
pt = lambda t, x: np.exp(-x * x / (2 * t)) / np.sqrt(2 * np.pi * t)
t1, t2 = 0.3, 0.7
g = lambda x2, x1: np.sqrt(2 * np.pi) * pt(t1, x1) * pt(t2 - t1, x2 - x1) * pt(1 - t2, -x2)
L = 8
assert abs(dblquad(g, -L, L, -L, L)[0] - 1) < 1e-7
assert abs(dblquad(lambda x2, x1: x1 * x2 * g(x2, x1), -L, L, -L, L)[0] - (t1 - t1 * t2)) < 1e-7
assert abs(dblquad(lambda x2, x1: x1 * x1 * g(x2, x1), -L, L, -L, L)[0] - (t1 - t1 * t1)) < 1e-7

# Q8: SRW maximum, Kolmogorov distance to |N(0,1)|
def kdist(n):
    sf = lambda m: binom.sf(math.ceil((m + n) / 2) - 1, n, 0.5)       # P(S_n >= m)
    ms = np.arange(0, n + 2)
    pge = np.array([sf(m) + sf(m + 1) for m in ms]); pge[0] = 1.0       # P(M_n >= m)
    cdf = 1 - np.append(pge[1:], 0.0)                                    # P(M_n <= m)
    F = 2 * norm.cdf(ms / np.sqrt(n)) - 1
    left = np.append(0.0, cdf[:-1])
    return max(np.abs(cdf - F).max(), np.abs(left - F).max())
# discrete reflection principle by exact enumeration for small n
import itertools
n = 12
counts = {}
for xi in itertools.product((-1, 1), repeat=n):
    S = np.cumsum(xi); M = max(0, S.max())
    for m in range(1, n + 1):
        counts[m] = counts.get(m, 0) + (M >= m)
for m in range(1, n + 1):
    ref = binom.sf(math.ceil((m + n) / 2) - 1, n, .5) + binom.sf(math.ceil((m + 1 + n) / 2) - 1, n, .5)
    assert abs(counts[m] / 2**n - ref) < 1e-12
D = {n: kdist(n) for n in (100, 400, 1600)}
assert abs(D[100] - 0.079589) < 5e-7 and abs(D[400] - 0.039869) < 5e-7 and abs(D[1600] - 0.019944) < 5e-7
assert abs(math.sqrt(2 / math.pi) - 0.797885) < 5e-7
assert abs(math.sqrt(1600) * D[1600] - math.sqrt(2 / math.pi)) < 1e-3
# Monte Carlo sanity for n = 400
Mn = np.maximum(np.cumsum(rng.choice([-1, 1], size=(20_000, 400)), axis=1).max(axis=1), 0) / 20
assert abs(Mn.mean() - math.sqrt(2 / math.pi)) < 0.05

# Q10: Schauder functions: s t + sum_{n<20} sum_k g(s) g(t) = s ^ t at dyadic points; B^(m) is the dyadic interpolation
def g_nk(n, k, t):
    lo, mid, hi = k * 2.0**-n, (k + 0.5) * 2.0**-n, (k + 1) * 2.0**-n
    h = 2.0**(n / 2)
    return np.where(t <= lo, 0.0, np.where(t <= mid, h * (t - lo), np.where(t <= hi, h * (hi - t), 0.0)))
pts = np.array([0.125, 0.3125, 0.5, 0.75, 0.9375])
for s_ in pts:
    for t_ in pts:
        tot = s_ * t_ + sum(float(np.sum(g_nk(n, np.arange(2**n), s_) * g_nk(n, np.arange(2**n), t_))) for n in range(20))
        assert abs(tot - min(s_, t_)) < 1e-12
assert abs(g_nk(3, 2, (2.5) / 8) - 2.0**(-3 / 2 - 1)) < 1e-15            # tent height 2^{-n/2-1}
m = 5
N0 = rng.standard_normal(); Nn = [rng.standard_normal(2**n) for n in range(m)]
grid = np.linspace(0, 1, 2**m + 1); fine = np.linspace(0, 1, 2**(m + 3) + 1)
Bm = lambda t: t * N0 + sum(np.sum(g_nk(n, np.arange(2**n)[:, None], t[None, :]) * Nn[n][:, None], axis=0) for n in range(m))
assert np.allclose(Bm(fine), np.interp(fine, grid, Bm(grid)), atol=1e-12)

print("L04 checks passed: D_n =", {k: round(v, 6) for k, v in D.items()})
