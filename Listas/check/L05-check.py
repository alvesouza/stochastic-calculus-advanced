"""L05 check: reproduces every number in lista-L05-brownian-path-properties (answer key).

Run: python Listas/check/L05-check.py   (deterministic: exact formulas via scipy + seeded simulation; asserts only).
Simulations avoid grid bias where a theorem allows it: the maximum of a Brownian path between two grid values
is sampled exactly (Brownian-bridge maximum), and zero/barrier crossings between grid values are accounted for
with the bridge crossing probability exp(-2(a-x)(a-y)/dt).
"""
import numpy as np
from scipy.integrate import quad, dblquad
from scipy.stats import norm, chi2
from scipy.special import zeta

V = "-v" in __import__("sys").argv          # -v prints the values quoted in the key


def show(*a):
    if V:
        print(*a)


def within(x, target, se, k=4.0):
    assert abs(x - target) < k * se, (x, target, se)


# ---------------------------------------------------------------- Q2  joint law of (M_t, B_t)
t = 1.0
f = lambda x, m: 2 * (2 * m - x) / np.sqrt(2 * np.pi * t**3) * np.exp(-(2 * m - x) ** 2 / (2 * t))
tot = dblquad(f, 0, np.inf, lambda m: -np.inf, lambda m: m)[0]            # m outer, x inner (x <= m)
assert abs(tot - 1) < 1e-8
pM = 2 * norm.sf(1.0)                                                       # P(M_1 >= 1) = P(|B_1| >= 1)
pMB = norm.sf(2.0)                                                          # P(M_1 >= 1, B_1 <= 0) = P(B_1 >= 2)
assert abs(dblquad(f, 1, np.inf, lambda m: -np.inf, lambda m: 0)[0] - pMB) < 1e-9
assert abs(pM - 0.31731) < 5e-6 and abs(pMB - 0.02275) < 5e-6
# marginal of M - B: density of y = m - x >= 0 equals 2 phi(y): check at y = 0.7
y = 0.7
assert abs(quad(lambda m: f(m - y, m), 0, np.inf)[0] - 2 * norm.pdf(y)) < 1e-9
rng = np.random.default_rng(5001)
N = 2_000_000
B1 = rng.standard_normal(N)
M1 = (B1 + np.sqrt(B1**2 - 2 * np.log(rng.random(N)))) / 2                 # exact max of the bridge on [0,1]
for est, p in (((M1 >= 1).mean(), pM), (((M1 >= 1) & (B1 <= 0)).mean(), pMB)):
    within(est, p, np.sqrt(p * (1 - p) / N))
within(M1.mean(), np.sqrt(2 / np.pi), M1.std() / np.sqrt(N))
within((M1 - B1).mean(), np.sqrt(2 / np.pi), (M1 - B1).std() / np.sqrt(N))
show("Q2", round(pM, 5), round(pMB, 5), round(np.sqrt(2 / np.pi), 5), (M1 >= 1).mean(), ((M1 >= 1) & (B1 <= 0)).mean())

# ---------------------------------------------------------------- Q3  Y_n = sum of n squared increments
for n in (1, 4, 10, 100):
    dens = lambda s: n * chi2.pdf(n * s, n)
    assert abs(quad(dens, 0, np.inf, limit=200)[0] - 1) < 1e-8
    assert abs(quad(lambda s: s * dens(s), 0, np.inf, limit=200)[0] - 1) < 1e-8
    assert abs(quad(lambda s: (s - 1) ** 2 * dens(s), 0, np.inf, limit=200)[0] - 2 / n) < 1e-8
    s0 = 0.8                                                                  # explicit Gamma form of the density
    from math import gamma
    assert abs(dens(s0) - n * (n * s0) ** (n / 2 - 1) * np.exp(-n * s0 / 2) / (2 ** (n / 2) * gamma(n / 2))) < 1e-10
phi = lambda xi, n: (1 - 2j * xi / n) ** (-n / 2)
assert abs(phi(1.0, 10**7) - np.exp(1j)) < 1e-6
n = 100
Y = ((rng.standard_normal((200_000, n)) / np.sqrt(n)) ** 2).sum(1)
within(Y.mean(), 1.0, np.sqrt(2 / n / len(Y)))
assert abs(Y.var() / (2 / n) - 1) < 0.02
within(np.exp(1j * 1.5 * Y).mean().real, phi(1.5, n).real, 1 / np.sqrt(len(Y)))
show("Q3 var n=100", Y.var(), "phi(1,1e7)", phi(1.0, 10**7))

