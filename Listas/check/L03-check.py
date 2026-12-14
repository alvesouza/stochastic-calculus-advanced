"""L03 check: reproduces every number in lista-L03-continuous-time-martingales (answer key).

Run: python Listas/check/L03-check.py   (deterministic: closed forms, scipy BVP/quadrature, seeded simulation; asserts only).
"""
import numpy as np
from scipy.integrate import solve_bvp, quad

rng = np.random.default_rng(20261212)

# Q7 part 3: sup_t (B_t - t) ~ Exp(2). Grid simulation on [0, H] with Brownian-bridge correction for the max
# between grid points: given endpoints x, y and step dt, P(max >= z) = exp(-2 (z-x)(z-y)/dt) when x, y < z.
mu, H, dt, P = 1.0, 12.0, 1e-2, 40_000
zs = np.array([0.25, 0.5, 1.0])
hit = np.zeros((P, zs.size), bool)
x = np.zeros(P)
for k in range(int(H / dt)):
    y = x + np.sqrt(dt) * rng.standard_normal(P) - mu * dt
    for j, z in enumerate(zs):
        below = (x < z) & (y < z)
        pc = np.where(below, np.exp(-2 * (z - x) * (z - y) / dt), 1.0)
        hit[:, j] |= rng.random(P) < pc
    x = y
emp = hit.mean(axis=0)
se = np.sqrt(emp * (1 - emp) / P)
assert np.all(np.abs(emp - np.exp(-2 * mu * zs)) < 3 * se + 2e-3), (emp, np.exp(-2 * zs))   # 2e-3: horizon truncation

# Q8: Poisson, lambda = 2, t = 1.5: E N_t^2 = lam t + lam^2 t^2 = E A_t; E sigma_k = k / lam
lam, t, n = 2.0, 1.5, 400_000
N = rng.poisson(lam * t, n)
assert abs((N**2).mean() - (lam * t + lam**2 * t**2)) < 3 * (N**2).std() / np.sqrt(n)
EA = lam * t + 2 * lam * quad(lambda u: lam * u, 0, t)[0]         # E A_t = lam t + 2 lam int_0^t lam u du
assert abs(EA - (lam * t + lam**2 * t**2)) < 1e-12
k = 3
sig = rng.exponential(1 / lam, (n, k)).sum(axis=1)
assert abs(sig.mean() - k / lam) < 3 * sig.std() / np.sqrt(n)

# Q9: exit from (a, b) = (-1, 2), lambda = 1/2
a, b, l = -1.0, 2.0, 0.5
c = np.sqrt(2 * l)
f1 = np.cosh((b + a) / 2 * c) / np.cosh((b - a) / 2 * c)
f2 = np.sinh(b * c) / np.sinh((b - a) * c)
f3 = np.sinh(-a * c) / np.sinh((b - a) * c)
assert abs(f1 - 0.479349) < 5e-7 and abs(f2 - 0.362039) < 5e-7 and abs(f1 - (f2 + f3)) < 1e-12
xs = np.linspace(a, b, 201)
def solve(left, right):
    s = solve_bvp(lambda x, u: np.vstack([u[1], 2 * l * u[0]]),
                  lambda ua, ub: np.array([ua[0] - left, ub[0] - right]), xs, np.ones((2, xs.size)), tol=1e-10)
    return s.sol(0.0)[0]
assert abs(solve(1, 1) - f1) < 1e-6 and abs(solve(1, 0) - f2) < 1e-6        # u(a), u(b) boundary data
assert abs(np.sinh(b * 1e-6) / np.sinh((b - a) * 1e-6) - 2 / 3) < 1e-9
# simulation of P(T_a < T_b) with bridge correction for both barriers (small dt)
P, dt = 40_000, 1e-3
x = np.zeros(P); alive = np.ones(P, bool); lowfirst = np.zeros(P, bool)
while alive.any():
    idx = np.flatnonzero(alive)
    y = x[idx] + np.sqrt(dt) * rng.standard_normal(idx.size)
    xa = x[idx]
    pa = np.where((xa > a) & (y > a), np.exp(-2 * (xa - a) * (y - a) / dt), 1.0)
    pb = np.where((xa < b) & (y < b), np.exp(-2 * (b - xa) * (b - y) / dt), 1.0)
    ha = rng.random(idx.size) < pa
    hb = rng.random(idx.size) < pb
    lowfirst[idx[ha & ~hb]] = True
    both = ha & hb
    lowfirst[idx[both]] = rng.random(both.sum()) < 0.5        # O(dt) ambiguity, negligible
    alive[idx[ha | hb]] = False
    x[idx] = y
p = lowfirst.mean()
assert abs(p - 2 / 3) < 3 * np.sqrt(p * (1 - p) / P) + 2e-3, p

# Q10: sigma_a has the inverse Gaussian density f; Laplace transform for lambda >= -1/2; E M_{sigma_a}
a = 1.0
f = lambda s: a / np.sqrt(2 * np.pi * s**3) * np.exp(-(a - s)**2 / (2 * s))
def lap(lmb):
    """int_0^inf e^{-lmb s} f(s) ds, exponents combined to avoid overflow; split at 1 for the s^{-3/2} tail."""
    g = lambda s: a / np.sqrt(2 * np.pi * s**3) * np.exp(-lmb * s - (a - s)**2 / (2 * s))
    return quad(g, 0, 1, limit=200)[0] + quad(g, 1, np.inf, limit=400, epsabs=1e-12)[0]
for lmb in (-0.5, -0.3, 0.0, 0.5, 1.0, 3.0):
    val = lap(lmb)
    assert abs(val - np.exp(-a * (np.sqrt(1 + 2 * lmb) - 1))) < 1e-6, (lmb, val)
assert abs(np.exp(-(np.sqrt(3) - 1)) - 0.480922) < 5e-7
for m_ in (-1.0, 0.5, 1.0, 2.0, 3.0):
    lmb = m_**2 / 2 - m_
    EM = np.exp(-m_ * a) * lap(lmb)
    target = 1.0 if m_ <= 1 else np.exp(-2 * a * (m_ - 1))
    assert abs(EM - target) < 1e-6, (m_, EM)
assert abs(np.exp(-2) - 0.135335) < 5e-7

print("L03 checks passed (sup survival", np.round(emp, 4), "; P(Ta<Tb) sim %.4f)" % p)
