"""L02 check: reproduces every number in lista-L02-discrete-martingales (answer key).

Run: python Listas/check/L02-check.py   (deterministic: exact enumeration/linear algebra + seeded simulation; asserts only).
"""
import itertools
import numpy as np
from scipy.stats import binom, norm

rng = np.random.default_rng(20261212)

# Q3: doubling strategy, E X_n = 0 exactly (enumeration) and X_n = W_n - (2^{L_n} - 1)
for n in range(1, 13):
    tot = 0.0
    for xi in itertools.product((-1, 1), repeat=n):
        X, L, W = 0, 0, 0
        for e in xi:
            X += 2**L * e
            L, W = (0, W + 1) if e == 1 else (L + 1, W)
        assert X == W - (2**L - 1)
        tot += X
    assert tot == 0

# Q4: gambler's ruin duration, x = 3, b = 5
def duration(x, b, p):
    N = x + b; q = 1 - p
    A = np.eye(N + 1); y = np.zeros(N + 1)
    for i in range(1, N):
        A[i, i + 1] -= p; A[i, i - 1] -= q; y[i] = 1
    return np.linalg.solve(A, y)[x]
x, b = 3, 5
assert abs(duration(x, b, 0.5) - x * b) < 1e-9
p = 0.45; q = 1 - p; r = q / p
u = (r**(b + x) - r**x) / (r**(b + x) - 1)
Et = ((x + b) * (1 - u) - x) / (p - q)
assert abs(u - 0.79250) < 5e-6 and abs(Et - 13.3999) < 5e-5
assert abs(Et - duration(x, b, p)) < 1e-9
assert abs(Et - (x / (q - p) - (x + b) / (q - p) * (1 - r**x) / (1 - r**(x + b)))) < 1e-9

# Q5: Polya urn b = r = c = 1, n = 2000 draws: E X_n = 1/2, E X_n^2 -> 1/3 (uniform limit)
P, n = 200_000, 2000
black = np.ones(P)
for k in range(n):
    black += rng.random(P) < black / (2 + k)
X = black / (2 + n)
se1 = X.std() / np.sqrt(P); se2 = (X**2).std() / np.sqrt(P)
assert abs(X.mean() - 0.5) < 3 * se1
exact2 = (2 * n + 3) / (6 * (n + 2))    # E X_n^2 for finite n (black count uniform on {1..n+1}) ~ 1/3
assert abs(exact2 - np.mean([(k / (n + 2))**2 for k in range(1, n + 2)])) < 1e-12
assert abs((X**2).mean() - exact2) < 3 * se2 and abs(exact2 - 1 / 3) < 2e-4

# Q6: product martingale with Y in {1/2, 3/2}
mu = 0.5 * (np.log(0.5) + np.log(1.5))
assert abs(mu - (-0.143841)) < 5e-7
assert abs(0.5 * (np.sqrt(0.5) + np.sqrt(1.5)) - 0.965926) < 5e-7

# Q8: Lundberg bound, normal claims
c, m, s, x0 = 1.2, 1.0, 1.0, 2.0
R = 2 * (c - m) / s**2
assert abs(R - 0.4) < 1e-12 and abs(np.exp(-R * x0) - 0.44933) < 5e-6
assert abs(np.exp(-R * c) * np.exp(R * m + R**2 * s**2 / 2) - 1) < 1e-12        # adjustment equation
assert abs(s**2 * np.log(100) / (2 * (c - m)) - 11.5129) < 5e-5
P, H = 200_000, 2000
U = np.full(P, x0); ruined = np.zeros(P, bool)
for k in range(H):
    U += c - rng.normal(m, s, P)
    ruined |= U < 0
freq = ruined.mean()
assert freq < np.exp(-R * x0), freq

# Q10: Azuma vs exact for |S_100| >= 30
az = 2 * np.exp(-30**2 / 200)
ex = 2 * binom.sf(64, 100, 0.5)
assert abs(az - 0.022218) < 5e-7 and abs(ex - 0.0035176) < 5e-8 and ex <= az
assert abs(2 * norm.sf(3) - 0.0027) < 5e-5

# Q11: U-statistic m = 2, phi = (x1-x2)^2/2 equals the unbiased sample variance
z = rng.normal(size=40)
U2 = np.mean([(a - b_)**2 / 2 for a, b_ in itertools.combinations(z, 2)])
assert abs(U2 - z.var(ddof=1)) < 1e-12

print("L02 checks passed (ruin frequency %.4f < bound 0.44933)" % freq)
