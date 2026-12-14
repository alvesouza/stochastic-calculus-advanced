"""L09 (martingale representation, Girsanov) -- reproduces every number in the answer key.

Run: python Listas/check/L09-check.py   (deterministic: fixed seeds; prints "all checks passed").
"""
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq

# ---------------------------------------------------------------- Q1 (Oksendal 4.14)
# M_t = u(t, B_t) with u(t,x) = E g(x + B_{T-t}); integrand f(t) = u_x(t, B_t).
t, x, T = sp.symbols("t x T", real=True)
cases = {
    "a": (x, 1),
    "c": (x**2, 2 * x),
    "d": (x**3, 3 * x**2 + 3 * (T - t)),
    "e": (sp.exp(x), sp.exp(x + (T - t) / 2)),
    "f": (sp.sin(x), sp.exp((t - T) / 2) * sp.cos(x)),
}
u_of = {
    "a": x,
    "c": x**2 + (T - t),
    "d": x**3 + 3 * x * (T - t),
    "e": sp.exp(x + (T - t) / 2),
    "f": sp.exp(-(T - t) / 2) * sp.sin(x),
}
for k, (g, f) in cases.items():
    u = u_of[k]
    assert sp.simplify(sp.diff(u, t) + sp.diff(u, x, 2) / 2) == 0, k        # backward heat equation
    assert sp.simplify(u.subs(t, T) - g) == 0, k                              # terminal value
    assert sp.simplify(sp.diff(u, x) - f) == 0, k                             # integrand = u_x
# E[F]: u(0, 0)
assert u_of["c"].subs({t: 0, x: 0}) == T and u_of["d"].subs({t: 0, x: 0}) == 0
assert sp.simplify(u_of["e"].subs({t: 0, x: 0}) - sp.exp(T / 2)) == 0
# (b): int_0^T B dt = int_0^T (T-t) dB  -- check by simulation on a common path
rng = np.random.default_rng(9)
n, TT = 200_000, 1.0
dB = rng.standard_normal(n) * np.sqrt(TT / n)
B = np.concatenate([[0.0], np.cumsum(dB)])
tg = np.linspace(0, TT, n + 1)
lhs = np.sum(B[:-1]) * TT / n
rhs = np.sum((TT - tg[:-1]) * dB)
assert abs(lhs - rhs) < 5e-3, (lhs, rhs)

# ---------------------------------------------------------------- Q7 (original: moment trap)
def mgf_quad(alpha, beta, TT):
    """E exp(alpha W_T^2 - beta^2/2 int_0^T W^2) = (cosh bT - 2a/b sinh bT)^(-1/2) (inf if <= 0)."""
    d = np.cosh(beta * TT) - 2 * alpha / beta * np.sinh(beta * TT)
    return d ** -0.5 if d > 0 else np.inf

# alpha = 1/2, beta = 1 gives e^{T/2}  <=>  E[E_T] = 1
for TT in (0.1, 0.5, 1.0, 3.0):
    assert abs(mgf_quad(0.5, 1.0, TT) - np.exp(TT / 2)) < 1e-12
# second moment E[E_T^2] = e^{-T} (cosh(sqrt2 T) - sqrt2 sinh(sqrt2 T))^{-1/2}
Tstar = np.arctanh(1 / np.sqrt(2)) / np.sqrt(2)
assert abs(Tstar - 0.6232252401402305) < 1e-12
assert abs(brentq(lambda s: np.cosh(np.sqrt(2) * s) - np.sqrt(2) * np.sinh(np.sqrt(2) * s), 0.1, 1.0) - Tstar) < 1e-10
m2 = lambda TT: np.exp(-TT) * mgf_quad(1.0, np.sqrt(2), TT)
assert abs(m2(0.3) - 1.07694) < 1e-5, m2(0.3)
assert np.isinf(m2(0.7))
# variance of the plain MC estimator of E E_T at T = 0.3: m2 - 1
assert abs((m2(0.3) - 1) - 0.07694) < 1e-5
# Monte Carlo of E E_T and E E_T^2 at T = 0.3 (exact W on a grid, trapezoid for int W^2)
rng = np.random.default_rng(91)
P, nst, TT = 200_000, 400, 0.3
h = TT / nst
W = np.zeros(P); IW2 = np.zeros(P)
for _ in range(nst):
    Wn = W + rng.standard_normal(P) * np.sqrt(h)
    IW2 += 0.5 * (W**2 + Wn**2) * h
    W = Wn
ET = np.exp(0.5 * (W**2 - TT) - 0.5 * IW2)
se1 = ET.std() / np.sqrt(P)
assert abs(ET.mean() - 1.0) < 4 * se1 + 1e-3, (ET.mean(), se1)
se2 = (ET**2).std() / np.sqrt(P)
assert abs((ET**2).mean() - m2(0.3)) < 4 * se2 + 2e-3, ((ET**2).mean(), m2(0.3), se2)
# general (alpha, beta): Girsanov/OU derivation vs MC at alpha = 0.2, beta = 1.5
a_, b_ = 0.2, 1.5
est = np.exp(a_ * W**2 - 0.5 * b_**2 * IW2)
assert abs(est.mean() - mgf_quad(a_, b_, TT)) < 4 * est.std() / np.sqrt(P) + 1e-3

