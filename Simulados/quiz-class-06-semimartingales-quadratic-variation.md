---
quiz: "Class 06 — Local Martingales, Quadratic Variation and Continuous Semimartingales: derivations"
tags:
  local-martingales: "Local martingales and finite variation"
  brackets: "Quadratic variation, brackets and Kunita–Watanabe"
  bessel: "The inverse Bessel(3) strict local martingale"
---

## local-martingales

Q: Let $M$ be a continuous local martingale with $M_0=0$ and finite variation, localised so that $|M|\le K$ and its total variation $V_t\le K$, and let $\{t_i\}$ be a partition of $[0,t]$ with mesh $\to0$ and $\Delta M_i=M_{t_{i+1}}-M_{t_i}$. Which chain of steps proves $\mathbb E M_t^2=0$?
- $\mathbb E M_t^2=\mathbb E\sum_i(\Delta M_i)^2\le\mathbb E[V_t^2]\le K^2$, so $M$ is bounded in $L^2$ and therefore constant
- $\mathbb E M_t^2=\sum_i\mathbb E(\Delta M_i)^2$, each term at most $K(t_{i+1}-t_i)$, so the sum vanishes with the mesh
- $\mathbb E M_t^2=\mathbb E\sum_i(\Delta M_i)^2\le\mathbb E[V_t\max_i|\Delta M_i|]\le K\,\mathbb E\max_i|\Delta M_i|\to0$
- $\mathbb E M_t^2=\mathbb E\sum_i(\Delta M_i)^2\le\bigl(\mathbb E\max_i|\Delta M_i|\bigr)^2\to0$ by uniform continuity of paths
<!-- YW5zOjI= -->
> Orthogonality of martingale increments gives $\mathbb E M_t^2=\mathbb E\sum(\Delta M_i)^2$. Then $\sum(\Delta M_i)^2\le\max_i|\Delta M_i|\sum_i|\Delta M_i|\le V_t\max_i|\Delta M_i|$, and $\max_i|\Delta M_i|\to0$ by uniform continuity on $[0,t]$, bounded by $2K$, so bounded convergence gives $0$. Bounding by $V_t^2$ only shows boundedness, not $0$; the per-term bound $K\,\delta_i$ sums to $Kt$, which does not vanish; and $(\max)^2$ ignores the number of terms.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (FV + local martingale ⇒ constant); Le Gall (LG) 4.2

Q: Let $N$ be a Poisson process of rate $\lambda>0$ and $M_t=N_t-\lambda t$, a martingale of finite variation that is not constant. In the proof that a continuous finite-variation local martingale is constant, via $\mathbb E M_t^2\le\mathbb E[V_t\max_i|\Delta M_i|]$ with $V_t$ the total variation, which step fails for $M$?
- $\max_i|\Delta M_i|$ tends to the largest jump, $1$ on $\{N_t\ge1\}$, so the bound does not vanish; indeed $\sum_i(\Delta M_i)^2\to N_t$
- $M$ is not a local martingale, since $\mathbb E[N_t-\lambda t\mid\mathcal F_s]=N_s-\lambda t$ differs from $M_s$ for every $s<t$
- $V_t$ is not integrable for a Poisson process, so the bound $\mathbb E[V_t\max_i|\Delta M_i|]$ is infinite for every partition
- the cross terms $\mathbb E[\Delta M_i\Delta M_j]$, $i<j$, do not vanish for a process with jumps, so $\mathbb E M_t^2\ne\mathbb E\sum(\Delta M_i)^2$
<!-- YW5zOjA= -->
> Continuity is used exactly once: $\max_i|\Delta M_i|\to0$. With jumps the largest increment converges to the largest jump, and $\sum(\Delta M_i)^2\to\sum_{s\le t}(\Delta N_s)^2=N_t$, so $\mathbb E M_t^2=\lambda t\neq0$. $M$ is a true martingale ($\mathbb E[N_t-N_s\mid\mathcal F_s]=\lambda(t-s)$), $V_t=N_t+\lambda t$ is integrable, and martingale increments are orthogonal with or without jumps.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (FV + local martingale ⇒ constant) and Self-check question 2; Le Gall (LG) 4.2

