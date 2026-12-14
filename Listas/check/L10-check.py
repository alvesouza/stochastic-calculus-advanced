"""L10 (SDEs: strong and weak solutions) -- reproduces every number in the answer key.

Run: python Listas/check/L10-check.py   (deterministic: fixed seeds; prints "all checks passed").
"""
import numpy as np
import sympy as sp
from scipy import stats
from scipy.integrate import quad

# ---------------------------------------------------------------- Q1 (KS Problem 5.2.7, Gronwall)
# With equality in (2.10) the bound (2.11) is attained: g = alpha + beta*int alpha e^{beta(t-s)} solves
# g = alpha + beta int_0^t g.   Check symbolically for alpha(t) = 1 + t, beta = 2.
t, s, x, y = sp.symbols("t s x y", real=True)
beta = sp.Integer(2)
alpha = 1 + t
g = alpha + beta * sp.integrate(alpha.subs(t, s) * sp.exp(beta * (t - s)), (s, 0, t))
assert sp.simplify(g - alpha - beta * sp.integrate(g.subs(t, s), (s, 0, t))) == 0

# ---------------------------------------------------------------- Q2 (Oksendal 5.9)
xs = np.linspace(-50, 50, 200_001)
assert np.all(np.log1p(xs**2) <= np.abs(xs) + 1e-15)             # ln(1+x^2) <= |x|
bp = 2 * xs / (1 + xs**2)
assert abs(np.max(np.abs(bp)) - 1.0) < 1e-9                       # sup |b'| = 1, attained at x = +-1
# a < 0: deterministic solution of x' = ln(1+x^2) stays in (a, 0); a = -1, t in [0, 5]
from scipy.integrate import solve_ivp
sol = solve_ivp(lambda tt, z: np.log1p(z**2), (0, 5), [-1.0], rtol=1e-10, atol=1e-12)
assert np.all(sol.y[0] < 0) and np.all(np.diff(sol.y[0]) > 0)

# ---------------------------------------------------------------- Q5 (Le Gall 8.14): phi_n, F_n
n = sp.symbols("n", positive=True)
phi_pos = 2 * n * (1 - n * x)
assert sp.simplify(sp.integrate(phi_pos, (x, 0, 1 / n)) - sp.Rational(1, 2) * 2) == 0   # int_0^{1/n} phi_n = 1
assert sp.simplify(sp.integrate(phi_pos, (x, 0, 1 / n)) - 1) == 0

# ---------------------------------------------------------------- Q7 (KS Exercise 5.5.35): b = k, sigma = l sqrt(x)
k, l = sp.symbols("k ell", positive=True)
x, y = sp.symbols("x y", positive=True)
mu = 2 * k / l**2
pprime = sp.exp(-2 * sp.integrate(k / (l**2 * y), (y, 1, x)))
assert sp.simplify(pprime - x**(-mu)) == 0                        # p'(x) = x^{-mu}  (c = 1)
mdens = sp.simplify(2 / (pprime * l**2 * x))                      # m(dx)/dx = (2/l^2) x^{mu-1}
assert sp.simplify(mdens - 2 / l**2 * x**(mu - 1)) == 0
# mu < 1: v(0+) = 2 / (l^2 (1 - mu)); numerical check for k = 0.5, l = 2 (mu = 1/4)
kk, ll = 0.5, 2.0
m_ = 2 * kk / ll**2
p = lambda z: (z**(1 - m_) - 1) / (1 - m_)
v0 = quad(lambda z: (p(z) - p(0.0)) * 2 / ll**2 * z**(m_ - 1), 0, 1)[0]   # v(0+) = int_0^1 (p(y)-p(0+)) m(dy)
assert abs(v0 - 2 / (ll**2 * (1 - m_))) < 1e-8, v0
# mu > 1: v(x) = 2/(l^2(mu-1)) [x - 1 - x/mu + x^{1-mu}/mu] -> infinity; check formula at k = 3, l = 2 (mu = 1.5)
kk, ll = 3.0, 2.0
m_ = 2 * kk / ll**2
p = lambda z: (z**(1 - m_) - 1) / (1 - m_)
for X in (2.0, 10.0, 100.0):
    vq = quad(lambda z: (p(X) - p(z)) * 2 / ll**2 * z**(m_ - 1), 1, X)[0]
    vf = 2 / (ll**2 * (m_ - 1)) * (X - 1 - X / m_ + X**(1 - m_) / m_)
    assert abs(vq - vf) < 1e-8 * max(1, vf), (X, vq, vf)
