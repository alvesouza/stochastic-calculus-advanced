"""L08 check: reproduces every number in lista-L08-ito-formula-levy-bdg (answer key).

Run: python Listas/check/L08-check.py   (deterministic: exact computation, ODE/quadrature, seeded simulation; asserts only).
"""
import math
import numpy as np
from scipy.integrate import quad, solve_ivp

rng = np.random.default_rng(20261212)

# Q1: beta_k(t) recursion reproduces (2k)! t^k / (2^k k!)
t = 1.7
beta = {0: 1.0, 1: 0.0}
for k in range(2, 13):
    beta[k] = 0.5 * k * (k - 1) * (beta[k - 2] * t / ((k - 2) // 2 + 1) if k % 2 == 0 else 0.0)
for k in range(1, 7):
    assert abs(beta[2 * k] - math.factorial(2 * k) * t**k / (2**k * math.factorial(k))) < 1e-9 * beta[2 * k]
    assert beta[2 * k - 1] == 0.0
assert abs(beta[4] - 3 * t**2) < 1e-12 and abs(beta[6] - 15 * t**3) < 1e-9

# Q3: <M>_{g(t)} = t with g(t) = log(1+2t)/2
for tt in (0.3, 1.0, 5.0):
    g = 0.5 * math.log(1 + 2 * tt)
    assert abs(quad(lambda s: math.exp(2 * s), 0, g)[0] - tt) < 1e-10

# Q4: f_1'' = 2 g f_1, f_1(0)=1, f_1'(0)=0; E exp(-int_0^{T_3} g(B)) = 1/f_1(3)
gfun = lambda x: (x - 1) * (2 - x) if 1 <= x <= 2 else 0.0
sol = solve_ivp(lambda x, y: [y[1], 2 * gfun(x) * y[0]], [0, 3], [1, 0], rtol=1e-12, atol=1e-12, max_step=1e-3)
f13 = sol.y[0, -1]
assert abs(f13 - 1.518894) < 5e-7 and abs(1 / f13 - 0.658374) < 5e-7
P, dt, H = 20_000, 5e-3, 200.0
x = np.zeros(P); I = np.zeros(P); done = np.zeros(P, bool)
gv = lambda z: np.where((z >= 1) & (z <= 2), (z - 1) * (2 - z), 0.0)
for k in range(int(H / dt)):
    idx = np.flatnonzero(~done)
    if idx.size == 0:
        break
    I[idx] += gv(x[idx]) * dt
    x[idx] += math.sqrt(dt) * rng.standard_normal(idx.size)
    done[idx[x[idx] >= 3.0]] = True
V = np.exp(-I)
upper, lower = V.mean(), (V * done).mean()          # E[V_{T∧H}] >= E V_T >= E[V_T; T <= H]
se = V.std() / math.sqrt(P)
assert lower - 3 * se - 0.01 < 1 / f13 < upper + 3 * se + 0.01, (lower, upper)   # 0.01: Euler discretisation

# Q5: E exp(-lambda sigma), sigma = first passage of W_u - u/2 to -a, a = log(1/eps): inverse Gaussian density
eps, lam = 0.5, 1.0
a = math.log(1 / eps)
dens = lambda u: a / math.sqrt(2 * math.pi * u**3) * math.exp(-(a - u / 2)**2 / (2 * u))
assert abs(quad(dens, 0, np.inf)[0] - 1) < 1e-8
val = quad(lambda u: math.exp(-lam * u) * dens(u), 0, np.inf)[0]
assert abs(val - eps**((math.sqrt(1 + 8 * lam) - 1) / 2)) < 1e-8 and abs(val - 0.5) < 1e-8

# Q6: exit time of (-1,1): E T = 1, E sqrt(T) ~ 0.8 (Davis bound only gives finiteness)
P, dt = 40_000, 4e-4
x = np.zeros(P); T = np.zeros(P); alive = np.ones(P, bool); k = 0
while alive.any():
    k += 1
    idx = np.flatnonzero(alive)
    x[idx] += math.sqrt(dt) * rng.standard_normal(idx.size)
    out = np.abs(x[idx]) >= 1
    T[idx[out]] = k * dt
    alive[idx[out]] = False
assert abs(T.mean() - 1) < 3 * T.std() / math.sqrt(P) + 0.04          # 0.04: overshoot bias of discrete monitoring
ES = np.sqrt(T).mean()
# exact: sqrt(t) = (2 sqrt(pi))^{-1} int (1 - e^{-l t}) l^{-3/2} dl and E e^{-l T} = 1/cosh(sqrt(2 l))
f = lambda l: (1 - 1 / math.cosh(math.sqrt(2 * l))) * l**-1.5
ES_exact = (quad(f, 0, 1)[0] + quad(f, 1, np.inf)[0]) / (2 * math.sqrt(math.pi))
assert abs(ES_exact - 0.930528) < 5e-7
assert abs(ES - ES_exact) < 3 * np.sqrt(T).std() / math.sqrt(P) + 0.02 and ES <= 1

# Q7: walk on spheres for the annulus r < |y| < rho, start |x| = 1
def wos(d, r, rho, n=200_000, tol=1e-7):
    X = np.zeros((n, d)); X[:, 0] = 1.0
    res = np.full(n, -1)
    act = np.arange(n)
    while act.size:
        R = np.linalg.norm(X[act], axis=1)
        dist = np.minimum(R - r, rho - R)
        hit_in, hit_out = (R - r) < tol, (rho - R) < tol
        res[act[hit_in]] = 1; res[act[hit_out & ~hit_in]] = 0
        keep = ~(hit_in | hit_out)
        act, dist = act[keep], dist[keep]
        u = rng.standard_normal((act.size, d)); u /= np.linalg.norm(u, axis=1, keepdims=True)
        X[act] += dist[:, None] * u
    return res.mean()
p2, p3 = wos(2, 0.5, 2.0), wos(3, 0.5, 2.0)
th2 = (math.log(2) - 0) / (math.log(2) - math.log(0.5)); th3 = (1 - 0.5) / (2 - 0.5)
assert abs(th2 - 0.5) < 1e-12 and abs(th3 - 1 / 3) < 1e-12
assert abs(p2 - th2) < 3 * math.sqrt(th2 * (1 - th2) / 200_000) + 1e-3
assert abs(p3 - th3) < 3 * math.sqrt(th3 * (1 - th3) / 200_000) + 1e-3
assert abs((1 - 1 / 1e9) / (2 - 1 / 1e9) - 0.5) < 1e-9            # d = 3, rho -> infinity

# Q8: Levy area, E exp(i A_1) = 1/cosh(1), E A_1^2 = 1
P, n = 100_000, 500
dt = 1.0 / n
X = np.zeros(P); Y = np.zeros(P); A = np.zeros(P)
for k in range(n):
    dX = math.sqrt(dt) * rng.standard_normal(P); dY = math.sqrt(dt) * rng.standard_normal(P)
    A += X * dY - Y * dX
    X += dX; Y += dY
c = np.cos(A)
assert abs(1 / math.cosh(1) - 0.648054) < 5e-7
assert abs(c.mean() - 1 / math.cosh(1)) < 3 * c.std() / math.sqrt(P) + 2e-3
assert abs((A**2).mean() - 1) < 3 * (A**2).std() / math.sqrt(P)

# Q9: Brownian drawdown a = 1: S_T ~ Exp(mean 1)
P, dt = 20_000, 1e-3
M = np.zeros(P); S = np.zeros(P); alive = np.ones(P, bool); ST = np.zeros(P)
while alive.any():
    idx = np.flatnonzero(alive)
    M[idx] += math.sqrt(dt) * rng.standard_normal(idx.size)
    S[idx] = np.maximum(S[idx], M[idx])
    stop = S[idx] - M[idx] >= 1.0
    ST[idx[stop]] = S[idx[stop]]
    alive[idx[stop]] = False
assert abs(ST.mean() - 1) < 3 * ST.std() / math.sqrt(P) + 0.04          # 0.04: discrete-max bias ~ 0.58 sqrt(dt)
assert abs((ST > 1).mean() - math.exp(-1)) < 0.02

# Q10: constants and E (B*_1)^4
assert abs(36 * (4 / 3)**8 - 359.594) < 5e-4 and abs((4 + 3 * math.sqrt(2))**2 - 67.9411) < 5e-5
B4, WT = [], []
for _ in range(5):                                   # 5 chunks of 20 000 paths, 1000 steps
    W = np.cumsum(rng.standard_normal((20_000, 1000)) * math.sqrt(1 / 1000), axis=1)
    B4.append(np.abs(W).max(axis=1)**4); WT.append(W[:, -1])
B4, W = np.concatenate(B4), np.concatenate(WT)[:, None]
P = B4.size
def cdf_sup(x):   # P(sup_{t<=1}|B_t| < x) = (4/pi) sum_k (-1)^k/(2k+1) exp(-(2k+1)^2 pi^2/(8 x^2))
    k = np.arange(0, 400)
    return 4 / math.pi * np.sum((-1.0)**k / (2 * k + 1) * np.exp(-(2 * k + 1)**2 * math.pi**2 / (8 * x * x)))
EB4 = quad(lambda x: 4 * x**3 * (1 - cdf_sup(x)), 1e-9, 8, limit=200)[0]
assert abs(EB4 - 5.93367) < 5e-5 and 3 <= EB4 <= (4 / 3)**4 * 3
assert abs(B4.mean() - EB4) < 3 * B4.std() / math.sqrt(P) + 0.1      # 0.1: discrete monitoring of the max
assert 1 / 67.9411 <= EB4 <= 359.594
assert abs((W[:, -1]**4).mean() - 3) < 3 * (W[:, -1]**4).std() / math.sqrt(P)
assert abs(6 * quad(lambda s: s, 0, 1)[0] - 3) < 1e-12

print("L08 checks passed (E sqrt T %.4f, WoS %.4f %.4f, Levy area %.4f, E S_T %.4f, E B*^4 %.3f)"
      % (ES, p2, p3, c.mean(), ST.mean(), B4.mean()))
