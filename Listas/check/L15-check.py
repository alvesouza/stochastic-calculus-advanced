"""L15 (frontiers: Malliavin, rough paths, fBm, G-expectation) -- reproduces every number in the answer key.

Run: python Listas/check/L15-check.py   (deterministic: fixed seeds; prints "all checks passed").
"""
import numpy as np
from math import gamma, pi, sqrt
from scipy.integrate import quad
from scipy.stats import norm

# ---------------------------------------------------------------- Q1 (original): chaos, D, delta for W_T^4, W_T^2
T = 1.0
m = lambda k: quad(lambda z: z**k * norm.pdf(z), -np.inf, np.inf)[0]            # E N^k
assert abs(m(8) - 105) < 1e-8                                                     # E W_T^8 = 105 T^4
assert abs(24 * T**4 + 2 * 36 * T**4 + 9 * T**4 - 105 * T**4) < 1e-12             # sum n! ||f_n||^2
assert abs(16 * m(6) * T**4 - 240) < 1e-8                                         # E int (D_t F)^2 = 16*15 T^4
assert abs(4 * 24 * T**4 + 2 * 2 * 36 * T**4 - 240) < 1e-12                       # sum n n! ||f_n||^2
assert abs((m(6) - 4 * m(4) + 4 * m(2)) - 7) < 1e-8                               # E (W^3 - 2TW)^2 = 7 T^3
assert abs(3 * T**3 + 4 * T**3 - 7) < 1e-12                                       # Ito-Skorohod isometry
# Clark-Ocone for W_T^4 on one simulated path: W_T^4 - 3T^2 = int 4(W^3 + 3(T-t)W) dW (Ito sums)
rng = np.random.default_rng(1)
n = 2**16; dt = T / n; tt = np.arange(n) * dt
W = np.concatenate([[0.0], np.cumsum(rng.standard_normal(n) * sqrt(dt))])
ito = np.sum(4 * (W[:-1]**3 + 3 * (T - tt) * W[:-1]) * np.diff(W))
assert abs(W[-1]**4 - 3 * T**2 - ito) < 0.01 * (1 + abs(ito)), (W[-1]**4 - 3, ito)

# ---------------------------------------------------------------- Q3 (original): digital delta and vega weights
x, K, s, T = 100.0, 100.0, 0.2, 1.0
d2 = (np.log(x / K) - 0.5 * s * s * T) / (s * sqrt(T))
delta = norm.pdf(d2) / (x * s * sqrt(T))
vega = norm.pdf(d2) * (-np.log(x / K) / (s * s * sqrt(T)) - sqrt(T) / 2)
assert abs(delta - 0.0198476) < 1e-7 and abs(vega + 0.198476) < 1e-6
h = 1e-5                                                                          # exact Greeks by differencing Phi(d2)
P = lambda x_, s_: norm.cdf((np.log(x_ / K) - 0.5 * s_ * s_ * T) / (s_ * sqrt(T)))
assert abs((P(x + h, s) - P(x - h, s)) / (2 * h) - delta) < 1e-8
assert abs((P(x, s + h) - P(x, s - h)) / (2 * h) - vega) < 1e-7
rng = np.random.default_rng(15)
N = 10**6
WT = rng.standard_normal(N) * sqrt(T)
XT = x * np.exp(-0.5 * s * s * T + s * WT)
dig = (XT > K).astype(float)
wd = dig * WT / (x * s * T)
wv = dig * (WT**2 / (s * T) - WT - 1 / s)
for est, ex, name in ((wd, delta, "delta"), (wv, vega, "vega")):
    mu, se = est.mean(), est.std() / sqrt(N)
    print("Q3 %s weight: %.6f (se %.6f), exact %.6f, z = %.2f" % (name, mu, se, ex, (mu - ex) / se))
    assert abs(mu - ex) < 3 * se
# finite difference with common random numbers, bump 1 (delta) and 0.01 (vega)
fd = ((x + 1) * np.exp(-0.5 * s * s * T + s * WT) > K).astype(float) - ((x - 1) * np.exp(-0.5 * s * s * T + s * WT) > K)
fd = fd / 2.0
print("Q3 FD delta: %.6f (se %.6f)" % (fd.mean(), fd.std() / sqrt(N)))
assert wd.std() < fd.std() / 2                                                   # weight has smaller variance than FD(h=1)
# the weights have mean zero (f = 1): E W_T = 0, E[W_T^2/(sT) - W_T - 1/s] = 0
assert abs(T / (s * T) - 1 / s) < 1e-12

