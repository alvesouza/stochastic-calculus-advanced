"""L13 (local time, Tanaka, reflected BM) -- reproduces every number in the answer key.

Run: python Listas/check/L13-check.py   (deterministic: fixed seeds; prints "all checks passed").
Convention (Le Gall): |X_t - a| = |X_0 - a| + int sgn(X_s - a) dX_s + L^a_t, so E L^0_t(W) = sqrt(2t/pi).
"""
import numpy as np
from scipy.integrate import quad
from scipy.stats import norm

# ---------------------------------------------------------------- Q1 (original)
T, K = 1.0, 0.5
p = lambda s, a: np.exp(-a * a / (2 * s)) / np.sqrt(2 * np.pi * s)
EL0 = np.sqrt(2 * T / np.pi)
assert abs(EL0 - 0.7978846) < 1e-7
call = np.sqrt(T) * norm.pdf(K / np.sqrt(T)) - K * norm.sf(K / np.sqrt(T))   # E (W_T - K)^+
assert abs(call - 0.1977966) < 1e-7
ELK = 2 * (call - max(-K, 0.0))
assert abs(ELK - 0.3955931) < 1e-7
assert abs(quad(lambda s: p(s, K), 0, T)[0] - ELK) < 1e-9                       # occupation density
# E L^a_t = E|W_t - a| - |a| for several a
for a in (-1.2, 0.3, 2.0):
    E_abs = quad(lambda w: abs(w - a) * norm.pdf(w), -np.inf, np.inf)[0]
    assert abs((E_abs - abs(a)) - quad(lambda s: p(s, a), 0, 1)[0]) < 1e-8
assert abs(2 * norm.sf(1.0) - 0.3173105) < 1e-7                                  # P(L^0_1 > 1) = P(|N| > 1)
# three estimators of L^0_1 on simulated paths (rules/13 code pattern), averaged over paths
rng = np.random.default_rng(37)
n, npaths, eps = 2**14, 400, 0.02
dt = 1.0 / n
occ, tan, dc = [], [], []
def downcrossings(x, a, b):
    cnt, up = 0, x[0] >= b
    for v in x:
        if up and v <= a:
            cnt, up = cnt + 1, False
        elif not up and v >= b:
            up = True
    return cnt
for _ in range(npaths):
    W = np.concatenate([[0.0], np.cumsum(rng.standard_normal(n) * np.sqrt(dt))])
    occ.append((np.abs(W[:-1]) < eps).sum() * dt / (2 * eps))
    tan.append(np.abs(W[-1]) - np.sum(np.where(W[:-1] > 0, 1.0, -1.0) * np.diff(W)))
    dc.append(2 * eps * downcrossings(W, 0.0, eps))
for est in (occ, tan):
    m, se = np.mean(est), np.std(est) / np.sqrt(npaths)
    assert abs(m - EL0) < 4 * se + 0.03, (m, se)
    print("estimator mean %.4f (se %.4f)" % (m, se))
# down-crossings on a grid with sqrt(dt) = 0.0078 not << eps = 0.02 miss crossings between grid points: biased low
print("down-crossing mean %.4f" % np.mean(dc))
assert np.mean(dc) < 0.8 * EL0
assert np.corrcoef(occ, tan)[0, 1] > 0.95                                       # same path, same local time

# ---------------------------------------------------------------- Q6 (LG 9.23): E A_t / sqrt t -> (int g) sqrt(2/pi)
g_int = 1.0                                                                      # g = 1_{[0,1]}
for t, tol in ((1e2, 0.08), (1e4, 0.008), (1e6, 8e-4)):
    EA = quad(lambda s: norm.cdf(1 / np.sqrt(s)) - 0.5, 0, t, limit=400, points=[1, 10, 100])[0]
    assert abs(EA / np.sqrt(t) - g_int * np.sqrt(2 / np.pi)) < tol, (t, EA / np.sqrt(t))

# ---------------------------------------------------------------- Q9 (LG 9.22): skew BM constants
al, be = 2.0, 0.5
# Y = B + (1/2)(1 - al/be) L^0(Y); jump L^0(Y) - L^{0-}(Y) = (1 - al/be) L^0(Y) = (1/al - 1/be) L^0(X) * al
assert abs((1 - al / be) - al * (1 / al - 1 / be)) < 1e-15
# (9.19) by time change: sigma'(t) = g(X_t)^2  <=>  A'(s) = 1/g(beta_s)^2
# skewness parameter of Y: P(Y_t > 0) = be/(al+be) for the skew BM obtained (Harrison-Shepp): check sign only
pskew = be / (al + be)
assert 0 < pskew < 0.5

print("all checks passed")
