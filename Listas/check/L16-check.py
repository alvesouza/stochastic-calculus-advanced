"""L16 (arbitrage and the fundamental theorems of asset pricing) -- reproduces every number in the answer key.

Run: python Listas/check/L16-check.py   (deterministic: fixed seeds; prints "all checks passed").
"""
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import linprog
from scipy.stats import norm

# ---------------------------------------------------------------- Q1 (Klebaner 11.3, Example 11.7)
u, d, r = 1.2, 0.9, 1.05
lo, hi = max(0.0, (1 - r) / (1 - d)), (u - r) / (u - d)
assert abs(lo - 0.0) < 1e-12 and abs(hi - 0.5) < 1e-12           # EMMs: p_d in (0, 1/2)
for pd in np.linspace(1e-6, 0.5 - 1e-6, 7):
    pu = (r - 1) / (u - 1) + (1 - d) / (u - 1) * pd
    pn = (u - r) / (u - 1) - (u - d) / (u - 1) * pd
    assert min(pu, pn, pd) > 0 and abs(pu + pn + pd - 1) < 1e-12
    assert abs((pu * u + pn + pd * d) / r - 1) < 1e-12              # E_Q Z(1) = Z(0) = 1
    a, b = 2.0, 0.7                                                  # attainable X = a S_1 + b r (b bonds)
    X = np.array([a * u + b * r, a * 1 + b * r, a * d + b * r])
    assert abs((pu * X[0] + pn * X[1] + pd * X[2]) / r - (a + b)) < 1e-12
assert abs(0.25 / r - 0.238095) < 1e-6 and abs(0.5 / r - 0.476190) < 1e-6   # price of 1{up}: (0.2381, 0.4762)

# ---------------------------------------------------------------- Q2 (original, finite Omega, LP certificates)
dSA = np.array([[2, 3], [1, -1], [-1, 1], [-2, -2]]) / 10.0        # market A: rows = states, cols = assets
dSB = np.array([[2, 3], [1, 1], [-1, -1], [-2, -1]]) / 10.0         # market B

def strict_emm(dS):
    """maximise eps s.t. q >= eps, sum q = 1, dS^T q = 0 (rules/16 code pattern)."""
    n, k = dS.shape
    c = np.r_[np.zeros(n), -1.0]
    A_eq = np.r_[np.c_[dS.T, np.zeros(k)], [np.r_[np.ones(n), 0.0]]]
    b_eq = np.r_[np.zeros(k), 1.0]
    A_ub = np.c_[-np.eye(n), np.ones(n)]
    res = linprog(c, A_ub=A_ub, b_ub=np.zeros(n), A_eq=A_eq, b_eq=b_eq,
                  bounds=[(0, None)] * n + [(0, 1)], method="highs")
    return res.x[:n], -res.fun

qA, epsA = strict_emm(dSA)
assert abs(epsA - 4 / 19) < 1e-8 and np.all(qA > 0) and np.abs(qA @ dSA).max() < 1e-10
s = sp.symbols("s")
qfam = [s, sp.Rational(1, 2) - sp.Rational(7, 8) * s, sp.Rational(1, 2) - sp.Rational(11, 8) * s, sp.Rational(5, 4) * s]
assert sp.simplify(sum(qfam) - 1) == 0
for j in range(2):
    assert sp.simplify(sum(qf * sp.Rational(int(round(dSA[i, j] * 10)), 10) for i, qf in enumerate(qfam))) == 0