# ---------------------------------------------------------------- Q6 (KS 5.18) pathwise identity
rng = np.random.default_rng(518)
N = 2**20
dt = 1.0 / N
for rep in range(5):
    dW = rng.standard_normal(N) * np.sqrt(dt)
    W = np.concatenate([[0.0], np.cumsum(dW)])
    tg = np.arange(N + 1) * dt
    g = tg + W**2
    k = int(np.argmax(g >= 1.0))                 # first grid index with t + W^2 >= 1
    assert 0 < k < N                              # T < 1 on this path
    X = -2.0 * W[:k] / (1 - tg[:k]) ** 2           # X on [0, T) (left points)
    lhs = np.sum(X * dW[:k]) - 0.5 * np.sum(X**2) * dt
    wts = (1 - tg[:k]) ** -4 - (1 - tg[:k]) ** -3
    rhs = -1.0 - 2.0 * np.sum(wts * W[:k] ** 2) * dt
    assert rhs <= -1.0
    assert abs(lhs - rhs) < 0.05 * max(1.0, abs(rhs)), (rep, lhs, rhs, tg[k])

# ---------------------------------------------------------------- BM with drift: densities (5.12)
def h(s, b, mu):
    return abs(b) / np.sqrt(2 * np.pi * s**3) * np.exp(-(b - mu * s) ** 2 / (2 * s))

def integ(f):
    return quad(f, 0, 1, limit=400)[0] + quad(f, 1, np.inf, limit=400)[0]

# Q8 (KS 5.10): E^(mu) e^{-alpha T_b} = exp(mu b - |b| sqrt(mu^2 + 2 alpha))
for mu, b, al in [(0.7, 1.3, 0.5), (-0.4, 2.0, 1.1), (1.5, -0.8, 0.2), (-1.0, -1.0, 3.0)]:
    num = integ(lambda s: np.exp(-al * s) * h(s, b, mu))
    assert abs(num - np.exp(mu * b - abs(b) * np.sqrt(mu**2 + 2 * al))) < 1e-8, (mu, b, al)
    # total mass (5.13)
    assert abs(integ(lambda s: h(s, b, mu)) - np.exp(mu * b - abs(mu * b))) < 1e-8

# Q9 (KS 5.7): S_b under P is the passage time of BM with drift -mu to b;
# Wald identity  <=>  E exp(mu^2 S_b / 2) = e^{-mu b}  (for mu b < 0)
for mu, b in [(1.0, -1.0), (0.5, -2.0), (-0.8, 1.5)]:
    num = integ(lambda s: abs(b) / np.sqrt(2 * np.pi * s**3) * np.exp(0.5 * mu**2 * s - (b + mu * s) ** 2 / (2 * s)))
    assert abs(num - np.exp(-mu * b)) < 1e-8, (mu, b, num)
    assert abs(integ(lambda s: h(s, b, -mu)) - 1.0) < 1e-8          # P[S_b < inf] = 1

# Q10 (KS 5.11): v = 1, c = 3
v, c = 1.0, 3.0
a = np.log(c) / v
assert abs(integ(lambda s: h(s, a, -v / 2)) - 1 / c) < 1e-8                   # P[R_c < inf] = 1/c
ER = integ(lambda s: s * h(s, a, v / 2))
assert abs(ER - 2 * np.log(c) / v**2) < 1e-7 and abs(ER - 2.1972245773) < 1e-7  # E^(v) R_c
for v, c in [(0.5, 1.5), (2.0, 10.0)]:
    a = np.log(c) / v
    assert abs(integ(lambda s: h(s, a, -v / 2)) - 1 / c) < 1e-8
    assert abs(integ(lambda s: s * h(s, a, v / 2)) - 2 * np.log(c) / v**2) < 1e-6

# ---------------------------------------------------------------- Q11 (LG 5.34) small-ball ratio
# h(t) = c t on [0, K = 1]: limit of P(X*_1 <= eps)/P(B*_1 <= eps) is exp(-c^2/2).
def killed_density(y, eps, tt=1.0, kmax=60):
    k = np.arange(kmax)
    lam = (2 * k + 1) ** 2 * np.pi**2 / (8 * eps**2)
    return np.sum(np.exp(-lam * tt) * np.cos((2 * k + 1) * np.pi * y / (2 * eps))) / eps

cc = 1.0
prev = None
for eps in (0.4, 0.2, 0.1, 0.05):
    pB = quad(lambda y: killed_density(y, eps), -eps, eps, limit=200)[0]
    series = 4 / np.pi * sum((-1) ** k / (2 * k + 1) * np.exp(-(2 * k + 1) ** 2 * np.pi**2 / (8 * eps**2))
                             for k in range(60))
    assert abs(pB - series) < 1e-6 * max(series, 1e-300) + 1e-300
    pX = np.exp(-cc**2 / 2) * quad(lambda y: np.exp(-cc * y) * killed_density(y, eps), -eps, eps, limit=200)[0]
    r = pX / pB
    assert np.exp(-cc * eps) * np.exp(-cc**2 / 2) <= r <= np.exp(cc * eps) * np.exp(-cc**2 / 2)
    prev = r
assert abs(prev - np.exp(-0.5)) < 2e-3
# Q11 part 1: P(B*_{V_1} < 2) = 1/2 -- BM from 1 exits (0, 2) at 0 with probability (2-1)/2
assert (2 - 1) / 2 == 0.5

print("all checks passed")
