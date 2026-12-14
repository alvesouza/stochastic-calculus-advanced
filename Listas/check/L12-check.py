"""L12 (Brownian motion and PDEs: Dirichlet problem, Kolmogorov equations, Feynman-Kac) -- reproduces every number
and closed form in the answer key.

Run: python Listas/check/L12-check.py   (deterministic, fixed seeds; prints "all checks passed").
"""
import numpy as np
import sympy as sp
from scipy.integrate import quad, dblquad

rng = np.random.default_rng(12)

# ---------------------------------------------------------------- Q1 (KS 2.25): E^x tau_{B_r} = (r^2-|x|^2)/d
def exit_time_mc(x, r, n, dt, rng):
    """Euler-monitored exit time of BM_d from B_r (discrete monitoring: slight upward bias O(sqrt dt))."""
    p = np.tile(np.asarray(x, float), (n, 1))
    tau = np.zeros(n)
    alive = np.ones(n, bool)
    t = 0.0
    while alive.any():
        t += dt
        p[alive] += np.sqrt(dt) * rng.standard_normal((alive.sum(), p.shape[1]))
        out = alive & (np.einsum('ij,ij->i', p, p) >= r * r)
        tau[out] = t
        alive &= ~out
    return tau.mean(), tau.std() / np.sqrt(n)

m, se = exit_time_mc([0.5, 0.0], 1.0, 20000, 1e-4, rng)
assert abs((1 - 0.25) / 2 - 0.375) < 1e-15
assert abs(m - 0.375) < 0.012 + 3 * se, (m, se)          # bias ~ +0.006 from discrete monitoring
m3, se3 = exit_time_mc([0.0, 0.0, 0.0], 1.0, 20000, 1e-4, rng)
assert abs(m3 - 1 / 3) < 0.012 + 3 * se3, (m3, se3)
print(f"Q1: E tau (d=2,|x|=.5) MC={m:.4f}+-{se:.4f} vs 0.375;  (d=3,x=0) MC={m3:.4f}+-{se3:.4f} vs 0.3333")

# ---------------------------------------------------------------- Q3 (OK 9.7): planar annulus exit
def p_inner(x, rho, R):
    return (np.log(R) - np.log(x)) / (np.log(R) - np.log(rho))

assert abs(p_inner(1.0, 0.1, 10.0) - 0.5) < 1e-14
assert abs(p_inner(1.0, 1e-6, 10.0) - 0.142857) < 1e-6          # ln 10 / ln 10^7 = 1/7
assert p_inner(1.0, 1e-300, 10.0) < 0.004                          # -> 0 only logarithmically
print("Q3: P(tau_rho<tau_R) =", p_inner(1, .1, 10), p_inner(1, 1e-6, 10))

# ---------------------------------------------------------------- Q4 (OK 9.11): Poisson kernel, harmonic measures
P = lambda r, th: (1 - r * r) / (1 - 2 * r * np.cos(th) + r * r)
assert abs(quad(lambda t: P(0.7, t - 1.1), 0, 2 * np.pi)[0] / (2 * np.pi) - 1) < 1e-12
arc = quad(lambda t: P(0.5, t), -np.pi / 2, np.pi / 2)[0] / (2 * np.pi)
assert abs(arc - 2 / np.pi * np.arctan(3.0)) < 1e-12 and abs(arc - 0.795167) < 1e-6
# (b)-(c): image of dt/2pi under t -> phi(e^{it}) = -cot(t/2) is the Cauchy law
f = lambda x: 1 / (1 + (x - 1) ** 2)
lhs = quad(lambda t: f(-1 / np.tan(t / 2)), 0, 2 * np.pi, limit=200)[0] / (2 * np.pi)
rhs = quad(lambda x: f(x) / (1 + x * x), -np.inf, np.inf)[0] / np.pi
assert abs(lhs - rhs) < 1e-9 and abs(rhs - 0.4) < 1e-9          # exact: 2/5
assert abs(quad(lambda t: np.sin(t / 2) ** 2, 0, 2 * np.pi)[0] / (2 * np.pi) - 0.5) < 1e-12
# (d): mu_H^w for w=1+2i, interval [0,3], via the disk picture (z0 = psi(w), arc t in [pi, pi+2 arctan 3])
w = 1 + 2j
z0 = (w - 1j) / (w + 1j)
assert abs(z0 - (0.4 - 0.2j)) < 1e-14
r0, th0 = abs(z0), np.angle(z0)
disk = quad(lambda t: P(r0, t - th0), np.pi, np.pi + 2 * np.arctan(3.0))[0] / (2 * np.pi)
cauchy = (np.arctan((3 - 1) / 2) - np.arctan((0 - 1) / 2)) / np.pi
assert abs(disk - cauchy) < 1e-10 and abs(cauchy - 0.397583) < 1e-6
print(f"Q4: arc prob={arc:.6f}, Cauchy identity {lhs:.6f}={rhs:.6f}, mu_H^(1+2i)[0,3]={disk:.6f}")