assert sp.solve(qfam[2], s) == [sp.Rational(4, 11)]
assert abs(4 / 11 - 0.363636) < 1e-6
# superhedging / subhedging price of X = 1_{omega_1}: LP over (x, theta)
X = np.array([1.0, 0, 0, 0])
sup = linprog(np.r_[1.0, 0, 0], A_ub=-np.c_[np.ones(4), dSA], b_ub=-X, bounds=[(None, None)] * 3, method="highs")
sub = linprog(np.r_[-1.0, 0, 0], A_ub=np.c_[np.ones(4), dSA], b_ub=X, bounds=[(None, None)] * 3, method="highs")
assert abs(sup.fun - 4 / 11) < 1e-9 and abs(-sub.fun - 0.0) < 1e-9
xs, th = sup.x[0], sup.x[1:]
assert abs(th[0] + 10 / 11) < 1e-8 and abs(th[1] - 30 / 11) < 1e-8   # superhedge theta = (-10/11, 30/11)
assert np.allclose(xs + dSA @ th, [1, 0, 8 / 11, 0])
assert np.all(xs + dSA @ th >= X - 1e-12)
# market B: no strictly positive EMM; arbitrage theta = (-1, 1)
qB, epsB = strict_emm(dSB)
assert epsB < 1e-10
th_arb = np.array([-1.0, 1.0])
pay = dSB @ th_arb
assert np.all(pay >= -1e-12) and pay.max() > 0 and np.allclose(pay, [0.1, 0, 0, 0.1])
assert np.abs(np.array([0, 0.5, 0.5, 0]) @ dSB).max() < 1e-12          # a non-equivalent martingale measure
# two-period pasting
q0, qu, qd = (1 - 0.9) / (1.2 - 0.9), (1.2 - 1.1) / (1.5 - 1.1), (0.9 - 0.8) / (1.0 - 0.8)
assert np.allclose([q0, qu, qd], [1 / 3, 1 / 4, 1 / 2])
Q = np.array([q0 * qu, q0 * (1 - qu), (1 - q0) * qd, (1 - q0) * (1 - qd)])
assert np.allclose(Q, [1 / 12, 1 / 4, 1 / 3, 1 / 3])
S2 = np.array([1.5, 1.1, 1.0, 0.8])
assert abs(Q @ S2 - 1.0) < 1e-12
assert abs((Q[0] * 1.5 + Q[1] * 1.1) / (Q[0] + Q[1]) - 1.2) < 1e-12 and abs((Q[2] * 1.0 + Q[3] * 0.8) / (Q[2] + Q[3]) - 0.9) < 1e-12

# ---------------------------------------------------------------- Q5 (original, doubling with (T - t)^(-1/2))
T = 1.0
clock = lambda t: np.log(T / (T - t))
Ptau = lambda t: 2 * norm.sf(1 / np.sqrt(clock(t)))                  # P(tau <= t) = P(sup_{u <= clock} beta >= 1)
assert abs(clock(0.5) - 0.693147) < 1e-6
assert abs(Ptau(0.5) - 0.229704) < 1e-6
assert abs(Ptau(0.9) - 0.509889) < 1e-6
assert abs(Ptau(0.99) - 0.641222) < 1e-6
assert abs(1 / (1 + 4) - 0.2) < 1e-15                                 # P(min V < -4) = 1/5
# Monte Carlo: exact Gaussian increments of M on a t-grid + Brownian-bridge crossing correction
rng = np.random.default_rng(16)
npaths, tgrid = 20000, np.linspace(0, 0.5, 501)
var = np.diff(clock(tgrid))
M = np.zeros(npaths)
hit = np.zeros(npaths, bool)
for v in var:
    Mn = M + rng.standard_normal(npaths) * np.sqrt(v)
    pcross = np.exp(-2 * np.clip(1 - M, 0, None) * np.clip(1 - Mn, 0, None) / v)
    hit |= (Mn >= 1) | (rng.random(npaths) < pcross)
    M = Mn
p_mc, se = hit.mean(), hit.std() / np.sqrt(npaths)
assert abs(p_mc - Ptau(0.5)) < 3 * se, (p_mc, se)
print(f"Q5 MC: P(tau<=1/2) = {p_mc:.4f} (s.e. {se:.4f}) vs {Ptau(0.5):.6f}")

# ---------------------------------------------------------------- Q8 (Klebaner 11.6 / 10.13)
T = 1.0
for a in (1.0, 2.0, 0.5):
    # E_P[exp(-a B_T - a^2 T/2)] * E_P[a^N_T e^{(1-a)T}] = 1 (closed forms)
    EB = np.exp(a * a * T / 2) * np.exp(-a * a * T / 2)
    EN = np.exp(T * (a - 1)) * np.exp((1 - a) * T)
    assert abs(EB * EN - 1) < 1e-12
# the printed answer to 10.13.2: Lambda = e^{-2T-2B(T)+N(T) ln 2} has mean e^{T}, not 1
E_printed = np.exp(-2 * T) * np.exp(2 * T) * np.exp(T * (2 - 1))
assert abs(E_printed - np.e) < 1e-12
# Monte Carlo under Q_2: E_P[Lambda_T X_T] = X_0 = 0 and E_P[Lambda_T] = 1
rng = np.random.default_rng(1611)
n = 400000
B, N = rng.standard_normal(n) * np.sqrt(T), rng.poisson(T, n)
a = 2.0
Lam = np.exp((1 - a - a * a / 2) * T - a * B + N * np.log(a))
assert abs(Lam.mean() - 1) < 4 * Lam.std() / np.sqrt(n)
Y = Lam * (B + N)
assert abs(Y.mean()) < 4 * Y.std() / np.sqrt(n)
print(f"Q8 MC: E[Lambda]={Lam.mean():.4f}, E[Lambda X_T]={Y.mean():.4f}")
# price of the claim N_T under Q_a is a T (depends on a): incompleteness
assert abs(np.mean(Lam * N) - 2 * T) < 4 * np.std(Lam * N) / np.sqrt(n)