Q: Let $M\ge0$ be a continuous local martingale with reducing sequence $T_n\uparrow\infty$ (each $M^{T_n}$ a martingale), and $s<t$. Which derivation of the supermartingale property is correct?
- $\mathbb E[M_t\mid\mathcal F_s]=\lim_n\mathbb E[M_{t\wedge T_n}\mid\mathcal F_s]=M_s$ by dominated convergence, so $M$ is a martingale
- $\mathbb E[M_t\mid\mathcal F_s]\le\liminf_n\mathbb E[M_{t\wedge T_n}\mid\mathcal F_s]=\liminf_nM_{s\wedge T_n}=M_s$ by conditional Fatou
- $\mathbb E[M_t\mid\mathcal F_s]\ge\limsup_n\mathbb E[M_{t\wedge T_n}\mid\mathcal F_s]=M_s$ by reverse Fatou, so $M$ is a submartingale
- $\mathbb E[M_t\mid\mathcal F_s]\le\liminf_n\mathbb E[M_{t\wedge T_n}\mid\mathcal F_s]=M_0$ by conditional Fatou, as $\mathbb E M^{T_n}_t=M_0$
<!-- YW5zOjE= -->
> $M_{t\wedge T_n}\to M_t$ a.s. and $M_{t\wedge T_n}\ge0$, so conditional Fatou applies with no domination, and the martingale property of $M^{T_n}$ gives $\mathbb E[M_{t\wedge T_n}\mid\mathcal F_s]=M_{s\wedge T_n}\to M_s$. In particular $\mathbb E M_t\le M_0<\infty$, so $M_t$ is integrable. Dominated convergence would need an integrable bound, which is exactly what a strict local martingale lacks; the conditional expectation of $M^{T_n}_t$ given $\mathcal F_s$ is $M_{s\wedge T_n}$, not the unconditional mean $M_0$.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (Local martingales) and Self-check question 1; Le Gall (LG) 4.2

## brackets

Q: Let $W,W'$ be independent standard Brownian motions, $\rho\in[-1,1]$, $M=W$ and $N=\rho W+\sqrt{1-\rho^2}\,W'$. Using polarisation $\langle M,N\rangle=\tfrac14(\langle M+N\rangle-\langle M-N\rangle)$, which computation is correct?
- $\langle M+N\rangle_t=(2+2\rho)t$ and $\langle M-N\rangle_t=(1-\rho)^2t-(1-\rho^2)t$, so $\langle M,N\rangle_t=\tfrac{1+2\rho-\rho^2}{2}t$
- $\langle M+N\rangle_t=(2+2\rho)t$ and $\langle M-N\rangle_t=(2-2\rho)t$, so $\langle M,N\rangle_t=2\rho t$
- $\langle M+N\rangle_t=(2+\rho^2)t$ and $\langle M-N\rangle_t=(2-\rho^2)t$, so $\langle M,N\rangle_t=\rho^2t/2$
- $\langle M+N\rangle_t=(2+2\rho)t$ and $\langle M-N\rangle_t=(2-2\rho)t$, so $\langle M,N\rangle_t=\rho t$
<!-- YW5zOjM= -->
> $M+N=(1+\rho)W+\sqrt{1-\rho^2}W'$, and independent Brownian components add brackets: $(1+\rho)^2t+(1-\rho^2)t=(2+2\rho)t$; similarly $\langle M-N\rangle_t=(2-2\rho)t$. Then $\tfrac14\cdot4\rho t=\rho t$. The first option subtracts the $W'$ bracket in $\langle M-N\rangle$ (brackets of independent components always add); the second forgets the $\tfrac14$.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (Brackets and Kunita–Watanabe); Le Gall (LG) 4.4