# (iv) l^2 = 4k: X = (sqrt(x) + l W / 2)^2 solves dX = k dt + l sqrt(X) dW while sqrt(x) + l W/2 > 0
Wv = sp.symbols("W", real=True)
xx = sp.symbols("x0", positive=True)
Yv = sp.sqrt(xx) + l * Wv / 2
Xv = Yv**2
drift = sp.diff(Xv, Wv, 2) / 2                                   # Ito: dX = X_W dW + X_WW/2 dt
assert sp.simplify(drift - l**2 / 4) == 0                         # = k when l^2 = 4k
assert sp.simplify(sp.diff(Xv, Wv) - l * Yv) == 0                 # = l sqrt(X) while Y > 0
# hitting probability P(S <= t) = 2 Phi(-2 sqrt(x)/(l sqrt t)); x = 1, l = 2, t = 1 -> 2 Phi(-1)
PS = 2 * stats.norm.cdf(-1.0)
assert abs(PS - 0.317311) < 1e-6
rng = np.random.default_rng(735)
nP, nS = 20_000, 2000
W = np.cumsum(rng.standard_normal((nP, nS)) * np.sqrt(1 / nS), axis=1)
hit = (W.min(axis=1) <= -1.0).mean()                              # discrete monitoring: slightly below 2 Phi(-1)
print("Q7 MC P(S<=1) (2000-step monitoring):", round(hit, 4))
assert 0.29 < hit < PS + 0.01, hit

# ---------------------------------------------------------------- Q8 (Oksendal 5.11): Brownian bridge
# Var Y_t = (1-t)^2 int_0^t (1-s)^{-2} ds = t(1-t); Borel-Cantelli bound E M^2_{1-2^{-n-1}} = 2^{n+1} - 1
for tt in (0.1, 0.5, 0.9):
    assert abs((1 - tt)**2 * quad(lambda u: (1 - u)**-2, 0, tt)[0] - tt * (1 - tt)) < 1e-12
for nn in range(1, 8):
    assert abs(quad(lambda u: (1 - u)**-2, 0, 1 - 2.0**(-nn - 1))[0] - (2**(nn + 1) - 1)) < 1e-8
rng = np.random.default_rng(511)
a_, b_ = 1.0, -2.0
nP, nS = 20_000, 1024
tg = np.arange(1, nS + 1) / nS
dB = rng.standard_normal((nP, nS)) * np.sqrt(1 / nS)
sg = np.arange(nS) / nS                                            # left points s_{i}
M = np.cumsum(dB / (1 - sg), axis=1)                               # int_0^t dB/(1-s), left-point sums
Y = a_ * (1 - tg) + b_ * tg + (1 - tg) * M
i50 = nS // 2 - 1                                                  # t = 1/2
assert abs(Y[:, i50].mean() - (a_ * 0.5 + b_ * 0.5)) < 0.02
assert abs(Y[:, i50].var() - 0.25) < 0.01
assert abs(Y[:, -1].mean() - b_) < 1e-12                           # (1 - t) factor kills M at t = 1 on the grid
i99 = int(0.99 * nS) - 1
assert abs(Y[:, i99].var() - tg[i99] * (1 - tg[i99])) < 0.002

# ---------------------------------------------------------------- Q9 (KP PC-Exercise 9.4.2): Euler mean error
a, b, X0, T = 1.5, 0.1, 1.0, 1.0
EX = X0 * np.exp(a * T)
tq = stats.t.ppf(0.95, 19)
assert abs(tq - 1.729133) < 1e-6
mu_exact = {}
for j in (3, 4, 5):
    D = 2.0**-j
    N = int(round(T / D))
    mu_exact[j] = X0 * (1 + a * D)**N - EX
print("Q9 exact mu:", {j: round(v, 4) for j, v in mu_exact.items()})
assert abs(mu_exact[3] - (-0.5274)) < 5e-5
assert abs(mu_exact[4] - (-0.2871)) < 5e-5
assert abs(mu_exact[5] - (-0.1502)) < 5e-5
lead = -0.5 * a**2 * T * EX                                        # leading constant -a^2 T e^{aT}/2
assert abs(lead - (-5.0419)) < 5e-4
# successive ratios -> 2 (weak order 1)
assert abs(mu_exact[3] / mu_exact[4] - 1.837) < 1e-3 and abs(mu_exact[4] / mu_exact[5] - 1.911) < 1e-3
ci9 = {}
for j, seed in ((3, 93), (4, 94), (5, 95)):
    D = 2.0**-j
    N = int(round(T / D))
    rng = np.random.default_rng(seed)
    Yt = np.full((20, 100), X0)
    for _ in range(N):
        Yt = Yt * (1 + a * D + b * rng.standard_normal((20, 100)) * np.sqrt(D))
    muj = Yt.mean(axis=1) - EX
    mh = muj.mean()
    half = tq * muj.std(ddof=1) / np.sqrt(20)
    ci9[j] = (mh, half)
    assert abs(mh - mu_exact[j]) < half + 1e-12, (j, mh, half)      # exact value inside the 90% interval
