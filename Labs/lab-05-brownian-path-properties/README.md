# Lab 05 - Quadratic variation, first passage under discrete monitoring, LIL

> **Unit** - [rules/05_brownian-path-properties.md](../../rules/05_brownian-path-properties.md) · deck `Aula/class-05/class-05-brownian-path-properties.pdf`
> **Language** - Python · **Model course** - CMU 21-880 (Iyer 2013) L14–L16; Karatzas G4153 L26 (LIL, reflection)

## Goal
Measure three path properties: the dyadic quadratic variation and its fluctuation, the bias of first-passage probabilities computed from discretely observed paths (and two ways to remove it), and the law of the iterated logarithm as an exhibit.

## Setup
- Notebook `Labs/lab-05-brownian-path-properties/lab-05-brownian-path-properties.ipynb`.
- Seeded `numpy.random.default_rng(seed)`; `scipy.stats.norm`; `mpmath` for $\zeta(\tfrac12)$.

## Reference value (cited and computed before use)
The **Broadie–Glasserman–Kou (BGK) continuity correction**: M. Broadie, P. Glasserman, S. Kou, "A continuity correction for discrete barrier options", *Mathematical Finance* 7(4), 325–349 (1997) (record: <https://ideas.repec.org/a/bla/mathfi/v7y1997i4p325-349.html>). For a barrier monitored every $\Delta$,
$$
\mathbb P\Bigl(\max_{k\Delta\le T}W_{k\Delta}\ge a\Bigr)\approx\mathbb P\Bigl(\max_{t\le T}W_t\ge a+\beta\sqrt\Delta\Bigr)=2\Bigl(1-\Phi\bigl(\tfrac{a+\beta\sqrt\Delta}{\sqrt T}\bigr)\Bigr),\qquad
\beta=-\frac{\zeta(1/2)}{\sqrt{2\pi}}\approx0.582597,
$$
with $\zeta(\tfrac12)=-1.4603545\ldots$. The constant is **not** in Glasserman's book (a text search of GL finds no BGK constant); GL 6.4 "Extremes and Barrier Crossings: Brownian Interpolation" is the reference for the Brownian-bridge correction of task 4. Parent check (a = 1, T = 1, 10^6 paths): n = 8: discrete 0.2348, shifted 0.2278, continuous 0.3173 (residual 8.5% of the uncorrected bias); n = 64: 0.2841, 0.2833, 0.3173 (2.3%). Hence $n\ge16$ below.

## Tasks
0. **Constant.** `beta = -mpmath.zeta(0.5)/mpmath.sqrt(2*mpmath.pi)`; assert $|\beta-0.582597|<10^{-6}$.
1. **Dyadic QV.** On $[0,t]$, $t=1$, with $n=2^m$ steps, $Q_n=\sum(\Delta W)^2$ has $\mathbb E Q_n=t$ and $\operatorname{Var}Q_n=2t^2/n$. For $m=4,\dots,14$ and $10^4$ paths, estimate $\operatorname{Var}Q_n$ and fit its log-log slope in $n$. Also show one path's $Q_{2^m}\to1$ and its $\sum|\Delta W|\to\infty$ (unbounded variation).
2. **Discrete first passage.** $a=1$, $T=1$, $n\in\{16,32,64,128,256\}$ steps, $10^6$ paths per $n$. Compute $\hat p_n=\mathbb P(\max_kW_{k/n}\ge a)$ with SE, the uncorrected bias $\hat p_n-2(1-\Phi(a))$, and the BGK-shifted value $2(1-\Phi(a+\beta/\sqrt n))$. Fit the slope of $\log|\text{uncorrected bias}|$ vs $\log\Delta$ (expect $\approx0.5$).
3. **Residual after the shift.** Report $|\hat p_n-p^{\text{BGK}}_n|/|\hat p_n-p^{\text{cont}}|$ for each $n$.
4. **Brownian-bridge crossing.** Between grid points the crossing probability given $W_{t_k}=x<a$, $W_{t_{k+1}}=y<a$ is $\exp(-2(a-x)(a-y)/\Delta)$. Use it to simulate the continuous-monitoring hitting indicator exactly from the grid (draw a uniform per step), for $n=16$; compare the law of the simulated running maximum with the exact law $\mathbb P(\max_{t\le1}W_t\le x)=2\Phi(x)-1$.
5. **LIL (exhibit, not pass/fail).** Using Brownian scaling, simulate $W$ on a geometric grid up to $t=10^8$ (independent Gaussian increments between grid points) for 20 paths and plot $W_t/\sqrt{2t\log\log t}$. Comment on the very slow approach of the $\limsup$ to 1.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| BGK constant | $\lvert\beta-0.582597\rvert<10^{-6}$ | mpmath |
| (a) QV fluctuation | slope of $\log\widehat{\operatorname{Var}}Q_n$ vs $\log n$ is $-1\pm0.05$ | paths, $m$ range |
| (b1) discretisation bias | slope of $\log\lvert\hat p_n-p^{\text{cont}}\rvert$ vs $\log\Delta$ is $0.5\pm0.1$ | $n$ range, $10^6$ paths |
| (b2) BGK shift | residual error $<10\%$ of the uncorrected bias at every $n\in\{16,\dots,256\}$ | $a$, $T$ |
| (b3) bridge correction | KS test of the bridge-corrected maximum vs $2\Phi(x)-1$: $p>0.01$ ($10^5$ paths) | seed |
| (c) LIL | exhibit only | — |

## Deliverable
Notebook with the QV slope, the bias table (discrete, continuous, BGK-shifted, bridge-corrected, SEs), the two log-log plots, and the LIL figure.

## Readings
P: KS 2.5–2.9 (PDF pp. 94–150). S: LG 2.3–2.4 (PDF pp. 42–53); SP Ch. 6, 9–11 (+ SPS); ST Ch. 5; KL 3.3–3.10; CI VIII.2–VIII.4, VIII.7; GL 6.4 (bridge correction); free: Mörters–Peres Ch. 1–2. BGK constant: Broadie–Glasserman–Kou (1997), cited above.