# ---------------------------------------------------------------- Q10 (original, inverse Bessel(3) bubble)
def ES(S0, T):
    return S0 * (2 * norm.cdf(1 / (S0 * np.sqrt(T))) - 1)

def gap(S0, T):
    return 2 * S0 * norm.sf(1 / (S0 * np.sqrt(T)))

assert abs(ES(1, 1) - 0.682689) < 1e-6 and abs(gap(1, 1) - 0.317311) < 1e-6
assert abs(ES(0.5, 1) - 0.477250) < 1e-6 and abs(gap(0.5, 1) - 0.022750) < 1e-6
assert abs(ES(2, 1) - 0.765850) < 1e-6 and abs(gap(2, 1) - 1.234150) < 1e-6
assert gap(1, 1e-4) < 1e-20 and abs(ES(1, 1e8) - np.sqrt(2 / (np.pi * 1e8))) < 1e-10
# E_x[1/|B_T|] by quadrature on the law of R = |B_T| (rho = |x| = 1/S0)
def dens(rr, rho, T):
    return rr / rho / np.sqrt(2 * np.pi * T) * (np.exp(-(rr - rho) ** 2 / (2 * T)) - np.exp(-(rr + rho) ** 2 / (2 * T)))

for S0, TT in ((1, 1), (0.5, 1), (2, 1)):
    rho = 1 / S0
    assert abs(quad(lambda x: dens(x, rho, TT), 0, np.inf)[0] - 1) < 1e-9
    assert abs(quad(lambda x: dens(x, rho, TT) / x, 0, np.inf)[0] - ES(S0, TT)) < 1e-9
# call and put with K = 1, S0 = 1, T = 1
rho, TT, K = 1.0, 1.0, 1.0
C = quad(lambda x: (1 / x - K) * dens(x, rho, TT), 0, 1 / K)[0]
P = quad(lambda x: (K - 1 / x) * dens(x, rho, TT), 1 / K, np.inf)[0]
assert abs(C - P - (ES(1, 1) - K)) < 1e-9
assert abs(C - 0.073141) < 1e-6 and abs(P - 0.390452) < 1e-6, (C, P)
# Monte Carlo of E[1/|B_1|], B_0 = (1, 0, 0)
rng = np.random.default_rng(1616)
Bm = rng.standard_normal((400000, 3)); Bm[:, 0] += 1.0
Z = 1 / np.linalg.norm(Bm, axis=1)
assert abs(Z.mean() - ES(1, 1)) < 4 * Z.std() / np.sqrt(len(Z))
print(f"Q10 MC: E[S_1] = {Z.mean():.4f} vs {ES(1, 1):.6f}")
# PDE for the fundamental value u(t, s) = s (2 Phi(1/(s sqrt(T - t))) - 1): u_t + (1/2) s^4 u_ss = 0
t_, s_, T_ = sp.symbols("t s T", positive=True)
Phi = lambda z: (1 + sp.erf(z / sp.sqrt(2))) / 2
uu = s_ * (2 * Phi(1 / (s_ * sp.sqrt(T_ - t_))) - 1)
assert sp.simplify(sp.diff(uu, t_) + s_**4 / 2 * sp.diff(uu, s_, 2)) == 0
delta = sp.diff(uu, s_)
c_ = 1 / (s_ * sp.sqrt(T_ - t_))
assert sp.simplify(delta - (2 * Phi(c_) - 1 - 2 * c_ * sp.exp(-c_**2 / 2) / sp.sqrt(2 * sp.pi))) == 0
# short-the-bubble value -S + u(t, S) -> -infinity as S -> infinity (not admissible)
f = lambda S, tau: -S + S * (2 * norm.cdf(1 / (S * np.sqrt(tau))) - 1)
assert f(1e3, 0.5) < -990 and f(1e6, 0.5) < -0.99e6

print("all checks passed")
