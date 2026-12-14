# Unit 05 - Markov property and Brownian sample-path properties

> **Class** - 05 (deck: Aula/class-05/class-05-brownian-path-properties.pdf; lab: Labs/lab-05-brownian-path-properties/)
> **Main book** - Karatzas–Shreve (KS) 2.5–2.9: "The Markov Property", "The Strong Markov Property and the Reflection Principle", "Brownian Filtrations", "Computations Based on Passage Times", "The Brownian Sample Paths" (PDF pp. 94–150)
> **Other refs** - Le Gall (LG) 2.3 "Properties of Brownian Sample Paths", 2.4 "The Strong Markov Property of Brownian Motion" (PDF pp. 42–53); Schilling–Partzsch (SP) Ch. 6, 9–11 (+ SPS solution manual); Steele (ST) Ch. 5; Klebaner (KL) 3.3–3.10; Çinlar (CI) VIII.2–VIII.4, VIII.7; Glasserman (GL) 6.4 "Extremes and Barrier Crossings: Brownian Interpolation"; free: Mörters–Peres Ch. 1–2 <https://www.mi.uni-koeln.de/~moerters/book/book.pdf>
> **Model course** - CMU 21-880 (Iyer, Fall 2013) L14–L16 (Markov/strong Markov, reflection, passage times, 0-1 laws, zero set, running max, LIL); Columbia Math G4153 (Karatzas) L26 (LIL, reflection)

---
## Learning goals
- State and prove the (simple and strong) Markov property of BM and the Blumenthal 0-1 law.
- Derive the reflection principle, the joint law of $(W_t,M_t)$ and the laws of passage times.
- Prove nowhere differentiability, the a.s. dyadic quadratic variation, and know the LIL and Lévy's modulus.
- Separate "quadratic variation along refining partitions" from "unbounded 2-variation over all partitions".

## Key concepts

**Markov property (KS 2.5).** For $s\ge0$, $\widetilde W_t=W_{s+t}-W_s$ is a BM independent of $\mathcal F_s^+$
(hence of $\mathcal F_{s}$). Equivalently, for bounded measurable $\Phi$ on path space, $\mathbb E_x[\Phi(W_{s+\cdot})\mid\mathcal F_s^+]=\mathbb E_{W_s}[\Phi]$.

**Blumenthal 0-1 law.** $\mathcal F_{0+}$ is trivial under $\mathbb P_0$. Consequences: $\tau_{(0,\infty)}=\inf\{t>0:W_t>0\}=0$ a.s.;
BM visits both half-lines in every $[0,\epsilon]$; the zero set accumulates at $0$. Time inversion turns this into
behaviour at $\infty$ ($\limsup W_t/\sqrt t=+\infty$).

**Strong Markov property (KS 2.6; LG 2.4).** For a stopping time $\tau$ with $\mathbb P(\tau<\infty)>0$, conditionally on
$\{\tau<\infty\}$, $W^{(\tau)}_t=W_{\tau+t}-W_\tau$ is a BM independent of $\mathcal F_\tau$. Proof: approximate $\tau$ by
$\tau_n=\lceil2^n\tau\rceil2^{-n}$ (countably many values, apply simple Markov on each), pass to the limit by path continuity.

**Reflection principle.** With $M_t=\max_{s\le t}W_s$ and $a>0$, $b\le a$:
$$\mathbb P(M_t\ge a,\ W_t\le b)=\mathbb P(W_t\ge2a-b),\qquad M_t\overset d=|W_t|,\qquad
f_{(M_t,W_t)}(a,b)=\frac{2(2a-b)}{\sqrt{2\pi t^3}}e^{-(2a-b)^2/2t}\ (a\ge0,\ b\le a).$$
**Passage times:** $\tau_a=\inf\{t:W_t=a\}$ has $\mathbb P(\tau_a\le t)=2(1-\Phi(a/\sqrt t))$, density
$\frac{a}{\sqrt{2\pi t^3}}e^{-a^2/2t}$ (Lévy, stable-$\tfrac12$), $\mathbb E\tau_a=\infty$, Laplace transform
$\mathbb E e^{-\lambda\tau_a}=e^{-a\sqrt{2\lambda}}$. $(\tau_a)_{a\ge0}$ is a subordinator (Unit 14). Exit from $(-a,b)$:
$\mathbb P(\tau_b<\tau_{-a})=a/(a+b)$, $\mathbb E\tau=ab$ (optional stopping on $W$ and $W^2-t$).

**Zero set.** $\mathcal Z=\{t:W_t=0\}$ is a.s. closed, Lebesgue-null (Fubini), unbounded, has no isolated points
(strong Markov at $\inf\{t>s:W_t=0\}$), hence uncountable; Hausdorff dimension $\tfrac12$ (Mörters–Peres).

**Nowhere differentiability (Paley–Wiener–Zygmund; KS 2.9).** A.s., $W$ is nowhere differentiable. Proof idea: if
$W$ were differentiable at some $s\in[0,1]$ with $|W'|<M$, then for large $n$ three consecutive increments of
length $1/n$ near $s$ would all be $\le 7M/n$; the probability of this for some $k\le n$ is $\le n\,(C\,M/\sqrt n)^3\to0$.