Q: Let $M,N$ be continuous local martingales and $s<t$, and write $\langle\cdot\rangle_s^t$ for the increment of a bracket over $[s,t]$. The proof of the Kunita–Watanabe inequality starts from $\langle M+\lambda N\rangle_s^t\ge0$. Which step is correct?
- $\langle M\rangle_s^t+2\lambda\langle M,N\rangle_s^t+\lambda^2\langle N\rangle_s^t\ge0$ for all $\lambda\in\mathbb Q$ off one null set, so $|\langle M,N\rangle_s^t|\le(\langle M\rangle_s^t\langle N\rangle_s^t)^{1/2}$
- $\langle M\rangle_s^t+\lambda\langle M,N\rangle_s^t+\lambda^2\langle N\rangle_s^t\ge0$ for all $\lambda\in\mathbb Q$ off one null set, so $|\langle M,N\rangle_s^t|\le2(\langle M\rangle_s^t\langle N\rangle_s^t)^{1/2}$
- $\langle M\rangle_s^t+2\lambda\langle M,N\rangle_s^t+\lambda^2\langle N\rangle_s^t\ge0$ for $\lambda\ge0$ only, so $\langle M,N\rangle_s^t\ge-(\langle M\rangle_s^t\langle N\rangle_s^t)^{1/2}$ only
- $\langle M\rangle_s^t+\lambda^2\langle N\rangle_s^t\ge0$ for all real $\lambda$, because the cross bracket vanishes, so $\langle M,N\rangle_s^t=0$ on every interval
<!-- YW5zOjA= -->
> Bilinearity gives $\langle M+\lambda N\rangle=\langle M\rangle+2\lambda\langle M,N\rangle+\lambda^2\langle N\rangle$ (the factor $2$ is what makes the discriminant condition read $\langle M,N\rangle^2\le\langle M\rangle\langle N\rangle$; dropping it gives the constant $2$). The bracket of any process is increasing, so the quadratic is nonnegative for every $\lambda$ of either sign; restricting to $\lambda\in\mathbb Q$ keeps the exceptional null set countable, and continuity in $\lambda$ extends it. Simple integrands and a monotone-class argument then give the weighted inequality.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (Brackets and Kunita–Watanabe) and Self-check question 4; Le Gall (LG) 4.4

Q: Let $M$ be a continuous local martingale with $M_0=0$ and $\mathbb E\langle M\rangle_\infty<\infty$. Combining $\mathbb E M_\infty^2=\mathbb E\langle M\rangle_\infty$ with Doob's $L^2$ maximal inequality, which two-sided bound on $\mathbb E[\sup_tM_t^2]$ follows?
- $\mathbb E\langle M\rangle_\infty\le\mathbb E\sup_tM_t^2\le2\,\mathbb E\langle M\rangle_\infty$, Doob's constant being $p/(p-1)=2$
- $\mathbb E\sup_tM_t^2=\mathbb E\langle M\rangle_\infty$ exactly, since $M^2-\langle M\rangle$ is a martingale with mean $0$
- $\mathbb E\langle M\rangle_\infty\le\mathbb E\sup_tM_t^2\le4\,\mathbb E\langle M\rangle_\infty$, Doob's constant being $(p/(p-1))^p=4$
- $\tfrac14\mathbb E\langle M\rangle_\infty\le\mathbb E\sup_tM_t^2\le\mathbb E\langle M\rangle_\infty$, Doob's constant bounding from below
<!-- YW5zOjI= -->
> $M\in\mathbb H^2$ by the hypothesis, so $\mathbb E M_\infty^2=\mathbb E\langle M\rangle_\infty$. Lower bound: $\sup_tM_t^2\ge M_\infty^2$. Upper bound: Doob's $L^p$ inequality $\mathbb E\sup|M|^p\le(p/(p-1))^p\,\mathbb E|M_\infty|^p$ with $p=2$ gives the constant $4$, not $2$ (that is the constant for the $L^p$ norms, before raising to the power $p$). Equality fails in general: the maximum exceeds the terminal value.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts ($L^2$-bounded martingales); Karatzas–Shreve (KS) 1.5; Le Gall (LG) 4.3

