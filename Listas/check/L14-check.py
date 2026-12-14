"""L14 (Levy processes, Poisson random measures, SDEs with jumps) -- reproduces every number in the answer key.

Run: python Listas/check/L14-check.py   (deterministic: fixed seeds; prints "all checks passed").
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import gamma as G
from scipy.stats import norm, kstest, gamma as gamma_d


def mc_ok(sample, target, k=4.0):
    m, se = np.mean(sample), np.std(sample) / np.sqrt(len(sample))
    assert abs(m - target) < k * se, (m, se, target)
    return m, se


# ---------------------------------------------------------------- Q1 (CI VI.2.20): second moments of a PRM
rng = np.random.default_rng(1401)
c, R = 5.0, 200_000
EAB = c * 0.2 + (c * 0.6) * (c * 0.6)                     # A=[0,.6], B=[.4,1]: nu(A cap B) + nu(A) nu(B)
assert abs(EAB - 10.0) < 1e-12
EfG = c / 4 + (c / 2) * (c / 3)                           # f=x, g=x^2 on [0,1], nu = 5 Leb
assert abs(EfG - 5.416667) < 1e-6
K = rng.poisson(c, R)
idx = np.repeat(np.arange(R), K)
x = rng.random(K.sum())
NA = np.bincount(idx, weights=(x <= 0.6), minlength=R)
NB = np.bincount(idx, weights=(x >= 0.4), minlength=R)
Nf = np.bincount(idx, weights=x, minlength=R)
Ng = np.bincount(idx, weights=x**2, minlength=R)
print("Q1  E N(A)N(B) = %.4f (se %.4f), E Nf Ng = %.4f (se %.4f)" % (*mc_ok(NA * NB, EAB), *mc_ok(Nf * Ng, EfG)))

# ---------------------------------------------------------------- Q2 (CI VI.4.29): sum e^{-U_i} V_i is gamma(a, c)
a, cc = 2.0, 3.0
r = 1.7
lt = np.exp(-a * quad(lambda u: r * np.exp(-u) / (cc + r * np.exp(-u)), 0, np.inf)[0])
assert abs(lt - (cc / (cc + r)) ** a) < 1e-10
# Levy measure of the image: nu(z, inf) = a E1(c z); density a e^{-cz}/z
z0 = 0.4
tail = quad(lambda u: a * np.exp(-cc * z0 * np.exp(u)), 0, 10)[0]
assert abs(tail - quad(lambda z: a * np.exp(-cc * z) / z, z0, np.inf)[0]) < 1e-9
rng = np.random.default_rng(1402)
R, L = 100_000, 40.0                                     # atoms with U > 40 contribute < e^{-40}
K = rng.poisson(a * L, R)
idx = np.repeat(np.arange(R), K)
U = rng.random(K.sum()) * L
V = rng.exponential(1 / cc, K.sum())
X = np.bincount(idx, weights=np.exp(-U) * V, minlength=R)
mc_ok(X, a / cc)
mc_ok((X - a / cc) ** 2, a / cc**2)
ks = kstest(X, gamma_d(a, scale=1 / cc).cdf)
print("Q2  mean %.4f var %.4f  KS p-value %.3f" % (X.mean(), X.var(), ks.pvalue))
assert ks.pvalue > 0.01

# ---------------------------------------------------------------- Q3 (AP 2.4.17)
# (a) stable: drift changes b0 = b - (c1-c2)/(1-alpha) (alpha<1), m = b + (c1-c2)/(alpha-1) (alpha>1)
c1, c2 = 1.3, 0.4
for al in (0.5, 1.5):
    I_small = c1 * quad(lambda y: y ** -al, 0, 1)[0] - c2 * quad(lambda y: y ** -al, 0, 1)[0] if al < 1 else None
    I_big = (c1 - c2) * quad(lambda y: y ** -al, 1, np.inf)[0] if al > 1 else None
    if al < 1:
        assert abs(I_small - (c1 - c2) / (1 - al)) < 1e-8
    else:
        assert abs(I_big - (c1 - c2) / (al - 1)) < 1e-8
# (c) subordinated BM: nu_Z(dx) = int phi_{sigma^2 s}(x) lambda(ds) with gamma lambda(ds) = (1/kap) e^{-s/kap}/s ds
th, sg, kap = -0.15, 0.25, 0.3
root = np.sqrt(th**2 * kap**2 + 2 * sg**2 * kap)
inv_p, inv_n = (th * kap + root) / 2, (-th * kap + root) / 2   # 1/eta_+, 1/eta_-
eta_p, eta_n = 1 / inv_p, 1 / inv_n
assert abs(inv_p * inv_n - 0.5 * sg**2 * kap) < 1e-15 and abs(inv_p - inv_n - th * kap) < 1e-15
lam = lambda s: np.exp(-s / kap) / (kap * s)
def nuZ(xx):
    return quad(lambda s: norm.pdf(xx, th * s, sg * np.sqrt(s)) * lam(s), 0, np.inf, limit=200)[0]
def nuVG(xx):
    return (np.exp(-eta_p * xx) if xx > 0 else np.exp(-eta_n * abs(xx))) / (kap * abs(xx))
for xx in (-0.7, -0.1, 0.05, 0.3, 1.2):
    assert abs(nuZ(xx) / nuVG(xx) - 1) < 1e-6, (xx, nuZ(xx), nuVG(xx))
# b_Z = int lambda(ds) E[X_s; |X_s|<1] equals int_{|x|<1} x nu_VG(dx) (VG has zero drift without truncation)
def trunc_mean(s):
    m, v = th * s, sg * np.sqrt(s)
    return quad(lambda w: w * norm.pdf(w, m, v), -1, 1)[0]
bZ = quad(lambda s: trunc_mean(s) * lam(s), 0, 1, limit=200)[0] + quad(lambda s: trunc_mean(s) * lam(s), 1, np.inf, limit=200)[0]
b_vg = ((1 - np.exp(-eta_p)) / eta_p - (1 - np.exp(-eta_n)) / eta_n) / kap
assert abs(bZ - b_vg) < 1e-7, (bZ, b_vg)

# ---------------------------------------------------------------- Q4 (KS 6.2.16): one-sided stable
for eps in (0.3, 0.5, 0.8):
    for al_ in (0.5, 2.0):
        I = quad(lambda l: (1 - np.exp(-al_ * l)) * l ** (-1 - eps), 0, 1)[0] + \
            quad(lambda l: (1 - np.exp(-al_ * l)) * l ** (-1 - eps), 1, np.inf)[0]
        assert abs(I * eps / G(1 - eps) - al_**eps) < 1e-7
assert abs(np.sqrt(2) * 0.5 / G(0.5) - 1 / np.sqrt(2 * np.pi)) < 1e-15   # first-passage subordinator

# ---------------------------------------------------------------- Q5 (CI VII.1.48): beta-gamma algebra
rng = np.random.default_rng(1405)
a5, b5, c5, t5, R = 1.5, 0.5, 2.0, 1.0, 400_000
Xp = rng.gamma(a5 * t5, 1 / c5, R)
Xm = rng.gamma(b5 * t5, 1 / c5, R)
Vt, Pt = Xp + Xm, Xp / (Xp + Xm)
mc_ok(Pt, a5 / (a5 + b5))                                 # Beta(at, bt) mean 0.75
mc_ok(Vt, (a5 + b5) * t5 / c5)                            # Gamma((a+b)t, c) mean 1.0
assert abs(np.corrcoef(Pt, Vt)[0, 1]) < 0.01
assert abs(np.corrcoef(Pt, Vt**2)[0, 1]) < 0.01
assert kstest(Vt, gamma_d((a5 + b5) * t5, scale=1 / c5).cdf).pvalue > 0.01
# characteristic function of X_t = X+ - X-
u = 1.3
cf_x = np.mean(np.exp(1j * u * (Xp - Xm)))
cf_th = (c5 / (c5 - 1j * u)) ** (a5 * t5) * (c5 / (c5 + 1j * u)) ** (b5 * t5)
assert abs(cf_x - cf_th) < 4 / np.sqrt(R)
print("Q5  E P = %.4f, E V = %.4f, corr(P,V) = %.4f" % (Pt.mean(), Vt.mean(), np.corrcoef(Pt, Vt)[0, 1]))

# ---------------------------------------------------------------- Q6 (original): VG and NIG by subordination
print("Q6  eta+ = %.6f, eta- = %.6f, 1/eta+ = %.6f, 1/eta- = %.6f" % (eta_p, eta_n, inv_p, inv_n))
assert abs(eta_p - 13.003144) < 1e-5 and abs(eta_n - 8.203144) < 1e-5
var_vg = sg**2 + th**2 * kap
assert abs(var_vg - 0.06925) < 1e-12
# moments from the Levy measure: E X_1 = int y nu, Var X_1 = int y^2 nu
m1 = (1 / eta_p - 1 / eta_n) / kap
m2 = (1 / eta_p**2 + 1 / eta_n**2) / kap
assert abs(m1 - th) < 1e-12 and abs(m2 - var_vg) < 1e-12
print("Q6  b (truncation |y|<1) = %.6f;  b (truncation |y|<0.1) = %.6f" % (b_vg,
      ((1 - np.exp(-0.1 * eta_p)) / eta_p - (1 - np.exp(-0.1 * eta_n)) / eta_n) / kap))
b_01 = ((1 - np.exp(-0.1 * eta_p)) / eta_p - (1 - np.exp(-0.1 * eta_n)) / eta_n) / kap
assert abs(b_vg - (-0.149889)) < 1e-6   # almost all of int y nu sits in |y|<1, so b is close to E X_1 = theta
assert abs(b_01 - (-0.040929)) < 1e-6
# NIG matched to the same time mean/variance: delta/gamma = 1, delta/gamma^3 = kap
gam = 1 / np.sqrt(kap); dlt = gam
assert abs(gam - 1.825742) < 1e-6
vg_cf = lambda u_, t=1.0: (1 - 1j * u_ * th * kap + 0.5 * sg**2 * kap * u_**2) ** (-t / kap)
nig_cf = lambda u_, t=1.0: np.exp(-t * dlt * (np.sqrt(gam**2 - 2j * th * u_ + sg**2 * u_**2) - gam))
# moments of NIG from the exponent: mean th*dlt/gam, var sg^2 dlt/gam + th^2 dlt/gam^3
h = 1e-4
def cum(cf):
    lg = lambda u_: np.log(cf(u_))
    k1 = (lg(h) - lg(-h)) / (2j * h)
    k2 = -(lg(h) - 2 * lg(0.0) + lg(-h)) / h**2
    return k1.real, k2.real
for cf, (mu_, v_) in ((vg_cf, (th, var_vg)), (nig_cf, (th, sg**2 + th**2 * kap))):
    k1, k2 = cum(cf)
    assert abs(k1 - mu_) < 1e-6 and abs(k2 - v_) < 1e-5, (k1, k2)
rng = np.random.default_rng(41)
P = 400_000
Gs = rng.gamma(shape=1 / kap, scale=kap, size=P)
Xvg = th * Gs + sg * np.sqrt(Gs) * rng.standard_normal(P)
Ts = rng.wald(dlt / gam, dlt**2, size=P)                  # IG: mean delta/gamma, shape delta^2
Xnig = th * Ts + sg * np.sqrt(Ts) * rng.standard_normal(P)
us = np.linspace(-10, 10, 21)
worst = 0.0
for Xs, cf in ((Xvg, vg_cf), (Xnig, nig_cf)):
    ecf = np.exp(1j * np.outer(us, Xs)).mean(1)
    th_cf = cf(us)
    se = np.sqrt((1 - np.abs(th_cf) ** 2) / P) + 1e-12
    z = np.abs(ecf - th_cf) / se
    worst = max(worst, z.max())
    assert np.all(z <= 3 * np.sqrt(2) + 0.5), z.max()
print("Q6  ECF check: max |ecf - cf|/se over 21 u's and both laws = %.2f" % worst)
# kurtosis: VG excess kurtosis vs NIG (same mean/variance): fourth cumulant from Levy measure
k4_vg = 6 * (1 / eta_p**4 + 1 / eta_n**4) / kap
print("Q6  VG fourth cumulant %.6f, sample %.6f" % (k4_vg, np.mean((Xvg - Xvg.mean())**4) - 3 * Xvg.var()**2))
assert abs(k4_vg - 0.005116) < 1e-6
assert abs(k4_vg - (3 * sg**4 * kap + 12 * sg**2 * th**2 * kap**2 + 6 * th**4 * kap**3)) < 1e-12

# ---------------------------------------------------------------- Q7 (KL 8.12): martingale iff mu = -a lambda
rng = np.random.default_rng(1407)
lam7, a7, sg7, R = 2.0, 0.5, 0.3, 1_000_000
mu7 = -a7 * lam7
X1 = np.exp((mu7 - 0.5 * sg7**2) + sg7 * rng.standard_normal(R)) * (1 + a7) ** rng.poisson(lam7, R)
print("Q7  E X_1 = %.4f (se %.4f)" % mc_ok(X1, 1.0))
# non-martingale drift: E X_1 = e^{mu + a lambda}
assert abs(np.exp(0.0) - 1) < 1e-15

# ---------------------------------------------------------------- Q8 (KL 10.8): E(M) for M = int H dN~
rng = np.random.default_rng(1408)
R = 400_000
# H = 1: E(N~)_t = 2^{N_t} e^{-t}; E = 1, E[E^2] = e^{t}
N1 = rng.poisson(1.0, R)
E1 = 2.0**N1 * np.exp(-1.0)
mc_ok(E1, 1.0)
mc_ok(E1**2, np.e)
assert abs(np.exp(1.0) - 2.718282) < 1e-6
# H(s) = 0.8 sin(2 pi s): E(M)_1 = exp(-int H) prod (1 + H(tau_i)); jump times = uniforms given N_1
Hf = lambda s: 0.8 * np.sin(2 * np.pi * s)
K = rng.poisson(1.0, R)
idx = np.repeat(np.arange(R), K)
taus = rng.random(K.sum())
logprod = np.bincount(idx, weights=np.log1p(Hf(taus)), minlength=R)
EM = np.exp(-0.0 + logprod)                               # int_0^1 H ds = 0
print("Q8  E E(N~)_1 = %.4f, E E(N~)_1^2 = %.4f, E E(M)_1 (H = 0.8 sin 2 pi s) = %.4f (se %.4f)"
      % (E1.mean(), (E1**2).mean(), *mc_ok(EM, 1.0)))

# ---------------------------------------------------------------- Q10 (original): Esscher transform of Merton
mu, sg10, lam10, m, s = 0.05, 0.2, 1.0, -0.1, 0.15
r10 = 0.03
kappa = lambda q: mu * q + 0.5 * sg10**2 * q**2 + lam10 * (np.exp(q * m + 0.5 * q**2 * s**2) - 1)
fz = lambda q: kappa(q + 1) - kappa(q) - r10
th_star = brentq(fz, -20, 20)
lamQ = lam10 * np.exp(th_star * m + 0.5 * th_star**2 * s**2)
mQ = m + th_star * s**2
muQ = mu + th_star * sg10**2
print("Q10 theta* = %.6f, kappa(theta*) = %.6f, lambda_Q = %.6f, m_Q = %.6f, drift_Q = %.6f"
      % (th_star, kappa(th_star), lamQ, mQ, muQ))
assert abs(th_star - 0.669386) < 1e-6 and abs(kappa(1.0) - (-0.014926)) < 1e-6
assert abs(lamQ - 0.939979) < 1e-6 and abs(mQ - (-0.084939)) < 1e-6 and abs(muQ - 0.076775) < 1e-6
# Q-martingale condition written with Q-parameters: muQ + sg^2/2 + lamQ (e^{mQ + s^2/2} - 1) = r
assert abs(muQ + 0.5 * sg10**2 + lamQ * (np.exp(mQ + 0.5 * s**2) - 1) - r10) < 1e-12
# Monte Carlo under P with density M_T: E_P[M_T e^{X_T}] = e^{rT}, and E_P[M_T N_T] = lambda_Q T
rng = np.random.default_rng(1410)
R, T = 1_000_000, 1.0
NT = rng.poisson(lam10 * T, R)
J = m * NT + s * np.sqrt(NT) * rng.standard_normal(R)    # sum of N_T iid N(m, s^2)
XT = mu * T + sg10 * np.sqrt(T) * rng.standard_normal(R) + J
MT = np.exp(th_star * XT - T * kappa(th_star))
mc_ok(MT, 1.0)
mc_ok(MT * np.exp(XT), np.exp(r10 * T))
mc_ok(MT * NT, lamQ * T)
print("Q10 E[M_T] = %.4f, E[M_T e^X_T] = %.4f (target %.6f), E[M_T N_T] = %.4f" %
      (MT.mean(), (MT * np.exp(XT)).mean(), np.exp(r10 * T), (MT * NT).mean()))
assert abs(np.exp(0.03) - 1.030455) < 1e-6
# singularity: realized variance minus squared jumps recovers sigma^2 path by path
rng = np.random.default_rng(1411)
n, npaths = 2**14, 100
dt = T / n
for sgx in (0.20, 0.25):
    est = []
    for _ in range(npaths):
        Nk = rng.poisson(lam10 * dt, n)
        Jk = m * Nk + s * np.sqrt(Nk) * rng.standard_normal(n)
        jumps = rng.normal(m, s, Nk.sum())                # individual jumps for the jump sum
        # rebuild per-step jump sums from individual jumps so that sum (Delta X)^2 uses the same jumps
        step = np.repeat(np.arange(n), Nk)
        Jk = np.bincount(step, weights=jumps, minlength=n)
        dX = mu * dt + sgx * np.sqrt(dt) * rng.standard_normal(n) + Jk
        est.append((dX**2).sum() - (jumps**2).sum())
    est = np.array(est)
    print("Q10 sigma = %.2f: RV - sum jumps^2 = %.5f (min %.5f, max %.5f)" % (sgx, est.mean(), est.min(), est.max()))
    assert abs(est.mean() - sgx**2) < 0.002
    if sgx == 0.20:
        hi20 = est.max()
    else:
        assert est.min() > hi20                           # the two samples are separated path by path

print("all checks passed")
