# Lab 10 - Strong and weak orders, exact CIR simulation, comparison, Tanaka's equation

> **Unit** - [rules/10_sde-strong-weak-solutions.md](../../rules/10_sde-strong-weak-solutions.md) · deck `Aula/class-10/class-10-sde-strong-weak-solutions.pdf`
> **Language** - Python · **Model course** - CMU 21-880 (Iyer 2013) L19–L20; CMU 21-880 (Geng 2017) §3.6 (Yamada–Watanabe, comparison, Bessel); Princeton MAT 486, Nov 4–13 (strong solutions, KS 5.2; weak solutions, KS 5.3); Karatzas G8263 ("Itô–Doeblin theory")

## Goal
Measure the convergence orders that the unit proves (Euler–Maruyama strong $\tfrac12$, Milstein strong 1, Euler weak 1), simulate CIR exactly and compare with a truncated Euler scheme, see pathwise comparison hold for coupled solutions, and see on Tanaka's equation $dX=\operatorname{sgn}(X)\,dW$ why weak existence and uniqueness in law do not give a strong solution.

## Setup
- Notebook `Labs/lab-10-sde-strong-weak-solutions/lab-10-sde-strong-weak-solutions.ipynb`.
- Seeded `numpy.random.default_rng(seed)`; step counts $n=2^m$; strong errors computed on the same Brownian paths by summing fine increments.

## Tasks
1. **(a) GBM orders.** $dX=\mu X\,dt+\sigma X\,dW$, $X_0=1$, $\mu=0.05$, $\sigma=0.4$, $T=1$; exact $X_T=\exp((\mu-\tfrac12\sigma^2)T+\sigma W_T)$.
   - Strong: $\mathbb E|X_T-X^n_T|$ for Euler and for Milstein ($X+\mu Xh+\sigma X\Delta W+\tfrac12\sigma^2X(\Delta W^2-h)$), $m=5,\dots,11$ against a reference built from $2^{12}$ fine increments, $10^5$ paths (coarser grids are pre-asymptotic for Milstein: a check run with $2\times10^4$ paths fitted $0.94$ over $m=3,\dots,8$ and $0.98$ over $m=5,\dots,10$; Euler gave $0.50$ on both).
   - Weak, exactly (no MC noise): Euler gives $\mathbb E X^n_T=(1+\mu h)^n$ and $\mathbb E(X^n_T)^2=((1+\mu h)^2+\sigma^2h)^n$; compare with $e^{\mu T}$ and $e^{(2\mu+\sigma^2)T}$.
2. **(b) CIR.** $dX=\kappa(\theta-X)dt+\sigma\sqrt X\,dW$, $\kappa=2$, $\theta=0.04$, $\sigma=0.3$, $X_0=0.04$ ($2\kappa\theta=0.16\ge\sigma^2=0.09$, Feller holds). Exact transition over $\Delta$: $X_{t+\Delta}=c\,\chi'^2_d(\lambda)$, $c=\frac{\sigma^2(1-e^{-\kappa\Delta})}{4\kappa}$, $d=\frac{4\kappa\theta}{\sigma^2}$, $\lambda=\frac{X_te^{-\kappa\Delta}}{c}$ (GL 3.4; `rng.noncentral_chisquare`). Closed-form Laplace transform: $\mathbb E e^{-uX_T}=(1+2cu)^{-d/2}\exp\bigl(-\frac{\lambda cu}{1+2cu}\bigr)$ with $\Delta=T$. Full-truncation Euler ($x^+$ inside drift and diffusion); weak error for $f(x)=e^{-x}$ at $n\in\{2,4,8,16,32\}$, $10^6$ paths. Repeat with $\sigma=0.6$ (Feller fails) and describe what changes.
3. **(c) Comparison.** $dX^i=b_i(X^i)dt+\sigma(X^i)dW$ with $b_1(x)=-x$, $b_2(x)=-x+0.5$, $\sigma(x)=0.5+0.3\sin x$, $X^1_0=X^2_0=0$, same $W$, Euler with $h=2^{-12}$ on $[0,1]$, $10^5$ paths. Count paths with $\min_t(X^2_t-X^1_t)<0$. Show from the scheme why a violation would need $|\Delta W|>1/0.3$, i.e. over 200 standard deviations at this $h$.
4. **(d) Tanaka's equation.** $\operatorname{sgn}(0)=-1$. Weak solution: let $X=B$ be a BM and $W=\int\operatorname{sgn}(X)\,dX$; then $dX=\operatorname{sgn}(X)dW$, and $-X$ solves the same equation with the same $W$. Tanaka's formula gives $|X_t|=W_t+L_t$ ($L$ = local time of $X$ at 0), so $W=|X|-L$ is a functional of $|X|$ alone.
   (i) KS-test the laws of $X_1$ and $-X_1$ (and of $\max_{t\le1}X_t$ vs $\max_{t\le1}(-X_t)$) from independent samples.
   (ii) Recompute $W$ from $|X|$: $\widehat W=|X|-\widehat L$, $\widehat L_t=\frac1{2\varepsilon}\int_0^t\mathbf 1_{\{|X_s|<\varepsilon\}}ds$; compare with the driver $\sum\operatorname{sgn}(X_{t_j})\Delta X_j$ for $n=2^{10},\dots,2^{16}$ with $\varepsilon=n^{-1/4}$; show $\widehat W$ is identical for $X$ and $-X$.
   Conclude: $\mathcal F^W=\mathcal F^{|X|}$ does not contain the sign of $X$, so $X$ is not $\mathcal F^W$-adapted and no strong solution exists.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| (a) Euler strong | fitted order $0.5\pm0.05$ | $m$ range, $10^5$ paths |
| (a) Milstein strong | fitted order $1.0\pm0.05$ | same |
| (a) Euler weak | fitted order $1.0\pm0.1$ (exact moments, both $f$) | $m$ range |
| (b) CIR weak | full-truncation Euler, $f=e^{-x}$, Feller case: fitted slope $\ge0.9$ (errors larger than 3 SE at every $n$ used in the fit) | $10^6$ paths |
| (c) comparison | zero ordering violations in $10^5$ coupled paths | $h$ |
| (d)(i) same law | KS $p>0.01$ for $X_1$ vs $-X_1$ and for the two maxima | seed |
| (d)(ii) $W$ from $\lvert X\rvert$ | $L^2$ error of $\widehat W_1$ vs the driver decreases monotonically over the 4 finest grids; $\widehat W$ for $X$ and $-X$ identical to machine precision | $n$, $\varepsilon$ |

## Deliverable
Notebook with the three order plots, the CIR error table (both $\sigma$), the comparison count, and the Tanaka figures.

## Readings
P: KS 5.1–5.3 (PDF pp. 304–333), 5.5–5.6 (PDF pp. 352–385). S: LG 8.1–8.2, 8.4 (PDF pp. 221–231, 237–245); OK 5.1–5.3 (PDF pp. 95–114); KL 5.4, 5.7, 6.6; KU 3.4, Ch. 4 (scan; flows); AR 7.5; KP 4.5–4.7; KP 9.6–9.7, 10.2–10.3, 14.1 (orders); GL 3.4 (exact CIR).