# ---------------------------------------------------------------- Q4  Laplace transform of T_b (KS 8.4)
for b, al in ((1.0, 1.0), (0.5, 2.0), (2.0, 0.3)):
    lt = quad(lambda s: b / np.sqrt(2 * np.pi * s**3) * np.exp(-b * b / (2 * s) - al * s), 0, np.inf)[0]
    assert abs(lt - np.exp(-b * np.sqrt(2 * al))) < 1e-9
    A, Bc = b * b / 2, al                                                  # J = int t^{-3/2} e^{-A/t-Bt} dt
    J = quad(lambda s: s**-1.5 * np.exp(-A / s - Bc * s), 0, np.inf)[0]
    assert abs(J - np.sqrt(np.pi / A) * np.exp(-2 * np.sqrt(A * Bc))) < 1e-8
assert abs(np.exp(-np.sqrt(2)) - 0.24312) < 5e-6
show("Q4 E e^{-T_1}", np.exp(-np.sqrt(2)))

# ---------------------------------------------------------------- Q5  increments of (T_a): Laplace multiplicativity
# E e^{-al T_b} = E e^{-al T_a} E e^{-al (T_b - T_a)}, checked on the exact law T_c = c^2/Z^2 (from P(T_c<=t)=P(|B_t|>=c))
a, b, al = 0.6, 1.5, 0.8
Z1, Z2 = rng.standard_normal(10**6), rng.standard_normal(10**6)
Ta, Tba = a**2 / Z1**2, (b - a) ** 2 / Z2**2
e = np.exp(-al * (Ta + Tba))
within(e.mean(), np.exp(-b * np.sqrt(2 * al)), e.std() / np.sqrt(len(e)))

# ---------------------------------------------------------------- Q6  exit from (0, a) (KS 8.12)
a, x, al = 1.0, 0.3, 1.0
mu = np.sqrt(2 * al)
L0 = np.sinh((a - x) * mu) / np.sinh(a * mu)                                 # (8.27)
La = np.sinh(x * mu) / np.sinh(a * mu)                                       # (8.28)
assert abs(L0 + La - np.cosh((x - a / 2) * mu) / np.cosh(a / 2 * mu)) < 1e-12   # (8.29)


def series(s, c):  # (8.25) with c = x, (8.26) with c = a - x
    k = np.arange(-60, 61)
    return (np.sum((2 * k * a + c) * np.exp(-(2 * k * a + c) ** 2 / (2 * s))) / np.sqrt(2 * np.pi * s**3))


assert abs(quad(lambda s: np.exp(-al * s) * series(s, x), 0, np.inf, limit=400)[0] - L0) < 1e-8
assert abs(quad(lambda s: np.exp(-al * s) * series(s, a - x), 0, np.inf, limit=400)[0] - La) < 1e-8
# limits al -> 0 and -d/dal at 0
eps = 1e-6
Lt = lambda al: np.cosh((x - a / 2) * np.sqrt(2 * al)) / np.cosh(a / 2 * np.sqrt(2 * al))
assert abs(np.sinh(x * np.sqrt(2 * eps)) / np.sinh(a * np.sqrt(2 * eps)) - x / a) < 1e-6
assert abs((1 - Lt(eps)) / eps - x * (a - x)) < 1e-5
show("Q6", round(L0, 5), round(La, 5), x / a, x * (a - x))
# seeded simulation, step dt with Brownian-bridge crossing correction at both barriers
dt, P = 1e-4, 40_000
W = np.full(P, x); T = np.zeros(P); alive = np.ones(P, bool); hitA = np.zeros(P, bool)
sq = np.sqrt(dt)
while alive.any():
    idx = np.flatnonzero(alive)
    w0 = W[idx]; w1 = w0 + sq * rng.standard_normal(idx.size)
    pa = np.where(w1 < a, np.exp(-2 * (a - w0) * (a - w1) / dt), 1.0)
    p0 = np.where(w1 > 0, np.exp(-2 * w0 * w1 / dt), 1.0)
    u = rng.random(idx.size)
    ha = u < pa; h0 = (~ha) & (rng.random(idx.size) < p0)       # ponytail: ignores double crossing within a step (prob ~ e^{-1/dt})
    T[idx] += dt; W[idx] = w1
    hitA[idx[ha]] = True; alive[idx[ha | h0]] = False
