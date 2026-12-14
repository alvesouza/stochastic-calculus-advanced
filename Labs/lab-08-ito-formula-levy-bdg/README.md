# Lab 08 - BDG ratios, the Dambis–Dubins–Schwarz time change, Itô's formula pathwise

> **Unit** - [rules/08_ito-formula-levy-bdg.md](../../rules/08_ito-formula-levy-bdg.md) · deck `Aula/class-08/class-08-ito-formula-levy-bdg.pdf`
> **Language** - Python · **Model course** - Karatzas G4153 L21 (Burkholder–Gundy, time-changed BM), L23 (Lévy); CMU 21-880 (Geng 2017) §3.5 (BDG, Lévy, DDS); CMU 21-880 (Iyer 2013) L10–L11

## Goal
Put numbers on three theorems of the unit: the Burkholder–Davis–Gundy inequalities $c_p\,\mathbb E[\langle M\rangle_T^{p/2}]\le\mathbb E[\sup_{t\le T}|M_t|^p]\le C_p\,\mathbb E[\langle M\rangle_T^{p/2}]$; the DDS theorem (a continuous local martingale is a time-changed Brownian motion); and Itô's formula as a pathwise identity.

## Setup
- Notebook `Labs/lab-08-ito-formula-levy-bdg/lab-08-ito-formula-levy-bdg.ipynb`.
- Seeded `numpy.random.default_rng(seed)`; $T=1$; Euler sums on $n=2^{12}$ steps unless stated; $10^5$ paths.
- Four local martingales: (i) $M=W$; (ii) $M=\int_0^\cdot(1+\tfrac12\sin W_s)\,dW_s$; (iii) $M=W^{\tau}$, $\tau=\inf\{t:|W_t|=0.5\}$; (iv) $M=\int_0^\cdot W_s\,dW_s$. Brackets: (i) $t$; (ii) $\int(1+\tfrac12\sin W)^2ds$; (iii) $t\wedge\tau$; (iv) $\int W^2ds$.

## Tasks
1. **BDG ratios.** For each $M$ and $p\in\{0.5,1,2,4\}$ estimate $R_p=\mathbb E[\sup_{t\le T}|M_t|^p]/\mathbb E[\langle M\rangle_T^{p/2}]$ with a delta-method SE. For $p=2$ explain the bounds $1\le R_2\le4$ (lower: $\sup|M|\ge|M_T|$ and $\mathbb E M_T^2=\mathbb E\langle M\rangle_T$; upper: Doob's $L^2$ inequality). Tabulate the range of $R_p$ across the four examples for each $p$.
2. **DDS.** For $M$ of type (ii), compute $\langle M\rangle$ on the fine grid ($n=2^{14}$), define $T(u)=\inf\{t:\langle M\rangle_t>u\}$ and $B_u=M_{T(u)}$ for $u$ on a grid of step $\delta=0.0025$ in $[0,0.25]$. Since $(1+\tfrac12\sin W)^2\ge\tfrac14$, every path has $\langle M\rangle_1\ge0.25$, so $T(u)\le1$ on this range. Test the pooled normalised increments $(B_{u+\delta}-B_u)/\sqrt\delta$ for $N(0,1)$ (KS) and their lag-1 autocorrelation.
3. **Itô's formula pathwise.** For $X=W$ and $X=\int(1+\tfrac12\sin W)dW+\int W\,ds$, and $f(x)=x^3$ or $\sin x$, compute $E_n=f(X_T)-f(X_0)-\sum f'(X_{t_j})\Delta X_j-\tfrac12\sum f''(X_{t_j})\Delta\langle X\rangle_j$ on grids $n=2^6,\dots,2^{14}$ (same paths, $X$ from the finest grid). Fit the slope of $\|E_n\|_{L^2}$ vs $n$.
4. **Lévy's characterisation.** $\beta_t=\int_0^t\operatorname{sgn}(W_s)\,dW_s$ has $\langle\beta\rangle_t=t$; check $\beta_1\sim N(0,1)$ (KS) and $\operatorname{Corr}(\beta_1,W_1)\approx0$, although $\beta$ is a functional of $W$.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| (a) BDG, $p=2$ | $1-3\,\text{SE}\le R_2\le4+3\,\text{SE}$ for all four $M$ | paths, $n$ |
| (a) BDG, $p=4$ | $R_4\le\bigl(6\,(4/3)^4\bigr)^2\approx359.6$ for all four $M$ (the explicit constant from the $p\ge2$ proof: Itô on $M^4$, $\mathbb E M_T^4=6\,\mathbb E\int M^2d\langle M\rangle$, Hölder, then Doob's $L^4$ inequality); derive it in the notebook and report how far below it the estimates sit | paths, $n$ |
| (a) BDG, $p<2$ | $R_{0.5},R_1$ reported with SEs; the ratio max/min across the four examples is reported (no explicit constant is targeted) | paths, $n$ |
| (b) DDS | KS $p>0.01$ for the normalised increments; $\lvert$lag-1 autocorrelation$\rvert\le3/\sqrt N$ ($N$ = number of increments) | fine grid, $\delta$ |
| (c) Itô pathwise | $\|E_n\|_{L^2}$ has fitted slope $-0.5\pm0.1$ in $n$ | grid range |
| Lévy | KS $p>0.01$ for $\beta_1$ vs $N(0,1)$ | $n$ |

## Deliverable
Notebook with the $R_p$ table (examples × $p$), the DDS histogram/QQ plot, the Itô-error plot and the Lévy check.

## Readings
P: LG 5.2–5.3 (PDF pp. 125–138). S: KS 3.3–3.4.C (PDF pp. 171–202); ST Ch. 8, 12.4–12.5; KL 8.6; AR 5.4, 6.2–6.3; SP Ch. 16–17.
