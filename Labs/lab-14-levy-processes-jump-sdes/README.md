# Lab 14 - Lévy processes: subordination, small-jump approximation, Euler with jumps

> **Unit** - [rules/14_levy-processes-jump-sdes.md](../../rules/14_levy-processes-jump-sdes.md) · deck `Aula/class-14/class-14-levy-processes-jump-sdes.pdf`
> **Language** - Python · **Model course** - Karatzas G7260, "Special Topics: Lévy processes" (topic only); no verified Ivy weekly lecture: the unit is book-driven (AP, CI)

## Goal
Check the Lévy–Khintchine exponent against exact simulations by subordination, measure what the Asmussen–Rosiński Gaussian replacement of small jumps buys over simply dropping them, and measure the weak order of an Euler scheme for an SDE driven by Brownian motion and a compound Poisson process.

## Setup
- Notebook `Labs/lab-14-levy-processes-jump-sdes/lab-14-levy-processes-jump-sdes.ipynb`.
- Seeded `numpy.random.default_rng(seed)`; `scipy.stats` (gamma, invgauss), `scipy.integrate.quad`, `scipy.special.gamma`.

## Tasks
1. **(a) Variance gamma.** $G_t\sim\mathrm{Gamma}(\text{shape }t/\nu,\text{ scale }\nu)$, $X_t=\theta G_t+\sigma W_{G_t}$. Exponent: $\mathbb E e^{iuX_t}=(1-iu\theta\nu+\tfrac12\sigma^2\nu u^2)^{-t/\nu}$. Parameters $\sigma=0.2$, $\nu=0.3$, $\theta=-0.1$, $t=1$; $10^6$ exact draws.
2. **(a) NIG.** $\gamma=\sqrt{\alpha^2-\beta^2}$; $T_t$ inverse Gaussian with mean $\delta t/\gamma$ and shape $\delta^2t^2$; $X_t=\mu t+\beta T_t+W_{T_t}$. Exponent: $\mathbb E e^{iuX_t}=\exp\bigl(t\,[iu\mu+\delta(\gamma-\sqrt{\alpha^2-(\beta+iu)^2})]\bigr)$. Parameters $\alpha=15$, $\beta=-3$, $\delta=0.5$, $\mu=0$. For both laws compare the empirical CF (real and imaginary parts, each with its SE from the sample variance of $\cos uX$, $\sin uX$) with the exponent at 20 values $u\in(0,20]$.
3. **(b) Small jumps of a symmetric CGMY process.** Lévy density $\nu(dx)=C\frac{e^{-M|x|}}{|x|^{1+Y}}dx$ with $C=1$, $M=G=5$, $Y=1.2$ (infinite variation; symmetric, so compensated and centred), $t=1$. Reference law by Gil-Pelaez inversion of $\varphi(u)=\exp\bigl(tC\Gamma(-Y)[(M-iu)^Y+(M+iu)^Y-2M^Y]\bigr)$. Approximations for $\varepsilon\in\{0.1,0.05,0.02,0.01\}$: jumps with $|x|\ge\varepsilon$ as a compound Poisson process (rate $\nu(\{|x|\ge\varepsilon\})$, sizes by numerical inverse CDF), and the jumps below $\varepsilon$ either dropped or replaced by $N(0,\sigma^2(\varepsilon)t)$, $\sigma^2(\varepsilon)=\int_{|x|<\varepsilon}x^2\nu(dx)$. $10^5$ draws each; KS distance to the reference CDF.
4. **(c) Euler with jumps.** $dX_t=X_{t-}(\mu\,dt+\sigma\,dW_t+dJ_t)$, $J_t=\sum_{i\le N_t}(e^{Y_i}-1)$, $N$ Poisson($\lambda$), $Y_i\sim N(m,s^2)$; $\kappa=\mathbb E[e^{Y}-1]=e^{m+s^2/2}-1$. Exact mean $\mathbb E X_T=X_0e^{(\mu+\lambda\kappa)T}$. Euler: $X_{k+1}=X_k(1+\mu h+\sigma\Delta W_k+\Delta J_k)$, whose mean is exactly $X_0(1+(\mu+\lambda\kappa)h)^n$. Parameters $\mu=0.05$, $\sigma=0.2$, $\lambda=1$, $m=-0.1$, $s=0.15$, $T=1$, $n=2,\dots,64$. Confirm the scheme's mean by MC ($10^5$ paths, within 3 SE) and fit the weak order from the exact means; repeat for $f(x)=x^2$ by MC with enough paths that errors exceed 3 SE.
5. **Itô's formula with jumps.** On one Euler path at fine $h$, check $\log X_T=\log X_0+\int(\mu-\tfrac12\sigma^2)dt+\sigma W_T+\sum\log(1+\Delta J)$ to discretisation accuracy.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| (a) VG, NIG | empirical CF within 3 SE of the exponent at 20 values of $u$ (both parts; at most 2 of 80 comparisons outside) | $10^6$ draws |
| (b) Asmussen–Rosiński | at every $\varepsilon$, KS distance with Gaussian replacement $<$ KS distance with small jumps dropped | $10^5$ draws, $\varepsilon$ |
| (c) weak order | fitted order $1\pm0.15$; MC mean of the scheme within 3 SE of its exact mean | $n$ range |

## Deliverable
Notebook with the CF comparison plots, the KS-distance table for (b), and the weak-error plot.

## Readings
P: AP 1.2–1.4, 2.1–2.6, 4.1–4.4, 5.1–5.2, 6.2 (book pp.; PDF = book + 24). S: CI VI.1–VI.5, VII.1–VII.7; KL 8.8–8.14, 9.1–9.7, 10.5; KS 6.2.B–C (Poisson random measures, subordinators); AP 3.3 (generators); CON Ch. 5 (Poisson process problems).