within(hitA.mean(), x / a, np.sqrt(0.21 / P))
assert abs(T.mean() - x * (a - x)) < 0.01                          # time-grid bias <= dt/2 plus MC error
eT = np.exp(-al * T)
within((eT * ~hitA).mean(), L0, 0.5 / np.sqrt(P))
within((eT * hitA).mean(), La, 0.5 / np.sqrt(P))
show("Q6 sim", hitA.mean(), T.mean(), (eT * ~hitA).mean(), (eT * hitA).mean())

# ---------------------------------------------------------------- Q7  zeros of BM (SP 6.12), u=1, v=2, w=4
u, v, w = 1.0, 2.0, 4.0
pa_ = 1 - 2 / np.pi * np.arcsin(np.sqrt(u / v))
pb_ = np.arcsin(np.sqrt(u / w)) / np.arcsin(np.sqrt(u / v))
pc_ = np.sqrt(v / w)
assert abs(pa_ - 0.5) < 1e-12 and abs(pb_ - 2 / 3) < 1e-12 and abs(pc_ - 0.70711) < 5e-6
uu = 1e-7
assert abs(np.arcsin(np.sqrt(uu / w)) / np.arcsin(np.sqrt(uu / v)) - pc_) < 1e-6
# P(|N'|/|N| < r) = (2/pi) arctan r
r = 0.8
assert abs(quad(lambda z: 2 * norm.pdf(z) * (2 * norm.cdf(r * z) - 1), 0, np.inf)[0] - 2 / np.pi * np.arctan(r)) < 1e-10
P, m = 200_000, 64                                                   # survival via bridge correction (exact in mean)
X = np.sqrt(u) * rng.standard_normal(P)
surv = np.ones(P)
for k in range(2 * m):                                               # m steps on [u, v], then m steps on [v, w]
    dtz = (v - u) / m if k < m else (w - v) / m
    Xn = X + np.sqrt(dtz) * rng.standard_normal(P)
    surv *= np.where(X * Xn > 0, 1 - np.exp(-2 * X * Xn / dtz), 0.0)
    X = Xn
    if k == m - 1:
        sv = surv.copy()
within(1 - sv.mean(), pa_, np.sqrt(0.25 / P))
within(surv.mean() / sv.mean(), pb_, 2 * np.sqrt(1 / P) / sv.mean())
show("Q7", pa_, pb_, pc_, 1 - sv.mean(), surv.mean() / sv.mean())

# ---------------------------------------------------------------- Q8  not 1/2-Hoelder (SP 9.6)
xs = np.linspace(0.01, 12, 4000)
lo = xs * np.exp(-xs**2 / 2) / (np.sqrt(2 * np.pi) * (xs**2 + 1)); hi = np.exp(-xs**2 / 2) / (np.sqrt(2 * np.pi) * xs)
assert np.all(lo < norm.sf(xs)) and np.all(norm.sf(xs) < hi)
cstar = np.sqrt(2 * np.log(2))
assert abs(cstar - 1.17741) < 5e-6
# one path at level n = 22: max |dB| / sqrt(n 2^-n) against sqrt(2 log 2) (Levy modulus scale)
n = 22
dB = rng.standard_normal(2**n) * np.sqrt(2.0**-n)
ratio = np.abs(dB).max() / np.sqrt(n * 2.0**-n)
assert 0.85 * cstar < ratio < 1.15 * cstar
show("Q8 c*", cstar, "ratio n=22", ratio, ratio / cstar)

# ---------------------------------------------------------------- Q9  discrete monitoring (original), a = 1, T = 1
beta = -zeta(0.5) / np.sqrt(2 * np.pi)
assert abs(beta - 0.5826) < 5e-5
pcont = 2 * norm.sf(1.0)
res = {}
for m in (16, 64):
    P = 200_000; dtm = 1.0 / m
    Xm = np.zeros(P); hit = np.zeros(P, bool); surv = np.ones(P)
    for k in range(m):
        Yn = Xm + np.sqrt(dtm) * rng.standard_normal(P)
        hit |= Yn >= 1
        surv *= np.where(Yn >= 1, 0.0, 1 - np.where(Xm < 1, np.exp(-2 * (1 - Xm) * (1 - Yn) / dtm), 1.0))
        Xm = Yn
    pd, pbr = hit.mean(), (1 - surv).mean()
    bgk = 2 * norm.sf(1 + beta * np.sqrt(dtm))
    within(pbr, pcont, np.sqrt(pcont * (1 - pcont) / P))
    assert abs(pd - bgk) < 0.004 and pd < pcont - 0.02
    res[m] = (pd, bgk, pbr)