print("Q9 CIs:", {j: (round(m, 4), round(h, 4)) for j, (m, h) in ci9.items()})
assert abs(ci9[3][0] - (-0.5324)) < 5e-5 and abs(ci9[3][1] - 0.0128) < 5e-5
assert abs(ci9[4][0] - (-0.2936)) < 5e-5 and abs(ci9[4][1] - 0.0120) < 5e-5
assert abs(ci9[5][0] - (-0.1396)) < 5e-5 and abs(ci9[5][1] - 0.0130) < 5e-5

# half-width scale: t * sd(Y_T) / sqrt(NM), sd from E Y^2 = ((1+aD)^2 + b^2 D)^N
sdY = {j: np.sqrt(((1 + a * 2.0**-j)**2 + b * b * 2.0**-j)**(2**j) - (1 + a * 2.0**-j)**(2**(j + 1))) for j in (3, 4, 5)}
print("Q9 sd(Y_T):", {j: round(v, 3) for j, v in sdY.items()}, " expected half-widths:", {j: round(tq * v / np.sqrt(2000), 4) for j, v in sdY.items()})
assert abs(sdY[3] - 0.334) < 1e-3 and abs(sdY[4] - 0.384) < 1e-3 and abs(sdY[5] - 0.415) < 1e-3
assert abs(tq * sdY[3] / np.sqrt(2000) - 0.0129) < 1e-4 and abs(tq * sdY[5] / np.sqrt(2000) - 0.0160) < 1e-4

# ---------------------------------------------------------------- Q10 (KP PC-Exercise 10.3.2): Milstein strong error
def milstein_err(D, nP, rng, euler=False):
    N = int(round(T / D))
    dW = rng.standard_normal((nP, N)) * np.sqrt(D)
    Yv = np.full(nP, X0)
    for i in range(N):
        w = dW[:, i]
        Yv = Yv * (1 + a * D + b * w + (0.0 if euler else 0.5 * b * b * (w * w - D)))
    XT = X0 * np.exp((a - 0.5 * b * b) * T + b * dW.sum(axis=1))
    return np.abs(XT - Yv)

ci10 = {}
for j, seed in ((3, 103), (4, 104), (5, 105), (6, 106)):
    D = 2.0**-j
    e = milstein_err(D, 2000, np.random.default_rng(seed)).reshape(20, 100).mean(axis=1)
    ci10[j] = (e.mean(), tq * e.std(ddof=1) / np.sqrt(20))
print("Q10 CIs:", {j: (round(m, 4), round(h, 4)) for j, (m, h) in ci10.items()})
lower = {j: EX - X0 * (1 + a * 2.0**-j)**(2**j) for j in (3, 4, 5, 6)}          # Jensen lower bound
print("Q10 lower bounds:", {j: round(v, 4) for j, v in lower.items()})
assert abs(lower[3] - 0.5274) < 5e-5 and abs(lower[6] - 0.0769) < 5e-5
for j in (3, 4, 5, 6):
    assert ci10[j][0] + ci10[j][1] > lower[j]                      # interval compatible with the bound
expect10 = {3: (0.5245, 0.0047), 4: (0.2849, 0.0024), 5: (0.1513, 0.0017), 6: (0.0769, 0.0006)}
for j, (m, h) in expect10.items():
    assert abs(ci10[j][0] - m) < 5e-5 and abs(ci10[j][1] - h) < 5e-5, (j, ci10[j])