**Quadratic variation vs $p$-variation.** For partitions $\pi_n$ of $[0,t]$ with mesh $\to0$,
$\sum_{\pi_n}(\Delta W)^2\to t$ in $L^2$ ($\mathrm{Var}=2\sum(\Delta t_i)^2\le2t\|\pi_n\|$), and a.s. if
$\sum_n\|\pi_n\|<\infty$ (Borel–Cantelli) — e.g. dyadic partitions. But $\sup_\pi\sum(\Delta W)^2=\infty$ a.s.: the
2-variation over *all* partitions is infinite; $p$-variation is finite iff $p>2$ (rough paths, Unit 15b). Total
variation is infinite on every interval.

**LIL and modulus.** Khinchin: $\limsup_{t\to\infty}W_t/\sqrt{2t\log\log t}=1$ a.s. (also at $0$:
$\limsup_{t\downarrow0}W_t/\sqrt{2t\log\log(1/t)}=1$). Lévy's modulus: $\limsup_{\delta\downarrow0}\sup_{|t-s|\le\delta,\,s,t\le1}\frac{|W_t-W_s|}{\sqrt{2\delta\log(1/\delta)}}=1$ a.s.
So paths are $\gamma$-Hölder for $\gamma<\tfrac12$, not for $\gamma=\tfrac12$; at a typical point the LIL scale applies, at exceptional points the modulus scale.

**Discrete monitoring and the continuity correction.** On a grid of step $\Delta$, $\mathbb P(\max_kW_{k\Delta}\ge a)<\mathbb P(M_T\ge a)$
with error of order $\sqrt\Delta$. Broadie–Glasserman–Kou (Mathematical Finance 7(4), 325–349, 1997) show that shifting
the barrier, $\mathbb P(\max_kW_{k\Delta}\ge a)\approx\mathbb P(M_T\ge a+\beta\sqrt\Delta)$ with
$\beta=-\zeta(\tfrac12)/\sqrt{2\pi}\approx0.5826$ ($\zeta$ the Riemann zeta function; $\beta$ is the mean asymptotic
overshoot of a Gaussian random walk), removes the leading error. Exact alternative (GL 6.4): given the grid values, the
bridge crosses $a$ on a step from $x$ to $y$ (both $<a$) with probability $\exp(-2(a-x)(a-y)/\Delta)$.

**Proofs to write out.** Strong Markov property of BM; Paley–Wiener–Zygmund; a.s. convergence of dyadic quadratic variation.

## Common pitfalls
- Using the strong Markov property at a random time that is not a stopping time (e.g. the time of the maximum on $[0,1]$).
- Using $\mathbb P(M_t\ge a,W_t\le b)=\mathbb P(W_t\ge2a-b)$ when $b>a$: there $\{W_t>b\}\subseteq\{M_t\ge a\}$, so the answer is $\mathbb P(M_t\ge a)-\mathbb P(W_t>b)$.
- Claiming $\mathbb E\tau_a<\infty$; it is finite a.s. but has infinite mean.
- Confusing "QV along a refining sequence" with 2-variation over all partitions.
- Reading the LIL as a statement about $\max_{s\le t}$ at fixed $t$; it is about the path as $t\to\infty$.

## Code patterns

Discrete vs continuous barrier and the BGK shift.
```python
import numpy as np, mpmath
from scipy.stats import norm
beta = float(-mpmath.zeta(0.5) / mpmath.sqrt(2 * mpmath.pi))     # 0.582597...
rng, a, P = np.random.default_rng(5), 1.0, 200_000
for n in (16, 32, 64, 128, 256):
    W = np.cumsum(rng.standard_normal((P, n)) / np.sqrt(n), axis=1)   # 200k x 256 floats = 0.4 GB; chunk for more paths
    p = (W.max(axis=1) >= a).mean()
    print(n, p, 2*norm.sf(a), 2*norm.sf(a + beta/np.sqrt(n)))
```

Dyadic QV: `qv = np.sum(np.diff(W[:, ::2**(L-n)], axis=1)**2, axis=1)`; regress `log(np.var(qv))` on `log(2.0**-n)` (slope 1, since $\mathrm{Var}=2t^2/2^n$).

## Self-check questions
1. Prove the Blumenthal 0-1 law and deduce that $W$ changes sign infinitely often in $[0,\epsilon]$.
2. Derive the joint density of $(M_t,W_t)$ from the reflection principle; deduce $M_t-W_t\overset d=M_t$.
3. Compute $\mathbb E e^{-\lambda\tau_a}$ using the exponential martingale and optional stopping; justify the stopping.
4. Why is the time of the maximum of $W$ on $[0,1]$ not a stopping time, and what is its law?
5. Prove that the zero set has no isolated points.
6. Show $\sum_{k<2^n}(W_{(k+1)2^{-n}}-W_{k2^{-n}})^2\to1$ a.s. Why does the same argument fail for an arbitrary refining sequence with $\sum\|\pi_n\|=\infty$?
7. Explain why the BGK shift is $+\beta\sqrt\Delta$ (outward) for an up-barrier, and what changes for a down-barrier.
