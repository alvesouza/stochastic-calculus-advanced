# Lab 02 - Discrete martingales: convergence, Doob's inequality, optional stopping, Azuma

> **Unit** - [rules/02_discrete-martingales.md](../../rules/02_discrete-martingales.md) · deck `Aula/class-02/class-02-discrete-martingales.pdf`
> **Language** - Python · **Model course** - Karatzas G4153, L6–L13 (martingales, optional sampling, upcrossings, Burkholder–Gundy, Davis); Princeton MAT 486, Sep 18 (Azuma–Hoeffding)

## Goal
See the four main discrete-time theorems act on simulated martingales: a.s. convergence (Pólya urn), Doob's $L^2$ maximal inequality, optional stopping (and how it fails for unbounded stopping times), and the Azuma–Hoeffding tail bound.

## Setup
- Notebook `Labs/lab-02-discrete-martingales/lab-02-discrete-martingales.ipynb`.
- Seeded `numpy.random.default_rng(seed)`; vectorise over paths, loop over time.

## Tasks
1. **Pólya urn.** Start with 1 red and 1 black ball; at each draw return the ball plus one of the same colour. The fraction $M_k=R_k/(k+2)$ is a martingale bounded in $[0,1]$, so it converges a.s. and in $L^1$. Exact fact to use as a sanity check: after $n$ draws the red count $R_n$ is uniform on $\{1,\dots,n+1\}$, so $M_\infty\sim\mathrm{Beta}(1,1)=\mathrm{Unif}[0,1]$. Simulate $10^5$ urns for $n=10^4$ draws (the lattice spacing $1/(n+2)\approx10^{-4}$ stays well below the KS resolution $\approx1/\sqrt{10^5}$). KS-test $M_n$ against $\mathrm{Unif}[0,1]$; also chi-square-test $R_n$ against the discrete uniform law.
2. **Doob's $L^2$ inequality** $\mathbb E[\max_{k\le n}M_k^2]\le4\,\mathbb E[M_n^2]$ for five martingales, $n=200$, $10^5$ paths: (i) simple random walk; (ii) Gaussian walk; (iii) $\sum_k\xi_kH_k$ with $H_k=\operatorname{sgn}(S_{k-1})$ (a martingale transform); (iv) the urn fraction minus $\tfrac12$; (v) the exponential martingale $e^{\theta S_k-k\log\cosh\theta}-1$, $\theta=0.3$. Report the ratio $\mathbb E[\max M^2]/\mathbb E[M_n^2]$ with a delta-method SE.
3. **Doubling strategy.** Fair $\pm1$ coin, stake doubled after each loss, stop at the first win: $\tau<\infty$ a.s. and $M_\tau=1$, so $\mathbb E M_\tau=1\ne0=M_0$. Show $\mathbb E[M_{\tau\wedge N}]=0$ for $N\in\{5,10,20,40\}$, and plot the distribution of $M_{\tau\wedge N}$ (mass $-(2^N-1)$ with probability $2^{-N}$). Explain which hypothesis of the optional stopping theorem fails (no UI of $M^\tau$).
4. **Azuma–Hoeffding.** For a martingale with $|M_k-M_{k-1}|\le c_k$, $\mathbb P(M_n-M_0\ge x)\le\exp\bigl(-x^2/(2\sum c_k^2)\bigr)$. Use the transform in 2(iii) and a bounded-increment urn-type martingale; compare empirical tails with the bound on 50 thresholds.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| (a) urn limit | KS test of $M_n$ vs Unif$[0,1]$: $p>0.01$ with $10^5$ urns, $n=10^4$ | seed, $n$ |
| (b) Doob $L^2$ | for all 5 martingales, ratio $\le4$ + 3 SE (zero violations beyond 3 SE) | paths, $n$ |
| (c) optional stopping | $\lvert\widehat{\mathbb E}[M_{\tau\wedge N}]\rvert\le3$ SE for every $N$, while $M_\tau\equiv1$ | seed, $N$ |
| (d) Azuma | empirical tail $\le$ bound at all 50 thresholds (tail estimates within 3 SE of the bound count as passing) | paths |

## Deliverable
Notebook with the urn histogram and KS/chi-square results, the Doob ratio table, the doubling-strategy table and plot, and the Azuma tail plot (log scale).

## Readings
P: RE 10.4–10.15 (PDF pp. 365–427). S: CI V.1–V.4; SMIM Ch. 23–25; LG App. A2 (PDF p. 274); ST Ch. 2, 4.1–4.3; KL 7.1–7.4.