slope = np.polyfit(np.log2([2.0**-j for j in (3, 4, 5, 6)]), np.log2([ci10[j][0] for j in (3, 4, 5, 6)]), 1)[0]
print("Q10 slope:", round(slope, 3))
assert abs(slope - 0.922) < 0.001
# high precision at Delta = 2^-6: epsilon equals the Jensen lower bound E X_T - E Y_T (Y_T < X_T on every path)
rng = np.random.default_rng(1060)
D, N = 2.0**-6, 64
errs, above = [], 0
for _ in range(5):
    dW = rng.standard_normal((200_000, N)) * np.sqrt(D)
    Yv = np.full(200_000, X0)
    for i in range(N):
        w = dW[:, i]
        Yv = Yv * (1 + a * D + b * w + 0.5 * b * b * (w * w - D))
    XT = X0 * np.exp((a - 0.5 * b * b) * T + b * dW.sum(axis=1))
    errs.append(np.abs(XT - Yv)); above += int((Yv > XT).sum())
errs = np.concatenate(errs)
eps6, se6 = errs.mean(), errs.std() / np.sqrt(errs.size)
print("Q10 eps(2^-6) =", round(eps6, 5), "+-", round(se6, 5), " paths with Y > X:", above)
assert above == 0 and abs(eps6 - lower[6]) < 3 * se6
assert abs(stats.norm.cdf(-7.5) - 3.2e-14) < 1e-15                  # P(R < -a^2 T/2 / (a b sqrt T)) heuristic
for j, l2 in ((3, -0.93), (4, -1.81), (5, -2.72), (6, -3.70)):
    assert abs(np.log2(ci10[j][0]) - l2) < 0.005
assert abs(np.log2(lower[3] / lower[6]) / 3 - 0.93) < 0.005          # slope of the bound on 2^-3..2^-6
assert abs((2.736801 - 0.140275) / 3 - 0.87) < 0.005                 # KP Figure 9.3.3 end points (Euler, b = 0.1)
assert abs(2**-3.705836 - 0.077) < 5e-4                              # KP Figure 10.3.1 end point
# why Y_T < X_T: ln(Y_T/X_T) = sum of N i.i.d. xi = ln m(dW) - (a - b^2/2) D - b dW; CLT z-score by quadrature
zs = {}
for j in (3, 6):
    D, N = 2.0**-j, 2**j
    gx, gw = np.polynomial.hermite_e.hermegauss(80)
    w = gx * np.sqrt(D); wt = gw / gw.sum()
    m = 1 + a * D + b * w + 0.5 * b * b * (w * w - D)
    assert np.all(m > 0)                                            # m = (1+bw)^2/2 + 1/2 + (a - b^2/2) D > 0
    xi = np.log(m) - (a - 0.5 * b * b) * D - b * w
    Exi = (wt * xi).sum(); Vxi = (wt * xi**2).sum() - Exi**2
    zs[j] = N * Exi / np.sqrt(N * Vxi)
print("Q10 z-scores of ln(Y_T/X_T):", {j: round(z, 2) for j, z in zs.items()})
assert abs(zs[3] - (-7.83)) < 0.01 and abs(zs[6] - (-7.46)) < 0.01
assert abs(a / (2 * b) - 7.5) < 1e-12 and 1e-14 < stats.norm.cdf(zs[6]) < 1e-13
# Euler's order-1/2 term b^2 e^{aT} sqrt(T D/2) overtakes the drift error (a^2 T/2) e^{aT} D only below D ~ 4e-5
Dx = (b * b / np.sqrt(2) / (0.5 * a * a))**2
assert abs(Dx - 3.95e-5) < 1e-7
# the same experiment with Euler: error also ~ order 1 at these step sizes (b small)
rng = np.random.default_rng(1061)
eps6_eu = np.mean(milstein_err(2.0**-6, 200_000, rng, euler=True))
print("Q10 Euler eps(2^-6) =", round(eps6_eu, 4))
assert abs(eps6_eu - lower[6]) < 3e-4                         # Euler has the same mean (1+a D)^N
# Euler with b = 1: strong error visibly order 1/2 -- slope over 2^-4..2^-8
b_save = b
b = 1.0
rng = np.random.default_rng(1062)
ee = [np.mean(milstein_err(2.0**-j, 40_000, rng, euler=True)) for j in (4, 6, 8)]
mm = [np.mean(milstein_err(2.0**-j, 40_000, rng)) for j in (4, 6, 8)]
sl_e = np.polyfit(np.log2([2.0**-j for j in (4, 6, 8)]), np.log2(ee), 1)[0]
sl_m = np.polyfit(np.log2([2.0**-j for j in (4, 6, 8)]), np.log2(mm), 1)[0]
print("Q10 b=1 slopes: Euler", round(sl_e, 2), " Milstein", round(sl_m, 2))
assert abs(sl_e - 0.51) < 0.005 and abs(sl_m - 0.95) < 0.005
b = b_save