Q: Let $M$ be a continuous local martingale and $T$ a stopping time. Which argument proves $\langle M^T\rangle=\langle M\rangle^T$?
- $\langle M^T\rangle_t=\langle M\rangle_t\mathbf 1_{\{t\le T\}}$, because the bracket is the limit of $\sum(\Delta M)^2$ and increments vanish after $T$
- $(M^T)^2-\langle M\rangle^T=(M^2-\langle M\rangle)^T$ is a continuous local martingale, and the bracket is unique in that role
- $(M^T)^2-\langle M\rangle^T$ is a true martingale by optional stopping, and any process making $(M^T)^2$ a martingale is the bracket
- the identity holds only for bounded $T$, by optional stopping applied to $M^2-\langle M\rangle$ at the bounded times $T\wedge t$
<!-- YW5zOjE= -->
> A stopped local martingale is a local martingale, so $(M^2-\langle M\rangle)^T=(M^T)^2-\langle M\rangle^T$ is one; $\langle M\rangle^T$ is continuous, increasing, adapted and null at $0$, so uniqueness of the bracket (from "FV + local martingale ⇒ constant") identifies it as $\langle M^T\rangle$. The indicator version is wrong: after $T$ the bracket of $M^T$ stays at $\langle M\rangle_T$, it does not drop to $0$. No integrability or boundedness of $T$ is needed.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (Quadratic variation) and Self-check question 3; Le Gall (LG) 4.3

## bessel

Q: Let $B$ be a 3-dimensional Brownian motion started at $x\ne0$ (it never hits $0$), $f(y)=1/|y|$ on $\mathbb R^3\setminus\{0\}$, and $X_t=f(B_t)$. Using $\nabla f(y)=-y/|y|^3$ and computing $\Delta f(y)$, which semimartingale description of $X$ is correct?
- $\Delta f=-2/|y|^3$, so $dX_t=-B_t\cdot dB_t/|B_t|^3-X_t^3\,dt$, a strict supermartingale with drift
- $\Delta f=0$, so $dX_t=-B_t\cdot dB_t/|B_t|^3$ and $d\langle X\rangle_t=X_t^2\,dt$, a local martingale
- $\Delta f=0$, so $dX_t=-B_t\cdot dB_t/|B_t|^3$ and $d\langle X\rangle_t=X_t^6\,dt$, a local martingale
- $\Delta f=0$, so $dX_t=-B_t\cdot dB_t/|B_t|^3$ and $d\langle X\rangle_t=X_t^4\,dt$, a local martingale
<!-- YW5zOjM= -->
> For $f=r^p$ in $\mathbb R^d$, $\Delta f=p(p+d-2)r^{p-2}$; with $p=-1$, $d=3$ this is $0$, so Itô's formula has no $dt$ term and $X$ is a continuous local martingale. Its bracket is $|\nabla f(B)|^2dt=\frac{|B|^2}{|B|^6}dt=|B|^{-4}dt=X^4\,dt$. The powers $2$ and $6$ come from squaring the wrong factor ($|B|^{-1}$ or $|B|^{-3}$ alone). $X$ is indeed not a martingale, but that comes from the missing integrability, not from a drift.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (Strict local martingales — the inverse Bessel(3) process); Le Gall (LG) 4.2, 5.2