# ---------------------------------------------------------------- Q4 (FV 13.10): Ito lift not geometric
rng = np.random.default_rng(4)
n, M = 2**10, 4000
dW = rng.standard_normal((M, n)) * sqrt(1.0 / n)
Wp = np.concatenate([np.zeros((M, 1)), np.cumsum(dW, 1)], 1)
ito_ii = np.sum(Wp[:, :-1] * dW, 1)                                               # int_0^1 W dW (Ito)
assert abs(ito_ii.mean()) < 4 * ito_ii.std() / sqrt(M)                            # mean 0
assert abs((0.5 * Wp[:, -1]**2).mean() - 0.5) < 0.03                              # E (1/2) W_1^2 = 1/2
assert np.allclose(ito_ii, 0.5 * Wp[:, -1]**2 - 0.5 * np.sum(dW**2, 1))           # Ito = (1/2)W^2 - (1/2)[W]

# ---------------------------------------------------------------- Q5 (FV 13.8): characteristic function of Levy area
# density sech(pi x) has characteristic function sech(lambda/2)
for lam in (0.5, 1.0, 2.0, 4.0):
    cf = quad(lambda y: np.cos(lam * y) / np.cosh(pi * y), -40, 40, limit=400)[0]
    assert abs(cf - 1 / np.cosh(lam / 2)) < 1e-9
assert abs(quad(lambda y: 1 / np.cosh(pi * y), -40, 40)[0] - 1) < 1e-10
assert abs(quad(lambda y: y * y / np.cosh(pi * y), -40, 40)[0] - 0.25) < 1e-10   # Var A_1 = 1/4
assert abs(1 / np.cosh(0.5) - 0.886819) < 1e-6
# Monte Carlo: Levy area at t = 1 and Cameron-Martin formula
rng = np.random.default_rng(13)
n, M = 2**9, 20000
b1 = rng.standard_normal((M, n)) * sqrt(1.0 / n)
b2 = rng.standard_normal((M, n)) * sqrt(1.0 / n)
B1 = np.concatenate([np.zeros((M, 1)), np.cumsum(b1, 1)], 1)
B2 = np.concatenate([np.zeros((M, 1)), np.cumsum(b2, 1)], 1)
A = 0.5 * np.sum(B1[:, :-1] * b2 - B2[:, :-1] * b1, 1)
print("Q5 Var A_1 MC %.4f (theory 0.25)" % A.var())
assert abs(A.var() - 0.25) < 0.015
for lam in (1.0, 2.0, 4.0):
    e = np.cos(lam * A).mean()
    print("Q5 E cos(lam A_1), lam=%g: MC %.4f, sech(lam/2) %.4f" % (lam, e, 1 / np.cosh(lam / 2)))
    assert abs(e - 1 / np.cosh(lam / 2)) < 0.02
c = 1.5
I = np.sum(B1[:, :-1]**2, 1) / n
cm = np.exp(-0.5 * c * c * I).mean()
assert abs(cm - np.cosh(c)**-0.5) < 0.01, (cm, np.cosh(c)**-0.5)

# ---------------------------------------------------------------- Q6 (FH 8.11): area seen by Y^3 for the pure-area path
def Y3_closed(nn, t):
    Th = 2 * pi * nn**2 * t
    return (Th / 2 + np.sin(2 * Th) / 4 - np.sin(Th)) / nn**2
for nn in (1, 2, 5, 10):
    t = 0.37
    r = np.linspace(0, t, 400001)
    X1 = np.cos(2 * pi * nn**2 * r) / nn
    X2 = np.sin(2 * pi * nn**2 * r) / nn
    y3 = np.sum(0.5 * ((X1[:-1] - X1[0]) + (X1[1:] - X1[0])) * np.diff(X2))     # trapezoid Riemann-Stieltjes
    assert abs(y3 - Y3_closed(nn, t)) < 1e-6, (nn, y3, Y3_closed(nn, t))
    assert abs(Y3_closed(nn, t) - pi * t) <= 1.25 / nn**2 + 1e-12
    print("Q6 n=%d: Y3(0.37) = %.6f, sup|X^n| = %.3f, pi*t = %.6f" % (nn, Y3_closed(nn, t), 1 / nn, pi * t))
assert abs(pi * 0.37 - 1.162389) < 1e-6

# ---------------------------------------------------------------- Q7 (AR 3.9): increment correlations
rho1 = lambda H: 2**(2 * H - 1) - 1
assert abs(rho1(0.3) + 0.242142) < 1e-6 and abs(rho1(0.7) - 0.319508) < 1e-6 and rho1(0.5) == 0
for H in (0.3, 0.7):
    for kk in range(2, 6):
        r = 0.5 * ((kk + 1)**(2 * H) + (kk - 1)**(2 * H) - 2 * kk**(2 * H))
        assert np.sign(r) == np.sign(H - 0.5)