# ---------------------------------------------------------------- Q11 (original): CIR exact transition and Feller
kap, th, sig, r0, tt = 2.0, 0.04, 0.3, 0.03, 1.0
nu = 2 * kap * th / sig**2
assert abs(nu - 1.7778) < 1e-4 and abs(2 * kap * th / 0.5**2 - 0.64) < 1e-12
ct = sig**2 * (1 - np.exp(-kap * tt)) / (4 * kap)
dof = 4 * kap * th / sig**2
lam = r0 * np.exp(-kap * tt) / ct
mean_r = th + (r0 - th) * np.exp(-kap * tt)
var_r = r0 * sig**2 * np.exp(-kap * tt) * (1 - np.exp(-kap * tt)) / kap + th * sig**2 * (1 - np.exp(-kap * tt))**2 / (2 * kap)
print("Q11: c_t", round(ct, 6), " d", round(dof, 4), " lambda", round(lam, 4), " mean", round(mean_r, 6), " var", var_r)
assert abs(ct - 0.0097275) < 1e-7 and abs(dof - 3.5556) < 1e-4 and abs(lam - 0.41738) < 1e-5
assert abs(mean_r - 0.038647) < 1e-6 and abs(var_r - 8.3086e-4) < 1e-8
assert abs(ct * (dof + lam) - mean_r) < 1e-12 and abs(ct**2 * 2 * (dof + 2 * lam) - var_r) < 1e-12
# Laplace transform of the scaled ncx2 versus the affine formula (numerical integration)
for u in (1.0, 10.0, 50.0):
    lt_num = quad(lambda z: np.exp(-u * ct * z) * stats.ncx2.pdf(z, dof, lam), 0, np.inf)[0]
    lt_aff = (1 + 2 * u * ct)**(-2 * kap * th / sig**2) * np.exp(-u * np.exp(-kap * tt) * r0 / (1 + 2 * u * ct))
    assert abs(lt_num - lt_aff) < 1e-8, (u, lt_num, lt_aff)
# Riccati: B(tau) solves B' = -kappa B - sigma^2 B^2/2, A' = kappa theta B
tau, lm, kp_, th_, sg_ = sp.symbols("tau lambda kappa theta sigma", positive=True)
c_ = sg_**2 * (1 - sp.exp(-kp_ * tau)) / (4 * kp_)
Bf = lm * sp.exp(-kp_ * tau) / (1 + 2 * lm * c_)
Af = 2 * kp_ * th_ / sg_**2 * sp.log(1 + 2 * lm * c_)
assert sp.simplify(sp.diff(Bf, tau) + kp_ * Bf + sg_**2 * Bf**2 / 2) == 0
assert sp.simplify(sp.diff(Af, tau) - kp_ * th_ * Bf) == 0
assert Bf.subs(tau, 0) == lm and sp.simplify(Af.subs(tau, 0)) == 0
# exact sampling versus moments and a probability
P_low = stats.ncx2.cdf(0.02 / ct, dof, lam)
print("Q11: P(r_1 < 0.02) =", round(P_low, 5))
assert abs(P_low - 0.29715) < 5e-6
rng = np.random.default_rng(1111)
rs = ct * rng.noncentral_chisquare(dof, lam, size=1_000_000)
assert abs(rs.mean() - mean_r) < 3 * np.sqrt(var_r / 1e6)
assert abs(rs.var() - var_r) < 0.01 * var_r
assert abs((rs < 0.02).mean() - P_low) < 0.002
# full-truncation Euler (Delta = 1/4, 1/16) is biased for P(r_1 < 0.02); exact sampler is not
for Dlt, pref in ((0.25, 0.3305), (1 / 16, 0.3052)):
    rng = np.random.default_rng(1112)
    r = np.full(400_000, r0)
    for _ in range(int(round(tt / Dlt))):
        rp = np.maximum(r, 0.0)
        r = r + kap * (th - rp) * Dlt + sig * np.sqrt(rp * Dlt) * rng.standard_normal(r.size)
    pe = (np.maximum(r, 0) < 0.02).mean()
    print(f"Q11: full-truncation Euler Delta={Dlt}: P(r_1<0.02) = {pe:.4f}")
    assert abs(pe - pref) < 5e-5 and pe - P_low > 5 * np.sqrt(P_low * (1 - P_low) / r.size)   # bias >> MC error

print("all checks passed")
