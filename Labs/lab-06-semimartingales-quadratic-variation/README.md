# Lab 06 - A strict local martingale: the inverse 3-d Bessel process

> **Unit** - [rules/06_semimartingales-quadratic-variation.md](../../rules/06_semimartingales-quadratic-variation.md) · deck `Aula/class-06/class-06-semimartingales-quadratic-variation.pdf`
> **Language** - Python · **Model course** - CMU 21-880 (Iyer 2013) L5 (local martingales, completeness of $\mathcal M_2^c$, QV); Karatzas G4153 L19–L21; MIT 18.676 (Le Gall Ch. 4)

## Goal
$X_t=1/|B_t|$, $B$ a 3-d Brownian motion started at $x\ne0$, is a continuous local martingale ($1/|y|$ is harmonic on $\mathbb R^3\setminus\{0\}$, and $B$ never hits 0) that is **not** a martingale: its mean strictly decreases. Derive the mean in closed form, confirm it by simulation, and check the bracket $\langle X\rangle_t=\int_0^tX_s^4\,ds$.

## Setup
- Notebook `Labs/lab-06-semimartingales-quadratic-variation/lab-06-semimartingales-quadratic-variation.ipynb`.
- $x=(1,0,0)$, so $a=|x|=1$. Seeded `numpy.random.default_rng(seed)`.

## Tasks
1. **Derive the closed form (before using it as a target).** Let $a=|x|$ and $R=|B_t-x|$, so $R\stackrel d=\sqrt t\,\chi_3$ with density $f_R(\rho)=\sqrt{2/\pi}\,t^{-3/2}\rho^2e^{-\rho^2/2t}$, independent of the direction of $B_t-x$, which is uniform on the sphere. By Newton's theorem, the average of $1/|y|$ over the sphere $\{|y-x|=\rho\}$ is $1/\max(a,\rho)$. Hence
   $$\mathbb E_x\Bigl[\frac1{|B_t|}\Bigr]=\frac1a\,\mathbb P(R\le a)+\mathbb E\Bigl[\frac1R;R>a\Bigr].$$
   Compute $\mathbb E[1/R;R>a]=\sqrt{2/\pi}\,t^{-3/2}\int_a^\infty\rho e^{-\rho^2/2t}d\rho=\sqrt{2/\pi}\,t^{-1/2}e^{-a^2/2t}$ and $\mathbb P(R\le a)=2\Phi(a/\sqrt t)-1-\sqrt{2/\pi}\,(a/\sqrt t)\,e^{-a^2/2t}$ (integrate by parts). The exponential terms cancel:
   $$\boxed{\ \mathbb E_x[X_t]=\frac1{|x|}\Bigl(2\Phi\bigl(|x|/\sqrt t\bigr)-1\Bigr)\ }<\frac1{|x|}=X_0,$$
   strictly decreasing in $t$ and $\to0$. Write the derivation in the notebook; check it symbolically or by quadrature.
2. **Finite variance.** $\mathbb E|B_t|^{-p}<\infty$ iff $p<3$ in dimension 3, so $X_t\in L^2$ and the MC SE is meaningful.
3. **Monte Carlo.** For $t\in\{0.5,1,2,5\}$ sample $B_t=x+\sqrt t\,Z$ directly ($10^6$ draws) and compare with the closed form. Parent check (10^6 samples): $t=0.5$: 0.84256 ± 0.00059 vs 0.84270; $t=1$: 0.68247 ± 0.00058 vs 0.68269; $t=2$: 0.52045 ± 0.00040 vs 0.52050; $t=5$: 0.34518 ± 0.00026 vs 0.34528.
4. **Localisation.** With $\tau_n=\inf\{t:X_t\ge n\}$ (i.e. $|B|\le1/n$), show by simulation on a fine grid that $\mathbb E[X_{t\wedge\tau_n}]\approx X_0$ for $n=2,4$ while $\mathbb E[X_t]<X_0$. Explain why $X$ is a supermartingale (positive local martingale + Fatou).
5. **Bracket.** Itô's formula on $f(y)=1/|y|$: $\nabla f=-y/|y|^3$, $\Delta f=0$, so $dX_t=-\frac{B_t\cdot dB_t}{|B_t|^3}$ and $d\langle X\rangle_t=\frac{|B_t|^2}{|B_t|^6}dt=X_t^4\,dt$. On $[0,1]$ simulate $10^3$ paths with $2^{16}$ steps; for $n=2^6,\dots,2^{14}$ compute the realised $\sum(\Delta X)^2$ on the subsampled grid and compare with $\int_0^1X^4ds$ (trapezoid on the finest grid). Fit the slope of the mean $L^1$ error vs $\log n$.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| closed form derived | derivation in the notebook; quadrature of $\int\frac{p_t(x,y)}{\lvert y\rvert}dy$ agrees to $10^{-8}$ | — |
| (a) strict local martingale | at each $t\in\{0.5,1,2,5\}$, MC mean within 1% relative **and** within 3 SE of $(1/\lvert x\rvert)(2\Phi(\lvert x\rvert/\sqrt t)-1)$; the four values strictly decrease | $10^6$ draws |
| (b) bracket | $L^1$ error of $\sum(\Delta X)^2$ vs $\int X^4ds$ has fitted slope $-0.5\pm0.1$ in $n$ | finest grid $2^{16}$, paths |

## Deliverable
Notebook with the derivation, the table of means (closed form, MC, SE), the localisation table and the bracket log-log plot.

## Readings
P: LG Ch. 4 (4.1–4.5, PDF pp. 82–108). S: KS 1.5 (PDF pp. 53–69); KU 2.1–2.2 (scan, book pp. 43–56); KL 7.5–7.6, 8.1, 8.5; ST 7.4.