assert abs(res[16][1] - 0.2519) < 5e-5 and abs(res[64][1] - 0.2833) < 5e-5
show("Q9 beta", beta, res)
# bridge crossing formula: phi_dt(2a-x-y)/phi_dt(y-x) = exp(-2(a-x)(a-y)/dt)
xx, yy, dd = 0.2, 0.5, 0.3
assert abs(norm.pdf(2 - xx - yy, scale=np.sqrt(dd)) / norm.pdf(yy - xx, scale=np.sqrt(dd)) - np.exp(-2 * 0.8 * 0.5 / dd)) < 1e-12

# ---------------------------------------------------------------- Q10  arcsine laws (LG 2.32), t = 1/4
F = lambda s: 2 / np.pi * np.arcsin(np.sqrt(s))
assert abs(F(0.25) - 1 / 3) < 1e-12
assert abs(quad(lambda s: 1 / (np.pi * np.sqrt(s * (1 - s))), 0, 0.25)[0] - 1 / 3) < 1e-9
assert abs(2 / np.pi * np.arctan(np.sqrt(0.25 / 0.75)) - 1 / 3) < 1e-12
# exact simulation on the grid {0, t, 1}: bridge maxima on [0,t] and [t,1]; bridge zero-avoidance on [t,1]
P, t = 1_000_000, 0.25
Bt = np.sqrt(t) * rng.standard_normal(P); B1 = Bt + np.sqrt(1 - t) * rng.standard_normal(P)
bmax = lambda x, y, d: (x + y + np.sqrt((y - x) ** 2 - 2 * d * np.log(rng.random(P)))) / 2
pT = (bmax(0.0, Bt, t) >= bmax(Bt, B1, 1 - t)).mean()               # {T <= t} = {max[0,t] >= max[t,1]}
pL = np.where(Bt * B1 > 0, 1 - np.exp(-2 * Bt * B1 / (1 - t)), 0.0).mean()   # P(L <= t) = P(no zero in (t,1])
se = np.sqrt(F(t) * (1 - F(t)) / P)
within(pT, 1 / 3, se); within(pL, 1 / 3, se)
show("Q10", pT, pL)

# ---------------------------------------------------------------- Q11  dyadic QV a.s. vs 2-variation (original)
for n in (4, 10, 20):
    assert abs(2 * 2**n * (2.0**-n) ** 2 - 2.0 ** (1 - n)) < 1e-15   # Var V_n = 2 * 2^n * 4^-n
assert abs(sum(2.0 ** (1 - n) / 0.01**2 for n in range(1, 200)) - 2 / 0.01**2) < 1e-6  # Chebyshev series = 2/eps^2
Lv = 20
Wp = np.concatenate([[0.0], np.cumsum(rng.standard_normal(2**Lv) * np.sqrt(2.0**-Lv))])
qv = {lev: float((np.diff(Wp[:: 2 ** (Lv - lev)]) ** 2).sum()) for lev in (4, 8, 12, 16, 20)}
assert abs(qv[20] - 1) < 5 * np.sqrt(2.0 ** (1 - 20)) and abs(qv[16] - 1) < 5 * np.sqrt(2.0 ** (1 - 16))
# sup over all partitions with points on the level-k grid of the same path (dynamic programming)


def sup2var(w):
    best = np.zeros(len(w))
    for j in range(1, len(w)):
        best[j] = np.max(best[:j] + (w[j] - w[:j]) ** 2)
    return best[-1]


sv2 = {k: sup2var(Wp[:: 2 ** (Lv - k)]) for k in (6, 8, 10, 12)}
assert all(sv2[k] >= qv_k for k, qv_k in ((k, float((np.diff(Wp[:: 2 ** (Lv - k)]) ** 2).sum())) for k in sv2))
assert sv2[6] < sv2[8] < sv2[10] < sv2[12] and sv2[12] > 1.5 * qv[12]
show("Q11 qv", qv, "sup2var", sv2)

print("L05 checks passed")