# ---------------------------------------------------------------- Q8 (FH 5.18) and Q9 (original): fBm variations
def fgn_cov(n, H):
    k = np.arange(n + 1)
    return 0.5 * ((k + 1.0)**(2 * H) - 2.0 * k**(2 * H) + np.abs(k - 1.0)**(2 * H))
def fbm(H, n, paths, rng):
    g = fgn_cov(n, H)
    c = np.concatenate([g, g[-2:0:-1]])
    lam = np.fft.fft(c).real
    assert lam.min() > -1e-10
    Z = rng.standard_normal((paths, 2 * n)) + 1j * rng.standard_normal((paths, 2 * n))
    inc = np.fft.fft(np.sqrt(np.maximum(lam, 0) / (2 * n)) * Z, axis=1)[:, :n].real * n**(-H)
    return inc
# Q8: Var(V_n)/E(V_n)^2 = 2 sum_{i,j} r(i-j)^2 / n^2 <= 2 sum_k r(k)^2 / n  (H = 0.3)
for H in (0.3, 0.7):
    nn = 2**10
    r = fgn_cov(nn, H)[:nn]
    S = nn * r[0]**2 + 2 * np.sum((nn - np.arange(1, nn)) * r[1:]**2)
    ratio = 2 * S / nn**2
    bound = 2 * (r[0]**2 + 2 * np.sum(r[1:]**2)) / nn
    assert ratio <= bound + 1e-15
    print("Q8 H=%.1f n=2^10: Var(V)/E(V)^2 = %.2e (bound %.2e)" % (H, ratio, bound))
sum_r2 = 1 + 2 * np.sum(fgn_cov(10**6, 0.3)[1:10**6]**2)
assert abs(sum_r2 - 1.12520) < 1e-4, sum_r2
# Q9 (a): Davies-Harte covariance is exact: C = F Lambda F^*/M reproduces the Toeplitz block
for H in (0.3, 0.7):
    nn = 16
    g = fgn_cov(nn, H)
    c = np.concatenate([g, g[-2:0:-1]]); Mm = 2 * nn
    lam = np.fft.fft(c).real
    assert lam.min() >= -1e-12
    Fm = np.exp(-2j * pi * np.outer(np.arange(Mm), np.arange(Mm)) / Mm)
    Cc = (Fm @ np.diag(lam) @ Fm.conj().T / Mm).real
    Toe = np.array([[g[abs(i - j)] for j in range(nn)] for i in range(nn)])
    assert np.allclose(Cc[:nn, :nn], Toe, atol=1e-12)
    assert np.allclose(lam, lam[(-np.arange(Mm)) % Mm])                          # lambda_k = lambda_{M-k}
for H in (0.1, 0.3, 0.5, 0.7, 0.9):
    g = fgn_cov(2**14, H); lam = np.fft.fft(np.concatenate([g, g[-2:0:-1]])).real
    assert lam.min() > -1e-9, (H, lam.min())
# Q9 (c): quadratic variation and 1/H-variation along n = 2^8 .. 2^14
rng = np.random.default_rng(9)
EabsN = lambda p: 2**(p / 2) * gamma((p + 1) / 2) / sqrt(pi)
qv = {}
for H in (0.3, 0.7):
    for k in (8, 10, 12, 14):
        nn = 2**k
        inc = fbm(H, nn, 100, rng)
        V2 = np.sum(inc**2, 1).mean()
        Vp = np.sum(np.abs(inc)**(1 / H), 1).mean()
        qv[(H, k)] = (V2, Vp)
        assert abs(V2 / nn**(1 - 2 * H) - 1) < 0.04, (H, k, V2, nn**(1 - 2 * H))
        assert abs(Vp - EabsN(1 / H)) < 0.05 * EabsN(1 / H), (H, k, Vp, EabsN(1 / H))
    print("Q9 H=%.1f  V2:" % H, " ".join("%.4g(%.4g)" % (qv[(H, k)][0], (2.0**k)**(1 - 2 * H)) for k in (8, 10, 12, 14)),
          " V_{1/H}:", " ".join("%.4f" % qv[(H, k)][1] for k in (8, 10, 12, 14)), " E|N|^{1/H} = %.4f" % EabsN(1 / H))
