"""L11 (Markov processes, generators, martingale problem) -- reproduces every number in the answer key.

Run: python Listas/check/L11-check.py   (deterministic; prints "all checks passed").
"""
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.special import gamma as G

# ---------------------------------------------------------------- Q1 (LG 6.23): reflected BM
gh_x, gh_w = np.polynomial.hermite_e.hermegauss(80)       # weight e^{-z^2/2}

def Qt(f, t, x):
    """Q_t f(x) = E f(|x + sqrt(t) Z|) = int_0^inf (p_t(y-x) + p_t(y+x)) f(y) dy  (f smooth after even extension)."""
    return np.sum(gh_w * f(np.abs(x + np.sqrt(t) * gh_x))) / np.sqrt(2 * np.pi)

f1 = lambda y: np.exp(-y * y)                       # f'(0) = 0
f1pp = lambda y: (4 * y * y - 2) * np.exp(-y * y)
for x in (0.0, 0.3, 1.0, 2.5):
    t = 1e-4
    assert abs((Qt(f1, t, x) - f1(x)) / t - 0.5 * f1pp(x)) < 1e-3, x
# f(y) = e^{-y}, f'(0) = -1: Q_t f(0) = E e^{-sqrt(t)|Z|} = 2 e^{t/2} Phi(-sqrt t); quotient ~ -sqrt(2/(pi t))
from scipy.stats import norm
for t in (1e-2, 1e-4, 1e-6):
    q = (2 * np.exp(t / 2) * norm.cdf(-np.sqrt(t)) - 1.0) / t
    assert abs(q / (-np.sqrt(2 / (np.pi * t))) - 1) < 0.2, (t, q)
    assert abs(q - (-np.sqrt(2 / (np.pi * t)) + 0.5)) < 0.05 * np.sqrt(1 / t) * t**0.5 + 0.1, (t, q)

# ---------------------------------------------------------------- Q2 (SP 7.14): Green function of BM_d
for d in (3, 4, 5):
    r = 1.7
    num = quad(lambda t: (2 * np.pi * t) ** (-d / 2) * np.exp(-r * r / (2 * t)), 0, np.inf)[0]
    c = G(d / 2) / (np.pi ** (d / 2) * (d - 2))
    assert abs(num - c * r ** (2 - d)) < 1e-10, d
    assert abs(c - G(d / 2 - 1) / (2 * np.pi ** (d / 2))) < 1e-14
assert abs(G(1.5) / (np.pi**1.5 * 1) - 1 / (2 * np.pi)) < 1e-14      # d = 3: g(x) = 1/(2 pi |x|)

# ---------------------------------------------------------------- Q4 (Oksendal 7.18), Q5 (7.4)
x, a, b, mu, sig, k = sp.symbols("x a b mu sigma k", real=True)
fs = sp.exp(-2 * mu * x / sig**2)
assert sp.simplify(mu * sp.diff(fs, x) + sig**2 / 2 * sp.diff(fs, x, 2)) == 0
p_c = (fs - fs.subs(x, a)) / (fs.subs(x, b) - fs.subs(x, a))
assert sp.simplify(p_c.subs(x, a)) == 0 and sp.simplify(p_c.subs(x, b) - 1) == 0
assert sp.limit(p_c, mu, 0) .equals((x - a) / (b - a))
num_p = float(p_c.subs({x: 0.3, a: 0, b: 1, mu: 0.5, sig: 1}))
assert abs(num_p - (1 - np.exp(-0.3)) / (1 - np.exp(-1))) < 1e-14 and abs(num_p - 0.41002) < 1e-5
# 7.4: E^x tau_k = k^2 p_k - x^2 with k p_k = x
assert sp.simplify(k**2 * (x / k) - x**2 - x * (k - x)) == 0

# ---------------------------------------------------------------- Q6 (LG 6.29.5): BM, E_x T_eps = eps^2
fq = lambda y: np.sin(y) + y**2
for xx in (0.0, 0.7):
    for eps in (1e-2, 1e-3):
        ratio = (0.5 * (fq(xx + eps) + fq(xx - eps)) - fq(xx)) / eps**2
        assert abs(ratio - 0.5 * (-np.sin(xx) + 2)) < eps, (xx, eps)

