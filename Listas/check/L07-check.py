"""L07 check: reproduces every number in lista-L07-stochastic-integration (answer key).

Run: python Listas/check/L07-check.py   (deterministic: exact computation, quadrature, seeded simulation; asserts only).
"""
import numpy as np
from scipy.integrate import quad

rng = np.random.default_rng(20261212)

def bm(P, n, t=1.0):
    """P Brownian paths on a uniform grid of n steps on [0, t]; returns (grid, increments, values incl. 0)."""
    dW = rng.standard_normal((P, n)) * np.sqrt(t / n)
    W = np.concatenate([np.zeros((P, 1)), np.cumsum(dW, axis=1)], axis=1)
    return np.linspace(0, t, n + 1), dW, W

# Q1: sum s_j dB_j vs t B_t - sum B_{j+1} ds (exact identity) and variance t^3/3 of t B_t - int B ds
s, dW, W = bm(20_000, 400)
left = (s[:-1] * dW).sum(axis=1)
assert np.allclose(left, 1.0 * W[:, -1] - (W[:, 1:] * np.diff(s)).sum(axis=1), atol=1e-12)
v = left.var()
assert abs(v - 1 / 3) < 3 * np.sqrt(2 / 20_000) * (1 / 3) + 2e-3

# Q4: L2 error of sum B_j^2 dB_j - (B^3/3 - sum B_j ds) shrinks like the mesh
errs = []
for n in (50, 200, 800):
    s, dW, W = bm(20_000, n)
    Bj = W[:, :-1]
    e = (Bj**2 * dW).sum(1) - (W[:, -1]**3 / 3 - (Bj / n).sum(1))
    errs.append(np.mean(e**2))
assert errs[0] > 3 * errs[1] > 9 * errs[2]

# Q5: exact identity S_eps = W_t^2/2 + (eps - 1/2) Q, and L2 error |eps-1/2| t sqrt(2/m)
s, dW, W = bm(40_000, 100)
Q = (dW**2).sum(1)
for eps in (0.0, 0.5, 1.0, 0.3):
    S = (((1 - eps) * W[:, :-1] + eps * W[:, 1:]) * dW).sum(1)
    assert np.allclose(S, W[:, -1]**2 / 2 + (eps - 0.5) * Q, atol=1e-10)
    err = np.sqrt(np.mean((S - (W[:, -1]**2 / 2 + (eps - 0.5)))**2))
    assert abs(err - abs(eps - 0.5) * np.sqrt(2 / 100)) < 0.03 * abs(eps - 0.5) * np.sqrt(2 / 100) + 1e-12

# Q6: true midpoint sum, L2 error to B_T^2/2 equals T sqrt(3/(4m))
m, P = 100, 40_000
dW2 = rng.standard_normal((P, 2 * m)) * np.sqrt(1 / (2 * m))
W2 = np.concatenate([np.zeros((P, 1)), np.cumsum(dW2, axis=1)], axis=1)
Bstar, Bl, Br = W2[:, 1::2], W2[:, 0:-1:2], W2[:, 2::2]
mid = (Bstar * (Br - Bl)).sum(1)
U, V = Bstar - Bl, Br - Bstar
assert np.allclose(mid - W2[:, -1]**2 / 2, 0.5 * (U**2 - V**2).sum(1), atol=1e-10)      # exact identity
err = np.sqrt(np.mean((mid - W2[:, -1]**2 / 2)**2))
assert abs(err - 1 / (2 * np.sqrt(m))) < 0.03 / (2 * np.sqrt(m))                        # T/(2 sqrt m)

# Q9: E e^{2 W_s^2} = (1-4s)^{-1/2}; E X_t^2 = (1 - sqrt(1-4t))/2
for s_ in (0.05, 0.1, 0.2):
    val = quad(lambda z: np.exp((2 * s_ - 0.5) * z * z) / np.sqrt(2 * np.pi), -np.inf, np.inf)[0]   # one exponent: no overflow
    assert abs(val - 1 / np.sqrt(1 - 4 * s_)) < 1e-8
assert abs(quad(lambda u: 1 / np.sqrt(1 - 4 * u), 0, 0.25)[0] - 0.5) < 1e-7
t = 0.1
EX2 = (1 - np.sqrt(1 - 4 * t)) / 2
assert abs(EX2 - 0.112702) < 5e-7
s, dW, W = bm(200_000, 400, t)
X = (np.exp(W[:, :-1]**2) * dW).sum(1)
se = (X**2).std() / np.sqrt(X.size)
assert abs(np.mean(X**2) - EX2) < 3 * se + 1e-3, (np.mean(X**2), EX2, se)   # 1e-3: left-point discretisation bias

# Q10 (c): L2 error of the left sum for int W dW on [0,1], n = 100
s, dW, W = bm(40_000, 100)
e = (W[:, :-1] * dW).sum(1) - (W[:, -1]**2 - 1) / 2
assert abs(1 / np.sqrt(200) - 0.070711) < 5e-7
assert abs(np.sqrt(np.mean(e**2)) - 1 / np.sqrt(200)) < 0.03 / np.sqrt(200)

print("L07 checks passed (E X_0.1^2 sim %.5f vs %.6f)" % (np.mean(X**2), EX2))