# ---------------------------------------------------------------- Q5 (LG 7.26): explicit family for K = closed ball
X1, X2, X3 = sp.symbols('x1 x2 x3', real=True)
rr = sp.sqrt(X1**2 + X2**2 + X3**2)
al, c, rho = sp.symbols('alpha c rho', positive=True)
u5 = al + (c - al) * rho / rr
assert sp.simplify(sum(sp.diff(u5, v, 2) for v in (X1, X2, X3))) == 0
print("Q5: alpha + (c-alpha) rho/|x| harmonic in R^3 minus 0")

# ---------------------------------------------------------------- Q6 (KS 3.8): Tychonoff-type example h = x p(t;x,0)
t, x, y, mu = sp.symbols('t x y mu', real=True)
tp = sp.symbols('t', positive=True)
p0 = sp.exp(-x**2 / (2 * tp)) / sp.sqrt(2 * sp.pi * tp)
h = x / tp * p0
assert sp.simplify(sp.diff(h, tp) - sp.diff(h, x, 2) / 2) == 0
print("Q6: h(t,x) = (x/t) p(t;x,0) solves u_t = u_xx/2")

# ---------------------------------------------------------------- Q7 (KS 7.12): BM with drift
G = sp.exp(-(y - x - mu * tp) ** 2 / (2 * tp)) / sp.sqrt(2 * sp.pi * tp)
assert sp.simplify(sp.diff(G, tp) - (sp.diff(G, x, 2) / 2 + mu * sp.diff(G, x))) == 0      # backward
assert sp.simplify(sp.diff(G, tp) - (sp.diff(G, y, 2) / 2 - mu * sp.diff(G, y))) == 0      # forward
print("Q7: drifted heat kernel satisfies backward and forward equations")

# ---------------------------------------------------------------- Q8 (OK 8.3): forward equation for OU
k, s = sp.symbols('kappa sigma', positive=True)
mt = x * sp.exp(-k * tp)
vt = s**2 / (2 * k) * (1 - sp.exp(-2 * k * tp))
pOU = sp.exp(-(y - mt) ** 2 / (2 * vt)) / sp.sqrt(2 * sp.pi * vt)
# A f = (s^2/2) f'' - k y f'  => a = s^2/2, b = -k y, A* p = (a p)'' - (b p)'
fwd = sp.diff(s**2 / 2 * pOU, y, 2) - sp.diff(-k * y * pOU, y)
assert sp.simplify(sp.diff(pOU, tp) / pOU - fwd / pOU) == 0
# adjoint identity <A phi, psi> = <phi, A* psi> for a Gaussian test pair (numerically)
phi = sp.exp(-(y - 0.3) ** 2)
psi = sp.exp(-(y + 0.2) ** 2 / 2)
Aphi = s**2 / 2 * sp.diff(phi, y, 2) - k * y * sp.diff(phi, y)
Astar = sp.diff(s**2 / 2 * psi, y, 2) - sp.diff(-k * y * psi, y)
subsn = {s: 0.7, k: 1.3}
I1 = quad(sp.lambdify(y, (Aphi * psi).subs(subsn)), -np.inf, np.inf)[0]
I2 = quad(sp.lambdify(y, (phi * Astar).subs(subsn)), -np.inf, np.inf)[0]
assert abs(I1 - I2) < 1e-10
print("Q8: OU Gaussian density solves Fokker-Planck; <A phi,psi>=<phi,A* psi> =", round(I1, 8))

# ---------------------------------------------------------------- Q9 (original): E_x exp(-1/2 int W^2) closed form
v9 = sp.cosh(tp) ** sp.Rational(-1, 2) * sp.exp(-x**2 * sp.tanh(tp) / 2)
assert sp.simplify((sp.diff(v9, tp) - sp.diff(v9, x, 2) / 2 + x**2 / 2 * v9) / v9) == 0
B = sp.Function('B')
assert sp.simplify(sp.diff(sp.tanh(tp), tp) - (1 - sp.tanh(tp) ** 2)) == 0
u11 = np.cosh(1.0) ** -0.5 * np.exp(-np.tanh(1.0) / 2)
assert abs(u11 - 0.550082) < 1e-6
lam = sp.symbols('lambda', positive=True)
LT = sp.cosh(sp.sqrt(2 * lam)) ** sp.Rational(-1, 2)
ser = sp.series(LT, lam, 0, 3).removeO()
assert sp.simplify(ser - (1 - lam / 2 + sp.Rational(7, 24) * lam**2)) == 0
mean1, m2 = sp.Rational(1, 2), 2 * sp.Rational(7, 24)
assert m2 - mean1**2 == sp.Rational(1, 3)
tt = 40.0
assert abs(-np.log(np.cosh(tt) ** -0.5 * np.exp(-np.tanh(tt) / 2)) / tt - 0.5) < 0.03
# ground state: H psi = 1/2 psi for H = -1/2 d^2/dx^2 + x^2/2, psi = e^{-x^2/2};  c1 psi1 = sqrt2 e^{-x^2/2}
psi0 = sp.exp(-x**2 / 2)
assert sp.simplify(-sp.diff(psi0, x, 2) / 2 + x**2 / 2 * psi0 - psi0 / 2) == 0
assert abs(np.cosh(30.0) ** -0.5 * np.exp(15.0) - np.sqrt(2)) < 1e-9
# Monte Carlo at (t, x) = (1, 1): trapezoid rule on n steps, exact Gaussian increments
N, n = 200000, 400
dt = 1.0 / n
acc = np.zeros(N)
Wp = np.ones(N)
for _ in range(n):
    Wn = Wp + np.sqrt(dt) * rng.standard_normal(N)
    acc += dt * (Wp**2 + Wn**2) / 2.0
    Wp = Wn