Q: Let $B$ be a 3-dimensional Brownian motion from $x\ne0$, $a=|x|$, $R=|B_t-x|$ (so $R/\sqrt t\sim\chi_3$), $\Phi$ the standard normal CDF, and use Newton's theorem: the average of $1/|y|$ over the sphere $\{|y-x|=\rho\}$ is $1/\max(a,\rho)$. Writing $\mathbb E_x[1/|B_t|]=\frac1a\mathbb P(R\le a)+\mathbb E[\frac1R;R>a]$, what is the result?
- $\frac1a\bigl(2\Phi(a/\sqrt t)-1\bigr)$, the two terms in $t^{-1/2}e^{-a^2/2t}$ cancelling exactly
- $\frac1a\bigl(2\Phi(a/\sqrt t)-1\bigr)+\sqrt{2/\pi}\,t^{-1/2}e^{-a^2/2t}$, the Gaussian terms adding
- $\frac1a$ for every $t$, because $1/|y|$ is harmonic and each $X_t=1/|B_t|$ is square-integrable
- $\frac1a\cdot2\Phi(a/\sqrt t)$, since $\mathbb P(R\le a)=2\Phi(a/\sqrt t)$ and the tail term vanishes
<!-- YW5zOjA= -->
> With the $\chi_3$ density $\sqrt{2/\pi}\,\rho^2t^{-3/2}e^{-\rho^2/2t}$: $\mathbb E[\frac1R;R>a]=\sqrt{2/\pi}\,t^{-1/2}e^{-a^2/2t}$, and integrating by parts $\mathbb P(R\le a)=2\Phi(a/\sqrt t)-1-\sqrt{2/\pi}\,\frac a{\sqrt t}e^{-a^2/2t}$; dividing the latter by $a$ gives exactly the negative of the former Gaussian term, so the two cancel. The result is strictly below $1/a=X_0$ and decreases to $0$: harmonicity plus $L^2$ at each time does not make a local martingale a martingale.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (Strict local martingales, Derivation) and Self-check question 5; Labs/lab-06-semimartingales-quadratic-variation, task 1

Q: Let $B$ be a 3-dimensional Brownian motion from $x\ne0$ and $X=1/|B|$, so $d\langle X\rangle_s=|B_s|^{-4}ds$. For $s>0$, $B_s$ has a bounded positive density near $0$, so $|B_s|$ has a density $\approx c\,r^2$ near $r=0$. What does this give for $\mathbb E\langle X\rangle_t$?
- $\mathbb E|B_s|^{-4}\approx c\int_0^\varepsilon r^{-4}r\,dr<\infty$, so $\mathbb E\langle X\rangle_t<\infty$ and $X\in\mathbb H^2$ on $[0,t]$
- $\mathbb E|B_s|^{-4}\approx c\int_0^\varepsilon r^{-4}r^2dr<\infty$, as $4<3+2$, so $\mathbb E\langle X\rangle_t<\infty$ and $X$ is a martingale
- $\mathbb E|B_s|^{-4}\approx c\int_0^\varepsilon r^{-2}r^2dr<\infty$, the $r^{-4}$ being only a bracket rate, so $\mathbb E\langle X\rangle_t<\infty$
- $\mathbb E|B_s|^{-4}\approx c\int_0^\varepsilon r^{-4}r^2dr=\infty$, so $\mathbb E\langle X\rangle_t=\infty$ and $X\notin\mathbb H^2$ on $[0,t]$
<!-- YW5zOjM= -->
> In polar coordinates the radial density in $\mathbb R^3$ carries the surface factor $r^2$, so $\mathbb E|B_s|^{-p}<\infty$ iff $\int_0r^{2-p}dr<\infty$ iff $p<3$. For $p=4$ the integrand is $r^{-2}$, which diverges at $0$; Tonelli then gives $\mathbb E\langle X\rangle_t=\int_0^t\mathbb E|B_s|^{-4}ds=\infty$. So $X$ is bounded in $L^2$ on $[0,t]$ yet not in $\mathbb H^2$, which is consistent with being a strict local martingale. The factor $r$ (instead of $r^2$) is the 2-dimensional density.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (Strict local martingales) and Self-check question 6