# ---------------------------------------------------------------- Q7 (LG 6.25): BM with drift mu>0 stopped at 0
mu_, xx, yy = 0.8, 0.5, 2.0
phi = lambda z: np.exp(-2 * mu_ * z)
pform = (phi(xx) - phi(yy)) / (1 - phi(yy))
pscale = (np.exp(-2 * mu_ * xx) - np.exp(-2 * mu_ * yy)) / (1 - np.exp(-2 * mu_ * yy))  # classical scale formula
assert abs(pform - pscale) < 1e-15 and abs(pform - 0.42593) < 1e-5

# ---------------------------------------------------------------- Q10 (original): OU and CIR speed measures
kap, th, s = 2.0, 0.05, 0.3
nu = 2 * kap * th / s**2
assert abs(nu - 2.2222222) < 1e-6 and nu >= 1                         # Feller condition holds
rate = 2 * kap / s**2
m = lambda z: z ** (nu - 1) * np.exp(-rate * z)                      # speed density up to a constant
Z = quad(m, 0, np.inf)[0]
mean = quad(lambda z: z * m(z), 0, np.inf)[0] / Z
var = quad(lambda z: z * z * m(z), 0, np.inf)[0] / Z - mean**2
assert abs(mean - th) < 1e-7 and abs(var - th * s**2 / (2 * kap)) < 1e-8 and abs(th * s**2 / (2 * kap) - 0.001125) < 1e-15
# zero-flux: (1/2)(sigma^2 x pi)' - kappa(theta - x) pi = 0 for the Gamma density
z = sp.symbols("z", positive=True)
K, TH, S = sp.Rational(2), sp.Rational(1, 20), sp.Rational(3, 10)
NU, RT = 2 * K * TH / S**2, 2 * K / S**2
pi_z = z ** (NU - 1) * sp.exp(-RT * z)
assert sp.simplify(sp.diff(S**2 * z * pi_z, z) / 2 - K * (TH - z) * pi_z) == 0
# OU: zero flux for N(0, s^2/(2 kap))
OU = sp.exp(-z**2 * K / S**2)
assert sp.simplify(sp.diff(S**2 * OU, z) / 2 + K * z * OU) == 0
# scale near 0: p'(x) ~ x^{-nu}; p(0+) finite iff nu < 1
assert sp.integrate(z ** (-sp.Rational(1, 2)), (z, 0, 1)) == 2              # nu = 1/2: finite
assert sp.integrate(z ** (-NU), (z, 0, 1)) == sp.oo                        # nu = 20/9: infinite
# generator of CIR from the exact transition: E_x e^{-u r_h} -> (Q_h f - f)/h -> A f, error O(h)
u, x0 = 10.0, 0.04
def Qh_f(h):
    c = s**2 * (1 - np.exp(-kap * h)) / (4 * kap)
    return (1 + 2 * c * u) ** (-nu) * np.exp(-u * np.exp(-kap * h) * x0 / (1 + 2 * c * u))
Af = (-kap * (th - x0) * u + 0.5 * s**2 * x0 * u**2) * np.exp(-u * x0)
hs = 2.0 ** -np.arange(6, 14)
err = np.array([abs((Qh_f(h) - np.exp(-u * x0)) / h - Af) for h in hs])
slope = np.polyfit(np.log(hs), np.log(err), 1)[0]
assert abs(slope - 1) < 0.05 and err[-1] < 1e-3, (slope, err[-1])
assert abs(Af - (-0.0134064)) < 1e-7, Af
# stationary Laplace transform: h -> infinity gives the Gamma(nu, rate) transform
cinf = s**2 / (4 * kap)
assert abs((1 + 2 * cinf * u) ** (-nu) - (1 + u / rate) ** (-nu)) < 1e-15

print("all checks passed")
