"""L06 check: reproduces every number in lista-L06-semimartingales-quadratic-variation (answer key).

Run: python Listas/check/L06-check.py   (deterministic: closed forms, scipy quadrature, seeded simulation; asserts only).
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.special import erf
from scipy.stats import norm

rng = np.random.default_rng(20261206)

# ---------------------------------------------------------------- Q5 (LG 4.23): Gaussian martingale, f(t) = t^2
# Independent Gaussian increments with variances df_i: E[(V - f(1))^2] = 2 sum df_i^2 exactly.
f = lambda t: t**2
for n, target in ((10, None), (100, 0.026666), (1000, None)):
    df = np.diff(f(np.linspace(0, 1, n + 1)))
    mse = 2 * (df**2).sum()
    assert abs(mse - 8 / (3 * n) * (1 - 1 / (4 * n**2))) < 1e-14          # 2 n(4n^2-1)/(3 n^4)
    if target is not None:
        assert abs(mse - target) < 1e-6, mse
n = 100
df = np.diff(f(np.linspace(0, 1, n + 1)))
V = ((np.sqrt(df) * rng.standard_normal((200_000, n)))**2).sum(axis=1)  # realised QV of M_t = W_{t^2}
assert abs(V.mean() - 1) < 3 * V.std() / np.sqrt(V.size)
assert abs(((V - 1)**2).mean() - 0.026666) < 5e-4

# ---------------------------------------------------------------- Q7 (original): brackets of two semimartingales
s1, s2, rho, mu = 1.0, 2.0, 0.6, 0.5
assert abs(rho * s1 * s2 - 1.2) < 1e-15 and abs(np.sqrt(s1**2 * s2**2) - 2.0) < 1e-15
N = 2**16
dt = 1.0 / N
dW = np.sqrt(dt) * rng.standard_normal((2, N))
W2 = np.concatenate([[0.0], np.cumsum(dW[1])])
dX = s1 * dW[0] + mu * dt
dY = s2 * (rho * dW[0] + np.sqrt(1 - rho**2) * dW[1]) + 0.5 * (W2[:-1] + W2[1:]) * dt   # int W^2 ds, trapezoid
qv = {}
for k in (4, 8, 12, 16):                                        # subdivisions with 2^k intervals
    m = 2**(16 - k)
    X = np.add.reduceat(dX, np.arange(0, N, m)); Y = np.add.reduceat(dY, np.arange(0, N, m))
    qv[k] = ((X**2).sum(), (Y**2).sum(), (X * Y).sum())
qx, qy, qxy = qv[16]
sd = np.sqrt(2 / N)                                             # sd of a realised variance / sigma^2
assert abs(qx - 1) < 4 * sd and abs(qy - 4) < 4 * 4 * sd and abs(qxy - 1.2) < 4 * 2 * sd, qv[16]
assert abs(qxy) <= np.sqrt(qx * qy)                             # Kunita-Watanabe for the realised sums (Cauchy-Schwarz)
# (d): E T = 1/s1^2 = 1 for T = exit time of s1 W from (-1, 1); Brownian-bridge correction for crossings between steps.
P, h = 20_000, 1e-3
x = np.zeros(P); T = np.zeros(P); alive = np.ones(P, bool); t = 0.0
while alive.any():
    idx = np.flatnonzero(alive)
    y = x[idx] + s1 * np.sqrt(h) * rng.standard_normal(idx.size)
    xa = x[idx]
    pu = np.where((xa < 1) & (y < 1), np.exp(-2 * (1 - xa) * (1 - y) / (s1**2 * h)), 1.0)
    pl = np.where((xa > -1) & (y > -1), np.exp(-2 * (xa + 1) * (y + 1) / (s1**2 * h)), 1.0)
    out = (rng.random(idx.size) < pu) | (rng.random(idx.size) < pl)
    t += h
    T[idx[out]] = t - h / 2                                     # crossing time inside the step, O(h) error
    alive[idx[out]] = False
    x[idx] = y
assert abs(T.mean() - 1 / s1**2) < 3 * T.std() / np.sqrt(P) + 2e-3, T.mean()
assert abs(T.var() - 2 / 3) < 0.05                               # E T^2 = 5/3 for (-1, 1): sanity of the simulator

# ---------------------------------------------------------------- Q9 (KS 5.25): Lenglart bound vs exact, W stopped at T ~ Exp(1)
eps = 2.0
exact = 1 / np.cosh(eps * np.sqrt(2.0))                         # P(exit of (-2,2) before T) = E e^{-tau}
assert abs(exact - 0.117800) < 5e-7, exact
deltas = np.linspace(0.01, 50, 5000)
bound = (1 - np.exp(-deltas)) / eps**2 + np.exp(-deltas)        # E(delta ^ T)/eps^2 + P(T >= delta)
assert np.all(bound >= exact) and abs(bound.min() - 0.25) < 1e-6
P, h = 100_000, 1e-3
Texp = rng.exponential(1.0, P)
x = np.zeros(P); hit = np.zeros(P, bool); alive = np.ones(P, bool); t = 0.0
while alive.any():
    idx = np.flatnonzero(alive)
    step = np.minimum(h, Texp[idx] - t)                         # last step ends exactly at T
    y = x[idx] + np.sqrt(step) * rng.standard_normal(idx.size)
    xa = x[idx]
    pu = np.where((xa < eps) & (y < eps), np.exp(-2 * (eps - xa) * (eps - y) / step), 1.0)
    pl = np.where((xa > -eps) & (y > -eps), np.exp(-2 * (xa + eps) * (y + eps) / step), 1.0)
    out = (rng.random(idx.size) < pu) | (rng.random(idx.size) < pl)
    hit[idx[out]] = True
    t += h
    alive[idx[out | (Texp[idx] <= t)]] = False
    x[idx] = y
ph = hit.mean()
assert abs(ph - exact) < 3 * np.sqrt(ph * (1 - ph) / P) + 1e-3, ph

# ---------------------------------------------------------------- Q10 (original): inverse Bessel(3)
a = 1.0
g = lambda t: (2 * norm.cdf(a / np.sqrt(t)) - 1) / a
chi3 = lambda r: np.sqrt(2 / np.pi) * r**2 * np.exp(-r**2 / 2)
vals = {0.5: 0.842701, 1.0: 0.682689, 2.0: 0.520500, 5.0: 0.345279}
mc = {}
for t, v in vals.items():
    assert abs(g(t) - v) < 5e-7 and abs(g(t) - erf(a / np.sqrt(2 * t)) / a) < 1e-14
    # quadrature: E[1/max(a, sqrt(t) R)], R ~ chi_3 (Newton's theorem); split at the kink r = a/sqrt(t)
    u = a / np.sqrt(t)
    q = quad(lambda r: chi3(r) / a, 0, u)[0] + quad(lambda r: chi3(r) / (np.sqrt(t) * r), u, np.inf)[0]
    assert abs(q - g(t)) < 1e-10, (t, q)
    B = np.array([a, 0, 0]) + np.sqrt(t) * rng.standard_normal((1_000_000, 3))
    X = 1 / np.linalg.norm(B, axis=1)
    se = X.std() / np.sqrt(X.size)
    assert abs(X.mean() - g(t)) < 3 * se and abs(X.mean() / g(t) - 1) < 0.01, (t, X.mean(), se)
    mc[t] = (X.mean(), se)
ts = np.linspace(0.05, 50, 20_001)            # below 0.05, 2 Phi - 1 rounds to 1 in floating point
assert np.all(np.diff(g(ts)) < 0) and g(1e6) < 1e-3              # strictly decreasing to 0
# Newton's theorem: average of 1/|y| over the sphere |y - x| = r is 1/max(a, r)
for r in (0.3, 1.0, 2.5):
    avg = 0.5 * quad(lambda c: 1 / np.sqrt(a**2 + r**2 + 2 * a * r * c), -1, 1)[0]
    assert abs(avg - 1 / max(a, r)) < 1e-12
# L^2 bound: E X_t^2 <= C / a^2 with C = 4 + 12^{3/2} e^{-3/2} / sqrt(2 pi)
C = 4 + 12**1.5 * np.exp(-1.5) / np.sqrt(2 * np.pi)
assert abs(C - 7.700) < 5e-4, C
def m2(t):
    """E|B_t|^{-2}: sphere average of |y|^{-2} is ln|(a+r)/(a-r)| / (2 a r); integrate against the law of sqrt(t) R."""
    s = np.sqrt(t)
    k = lambda r: np.log(abs((a + s * r) / (a - s * r))) / (2 * a * s * r) * chi3(r)
    return quad(k, 0, a / s, limit=200)[0] + quad(k, a / s, np.inf, limit=200)[0]
m2s = np.array([m2(t) for t in np.linspace(0.01, 20, 400)])
assert m2s.max() < C / a**2 and abs(m2(1e-4) - 1 / a**2) < 1e-3
opt = minimize_scalar(lambda t: -m2(t), bounds=(0.05, 5), method='bounded', options={'xatol': 1e-8})
sup_m2, t_star = -opt.fun, opt.x
assert abs(sup_m2 - 1.2847) < 5e-5 and abs(t_star - 0.222) < 5e-4 and sup_m2 >= m2s.max(), (sup_m2, t_star)
assert abs(m2(1.0) - np.mean(1 / np.sum((np.array([a, 0, 0]) + rng.standard_normal((1_000_000, 3)))**2, axis=1))) < 0.01
# divergence of E|B_s|^{-4}: int_eps^{1/2} r^{-4} r^2 dr = 1/eps - 2 -> infinity
assert quad(lambda r: r**-2, 1e-6, 0.5)[0] > 9e5
# one path: realised bracket sum (dX)^2 vs int X^4 ds on [0, 1], fine grid
N = 2**18
Bp = np.array([a, 0, 0]) + np.vstack([np.zeros(3), np.cumsum(np.sqrt(1 / N) * rng.standard_normal((N, 3)), axis=0)])
Xp = 1 / np.linalg.norm(Bp, axis=1)
real = (np.diff(Xp)**2).sum()
integ = np.trapezoid(Xp**4, dx=1 / N)
rel = abs(real / integ - 1)
assert rel < 0.02, (real, integ)

print("L06 checks passed (Q7 realised <X>,<Y>,<X,Y> = %.4f, %.4f, %.4f; E T sim %.4f; Q9 sim %.4f vs %.6f; "
      "Q10 MC t=1: %.5f +- %.5f vs %.6f; sup E X^2 = %.4f at t = %.3f; path bracket %.4f vs %.4f)"
      % (qx, qy, qxy, T.mean(), ph, exact, mc[1.0][0], mc[1.0][1], g(1.0), sup_m2, t_star, real, integ))
for k in (4, 8, 12, 16):
    print("  Q7 2^%-2d intervals: sum dX^2 = %.4f  sum dY^2 = %.4f  sum dXdY = %.4f" % ((k,) + qv[k]))
for t in vals:
    print("  Q10 t=%.1f closed form %.6f  MC %.6f (SE %.6f)" % (t, g(t), mc[t][0], mc[t][1]))