est = np.exp(-0.5 * acc)
mc, mcse = est.mean(), est.std() / np.sqrt(N)
assert abs(mc - u11) < 4 * mcse + 2e-3, (mc, mcse, u11)
print(f"Q9: u(1,1)={u11:.6f}, MC={mc:.5f}+-{mcse:.5f}; Cameron-Martin mean 1/2, var 1/3")

# ---------------------------------------------------------------- Q10 (Steele 15.3): occupation of [a,b]
def z0(a, b, al, lm):
    g, d, L = np.sqrt(2 * al), np.sqrt(2 * (al + lm)), b - a
    cc = lm / (al * (al + lm))
    ch, sh = np.cosh(d * L), np.sinh(d * L)
    Pp = cc * d * (g * (1 - ch) - d * sh) / (2 * g * d * ch + (d * d + g * g) * sh)
    return 1 / al + Pp * np.exp(-g * a)

def z0_linear(a, b, al, lm):
    g, d = np.sqrt(2 * al), np.sqrt(2 * (al + lm))
    M = np.array([[np.exp(g * a), -np.exp(d * a), -np.exp(-d * a), 0],
                  [g * np.exp(g * a), -d * np.exp(d * a), d * np.exp(-d * a), 0],
                  [0, np.exp(d * b), np.exp(-d * b), -np.exp(-g * b)],
                  [0, d * np.exp(d * b), -d * np.exp(-d * b), g * np.exp(-g * b)]])
    rhs = np.array([1 / (al + lm) - 1 / al, 0, 1 / al - 1 / (al + lm), 0])
    return 1 / al + np.linalg.solve(M, rhs)[0]

a10, b10, al10, lm10 = 0.5, 1.5, 1.0, 2.0
Z = z0(a10, b10, al10, lm10)
assert abs(Z - z0_linear(a10, b10, al10, lm10)) < 1e-12 and abs(Z - 0.805088) < 1e-6
for (aa, bb, A_, L_) in [(0.2, 0.7, 0.5, 3.0), (1.0, 4.0, 2.0, 0.3)]:
    assert abs(z0(aa, bb, A_, L_) - z0_linear(aa, bb, A_, L_)) < 1e-12
assert abs(z0(0.0, 40.0, 1.0, 2.0) - 1 / np.sqrt(3.0)) < 1e-12          # part (c): 1/sqrt(alpha(alpha+lambda))
# Monte Carlo of z(0) = (1/alpha) E exp(-lambda T_{e}), e ~ Exp(alpha) independent
N, dt = 20000, 1e-3
e = rng.exponential(1 / al10, N)
Wc, T = np.zeros(N), np.zeros(N)
tcur = 0.0
alive = e > 0
while alive.any():
    inside = (Wc >= a10) & (Wc <= b10)
    step = np.minimum(dt, np.maximum(e - tcur, 0.0))
    T += step * inside
    Wc += np.sqrt(dt) * rng.standard_normal(N)
    tcur += dt
    alive = e > tcur
zmc = np.exp(-lm10 * T) / al10
assert abs(zmc.mean() - Z) < 4 * zmc.std() / np.sqrt(N) + 5e-3, (zmc.mean(), Z)
# part (d): Laplace transform of E T_t
LTET = lambda al: (np.exp(-np.sqrt(2 * al) * a10) - np.exp(-np.sqrt(2 * al) * b10)) / (2 * al**2)
hh = 1e-6
assert abs(-(z0(a10, b10, 1.0, hh) - z0(a10, b10, 1.0, 0.0 + 1e-12)) / hh - LTET(1.0)) < 1e-5
ET = lambda tt: dblquad(lambda s_, y_: np.exp(-y_**2 / (2 * s_)) / np.sqrt(2 * np.pi * s_), a10, b10, 0, tt)[0]
lt_num = quad(lambda tt: np.exp(-1.0 * tt) * ET(tt), 0, 40, limit=100)[0]
assert abs(lt_num - LTET(1.0)) < 1e-6
ET1 = ET(1.0)
ratio = ET(1e6) / ((b10 - a10) * np.sqrt(2 * 1e6 / np.pi))
assert abs(ratio - 1) < 2e-3
print(f"Q10: z(0)={Z:.6f} (MC {zmc.mean():.4f}), LT[E T](1)={LTET(1.0):.6f}, E T_1={ET1:.6f}, E T_t/((b-a)sqrt(2t/pi)) at 1e6 = {ratio:.5f}")

print("all checks passed")