assert abs(EabsN(1 / 0.3) - 1.9387) < 1e-4 and abs(EabsN(1 / 0.7) - 0.8465) < 1e-4
# Q9 (d): Hurst estimator from V2/V1, 200 paths, n = 2^12
rng = np.random.default_rng(12)
for H in (0.3, 0.5, 0.7):
    nn = 2**12
    inc = fbm(H, nn, 200, rng)
    B = np.concatenate([np.zeros((200, 1)), np.cumsum(inc, 1)], 1)
    V1 = np.sum(np.diff(B, axis=1)**2, 1)
    V2 = np.sum((B[:, 2:] - B[:, :-2])**2, 1)
    Hh = 0.5 * np.log2(V2 / V1 * nn / (nn - 1))
    print("Q9 H=%.1f: H_hat mean %.4f sd %.4f" % (H, Hh.mean(), Hh.std()))
    assert abs(Hh.mean() - H) < 0.005 and Hh.std() < 0.02

# ---------------------------------------------------------------- Q11 (PE 2.5.5): G-normal x^3, x^4 - 3x^2
def g_heat(phi, lo2, hi2, L=8.0, dx=0.02, T=1.0):
    xg = np.arange(-L, L + dx / 2, dx); u = phi(xg)
    dt = 0.4 * dx * dx / hi2; steps = int(np.ceil(T / dt)); dt = T / steps
    for _ in range(steps):
        uxx = np.zeros_like(u); uxx[1:-1] = (u[2:] - 2 * u[1:-1] + u[:-2]) / dx**2
        uxx[0], uxx[-1] = uxx[1], uxx[-2]
        u = u + dt * 0.5 * (hi2 * np.maximum(uxx, 0) - lo2 * np.maximum(-uxx, 0))
    return np.interp(0.0, xg, u)
lo2, hi2 = 0.25, 1.0
sc3 = 3 * sqrt(hi2) * (hi2 - lo2) / (4 * sqrt(pi))                              # scenario lower bound for E[X^3]
assert abs(sc3 - 0.317357) < 1e-6
# scenario value checked by Monte Carlo
rng = np.random.default_rng(11)
Y = sqrt(hi2) * rng.standard_normal(10**6) * sqrt(0.5)
Xs = Y + np.where(Y > 0, sqrt(hi2), sqrt(lo2)) * rng.standard_normal(10**6) * sqrt(0.5)
assert abs((Xs**3).mean() - sc3) < 0.02
g3 = {dx: g_heat(lambda y: y**3, lo2, hi2, dx=dx) for dx in (0.04, 0.02)}
print("Q11 G-heat E[X^3]: dx=0.04 %.5f, dx=0.02 %.5f; scenario bound %.5f" % (g3[0.04], g3[0.02], sc3))
assert abs(g3[0.02] - 0.4993) < 2e-3 and g3[0.02] > sc3
assert abs(g_heat(lambda y: y**2, lo2, hi2) - hi2) < 1e-8                         # convex: sigma-bar value
# (ii) counterexample (0.4, 0.5): upper bound 3*hi^4 - 3*lo^2 < 0
lo2b, hi2b = 0.4, 0.5
assert abs(3 * hi2b**2 - 3 * lo2b + 0.45) < 1e-12
g4b = g_heat(lambda y: y**4 - 3 * y**2, lo2b, hi2b)
print("Q11 G-heat E[X^4-3X^2] for (0.4,0.5): %.4f (upper bound -0.45)" % g4b)
assert g4b < -0.45 + 1e-3
# (ii) with hi2 = 1: scenario value b(1-lo2) E[(3 - 3b(1+lo2) - 6Y^2)^+], Y ~ N(0, a), a = b = 1/2
a = b = 0.5
cst = 3 - 3 * b * (1 + lo2)
sc4 = b * (1 - lo2) * quad(lambda y: max(cst - 6 * y * y, 0) * norm.pdf(y, scale=sqrt(a)), -3, 3, points=[-sqrt(cst / 6), sqrt(cst / 6)])[0]
print("Q11 scenario value E[X^4-3X^2] (hi2=1, lo2=0.25): %.5f" % sc4)
assert abs(sc4 - 0.132466) < 1e-6, sc4
Y = rng.standard_normal(10**6) * sqrt(a)
th = np.where(6 * Y**2 < cst, sqrt(lo2), 1.0)
Xs = Y + th * rng.standard_normal(10**6) * sqrt(b)
assert abs((Xs**4 - 3 * Xs**2).mean() - sc4) < 0.02
g4 = g_heat(lambda y: y**4 - 3 * y**2, lo2, hi2)
print("Q11 G-heat E[X^4-3X^2] (0.25,1): %.4f" % g4)
assert g4 > sc4 > 0

print("all checks passed")
