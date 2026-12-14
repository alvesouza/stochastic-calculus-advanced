---
quiz: "Class 08 — Itô's Formula, Lévy, DDS and BDG: derivations"
tags:
  ito-formula: "Itô's formula and the stochastic exponential"
  levy-dds: "Lévy's characterisation and Dambis–Dubins–Schwarz"
  bdg: "Burkholder–Davis–Gundy inequalities"
  bessel: "Bessel processes, recurrence and transience"
---

## ito-formula

Q: Let $W^1,W^2$ be standard Brownian motions with $\langle W^1,W^2\rangle_t=\rho t$, $\sigma_1,\sigma_2>0$ constants, $X_t=X_0+\sigma_1W^1_t$ and $Y_t=Y_0+\sigma_2W^2_t$ with deterministic $X_0,Y_0$. Applying the 2-dimensional Itô formula to $F(x,y)=xy$, what is $\mathbb E[X_tY_t]$?
- $X_0Y_0$, since $F$ is bilinear and the pure second-order terms $\partial_{xx}F$ and $\partial_{yy}F$ vanish
- $X_0Y_0+\tfrac12\rho\sigma_1\sigma_2t$, from the single mixed term $\tfrac12\partial_{xy}F\,d\langle X,Y\rangle$
- $X_0Y_0+\rho\sigma_1\sigma_2t$, from both cross terms $\tfrac12\partial_{xy}F\,d\langle X,Y\rangle$ and its twin
- $X_0Y_0+\sigma_1\sigma_2t$, from $\partial_{xy}F\,d\langle X,Y\rangle$ with $d\langle X,Y\rangle=\sigma_1\sigma_2\,dt$
<!-- YW5zOjI= -->
> The second-order part is $\tfrac12\sum_{i,j}\partial_{ij}F\,d\langle X^i,X^j\rangle$ over ordered pairs, so the mixed term appears twice: $\tfrac12(1+1)\,d\langle X,Y\rangle=\rho\sigma_1\sigma_2\,dt$. This is the product rule $d(XY)=X\,dY+Y\,dX+d\langle X,Y\rangle$. The stochastic integrals have mean $0$ (Gaussian integrands, finite $\mathbb E\int X^2ds$). Forgetting the cross terms or the correlation $\rho$ are the two classic slips.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Itô's formula) and Common pitfalls; Le Gall (LG) 5.2

Q: Let $W$ be a standard Brownian motion, $\mu\in\mathbb R$, $\sigma>0$, and $S$ a positive solution of $dS_t=\mu S_t\,dt+\sigma S_t\,dW_t$. Applying Itô's formula to $\log S_t$ ($\log$ is $C^2$ on $(0,\infty)$, where $S$ lives), what is $d\log S_t$?
- $(\mu-\tfrac12\sigma^2)\,dt+\sigma\,dW_t$, the term $-\tfrac12S^{-2}\,d\langle S\rangle$ contributing $-\tfrac12\sigma^2dt$
- $(\mu+\tfrac12\sigma^2)\,dt+\sigma\,dW_t$, the term $+\tfrac12S^{-2}\,d\langle S\rangle$ contributing $+\tfrac12\sigma^2dt$
- $\mu\,dt+\sigma\,dW_t$, the chain rule $d\log S=dS/S$ holding because $\log$ is smooth on $(0,\infty)$
- $(\mu-\sigma^2)\,dt+\sigma\,dW_t$, the term $-S^{-2}\,d\langle S\rangle$ contributing $-\sigma^2dt$, with no $\tfrac12$
<!-- YW5zOjA= -->
> $(\log)'=1/s$ and $(\log)''=-1/s^2$, with $d\langle S\rangle=\sigma^2S^2dt$: $d\log S=\frac{dS}S-\frac12\frac{\sigma^2S^2}{S^2}dt=(\mu-\tfrac12\sigma^2)dt+\sigma dW$. The sign comes from concavity of $\log$, and the $\tfrac12$ from the second-order Taylor term. Smoothness of $\log$ does not remove the quadratic-variation term; the ordinary chain rule holds only for Stratonovich integrals.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Itô's formula); Le Gall (LG) 5.2

Q: Let $X$ be a continuous semimartingale and suppose $d(X^{n-1})=(n-1)X^{n-2}dX+\tfrac12(n-1)(n-2)X^{n-3}d\langle X\rangle$. Applying the product rule $d(UV)=U\,dV+V\,dU+d\langle U,V\rangle$ to $U=X^{n-1}$, $V=X$, which coefficient $c_n$ of $X^{n-2}\,d\langle X\rangle$ in $d(X^n)$ results?
- $c_n=\tfrac12(n-1)(n-2)$, since $\langle X^{n-1},X\rangle$ has finite variation and adds no $d\langle X\rangle$ term
- $c_n=\tfrac12(n-1)(n-2)+\tfrac12(n-1)=\tfrac12(n-1)^2$, halving the bracket term just like the Itô correction
- $c_n=(n-1)(n-2)+(n-1)=(n-1)^2$, since the product rule has no factor $\tfrac12$ on any second-order term
- $c_n=\tfrac12(n-1)(n-2)+(n-1)=\tfrac12n(n-1)$, from $d\langle X^{n-1},X\rangle=(n-1)X^{n-2}d\langle X\rangle$
<!-- YW5zOjM= -->
> $X\,d(X^{n-1})$ contributes $\tfrac12(n-1)(n-2)X^{n-2}d\langle X\rangle$, and the bracket of $X^{n-1}$ with $X$ only sees the martingale part $(n-1)X^{n-2}dX$ of $X^{n-1}$, giving $(n-1)X^{n-2}d\langle X\rangle$ with coefficient $1$ (the product rule has no $\tfrac12$). Sum: $\tfrac12(n-1)(n-2+2)=\tfrac12n(n-1)$, as Itô's formula for $x^n$ requires. The bracket itself is FV, but it is exactly the second-order term, so it cannot be dropped.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Itô's formula, proof outline) and Self-check question 1; Le Gall (LG) 5.2

Q: Let $W$ be a standard Brownian motion, $H$ progressive with $\int_0^tH_s^2ds<\infty$ a.s., $M=\int_0^\cdot H\,dW$, and $Z=\exp(Y)$ with $Y$ a continuous semimartingale. For which $Y$ does Itô's formula give $dZ=Z\,dM$, and what is $Z$ then?
- $Y=M+\tfrac12\langle M\rangle$; $Z$ is a positive local martingale, hence a supermartingale, and a martingale because it solves $dZ=Z\,dM$
- $Y=M-\tfrac12\langle M\rangle$; $Z$ is a positive local martingale, hence a supermartingale, and a martingale iff $\mathbb E Z_t=1$ for all $t$
- $Y=M-\tfrac12\langle M\rangle$; $Z$ is a positive local martingale, hence a submartingale, and a martingale iff $\mathbb E Z_t\ge1$ for all $t$
- $Y=M-\langle M\rangle$; $Z$ is a positive local martingale, hence a supermartingale, and a martingale iff $\mathbb E Z_t=1$ for all $t$
<!-- YW5zOjE= -->
> $dZ=Z\,dY+\tfrac12Z\,d\langle Y\rangle$ and $\langle Y\rangle=\langle M\rangle$, so the drift cancels iff $dY=dM-\tfrac12d\langle M\rangle$. Then $Z=\mathcal E(M)$ is a positive local martingale, hence a supermartingale by Fatou, so $\mathbb E Z_t\le1$, with equality for all $t$ iff it is a true martingale. Solving $dZ=Z\,dM$ only makes $Z$ a local martingale; Novikov or Kazamaki (Unit 09) are what guarantee the martingale property.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Stochastic exponential) and Common pitfalls; Le Gall (LG) 5.3

## levy-dds

Q: Let $X=(X^1,\dots,X^d)$ be continuous local martingales with $X_0=0$ and $\langle X^j,X^k\rangle_t=\delta_{jk}t$, $u\in\mathbb R^d$, and $Z_t=\exp(i\langle u,X_t\rangle+\tfrac12|u|^2t)$. Which step of the proof of Lévy's characterisation is correct?
- Itô: the $dt$ terms $\tfrac12|u|^2Z\,dt-\tfrac12\sum_{j,k}u_ju_kZ\,d\langle X^j,X^k\rangle$ cancel; $|Z_t|\le e^{|u|^2t/2}$, so $Z$ is a martingale: $\mathbb E[e^{i\langle u,X_t-X_s\rangle}\mid\mathcal F_s]=e^{-|u|^2(t-s)/2}$
- Itô: the $dt$ terms $\tfrac12|u|^2Z\,dt+\tfrac12\sum_{j,k}u_ju_kZ\,d\langle X^j,X^k\rangle$ cancel; $Z$ is a local martingale, so $\mathbb E[e^{i\langle u,X_t-X_s\rangle}\mid\mathcal F_s]=e^{-|u|^2(t-s)/2}$ with no further check
- Itô: the $dt$ terms $\tfrac12|u|^2Z\,dt-\tfrac12\sum_{j,k}u_ju_kZ\,d\langle X^j,X^k\rangle$ cancel; $Z$ is a martingale, which fixes the law of each $X_t$ but not the independence of increments
- Itô: the $dt$ terms $\tfrac12|u|^2Z\,dt-\tfrac12\sum_ju_j^2Z\,dt$ cancel only for $d=1$; for $d\ge2$ the cross brackets must vanish separately, which Lévy's theorem does not assume
<!-- YW5zOjA= -->
> With $Y=\langle u,X\rangle$, $d e^{iY}=e^{iY}(i\,dY-\tfrac12d\langle Y\rangle)$ because $i^2=-1$, and $d\langle Y\rangle=\sum u_ju_kd\langle X^j,X^k\rangle=|u|^2dt$, which cancels the $+\tfrac12|u|^2Z\,dt$ from the time factor. $Z$ is then a local martingale bounded on compacts, hence a true martingale, which is the step the second option skips. The conditional characteristic function being deterministic gives both the Gaussian law of $X_t-X_s$ and its independence from $\mathcal F_s$. The hypothesis $\langle X^j,X^k\rangle=\delta_{jk}t$ includes vanishing cross brackets.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Lévy's characterisation); Le Gall (LG) 5.3

Q: Let $B$ be a $d$-dimensional Brownian motion from $x\ne0$ with $d\ge2$ (so it never hits $0$), $R=|B|$, and $\beta_t=\int_0^t\frac{B_s\cdot dB_s}{|B_s|}$. Using Itô on $|y|$ ($C^2$ away from $0$) with $\nabla|y|=y/|y|$ and $\Delta|y|=(d-1)/|y|$, which description is correct?
- $\langle\beta\rangle_t=t$, so $\beta$ is a Brownian motion by Lévy, and $dR_t=d\beta_t+\frac{d-1}{R_t}\,dt$
- $\langle\beta\rangle_t=\int_0^tR_s^2ds$, so $\beta$ is not Brownian, and $dR_t=R_t\,d\beta_t+\frac{d-1}{2R_t}\,dt$
- $\langle\beta\rangle_t=t$, so $\beta$ is a Brownian motion by Lévy, and $dR_t=d\beta_t+\frac{d-1}{2R_t}\,dt$
- $\langle\beta\rangle_t=t$, so $\beta$ is a Brownian motion by Lévy, and $dR_t=d\beta_t+\frac{d-2}{2R_t}\,dt$
<!-- YW5zOjI= -->
> $d\langle\beta\rangle=\sum_i(B^i/|B|)^2dt=dt$, so $\beta$ is a continuous local martingale with $\langle\beta\rangle_t=t$, a Brownian motion by Lévy. Itô: $dR=\nabla|B|\cdot dB+\tfrac12\Delta|B|\,dt=d\beta+\frac{d-1}{2R}dt$; the $\tfrac12$ of Itô's formula is what the first option drops. The drift numerator is $d-1$ (the Laplacian of $|y|$), not $d-2$, which belongs to $|y|^{2-d}$ being harmonic.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Lévy's characterisation, Bessel processes) and Self-check question 3; Le Gall (LG) 5.3

Q: Let $W$ be a standard Brownian motion and $M_t=\int_0^te^{s}\,dW_s$, so $\langle M\rangle_\infty=\infty$. Dambis–Dubins–Schwarz gives $M_t=\beta_{\langle M\rangle_t}$ with $\beta_u=M_{\tau_u}$ a Brownian motion and $\tau_u=\inf\{t:\langle M\rangle_t>u\}$. What is $\tau_u$?
- $\tau_u=\tfrac12(e^{2u}-1)$, the bracket itself evaluated at the level $u$
- $\tau_u=\log(1+2u)$, from inverting $\langle M\rangle_t=\tfrac12(e^{2t}-1)$
- $\tau_u=\tfrac12\log(1+u)$, from inverting $\langle M\rangle_t=e^{2t}-1$
- $\tau_u=\tfrac12\log(1+2u)$, inverting $\langle M\rangle_t=\tfrac12(e^{2t}-1)$
<!-- YW5zOjM= -->
> $\langle M\rangle_t=\int_0^te^{2s}ds=\tfrac12(e^{2t}-1)$, continuous and strictly increasing, so $\tau_u$ is its inverse: $\tfrac12(e^{2t}-1)=u$ iff $t=\tfrac12\log(1+2u)$. The clock $\tau$ is the inverse of the bracket, not the bracket; the other two options either forget the $\tfrac12$ in front of the logarithm or integrate $e^{s}$ instead of $e^{2s}$.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Dambis–Dubins–Schwarz); Karatzas–Shreve (KS) 3.4.B; Labs/lab-08-ito-formula-levy-bdg, task 2

## bessel

Q: Let $B$ be a $d$-dimensional Brownian motion ($d\ge3$) from $x$ with $0<r<|x|<\rho$, and $T_r,T_\rho$ the hitting times of the spheres of radius $r$ and $\rho$. Using that $|B|^{2-d}$ is a local martingale away from $0$, stopped at $T_r\wedge T_\rho$, what is $\lim_{\rho\to\infty}\mathbb P_x(T_r<T_\rho)$?
- $(|x|/r)^{d-2}$, the ratio of $|x|^{2-d}-\rho^{2-d}$ to $r^{2-d}-\rho^{2-d}$ in the limit
- $1$, because $\mathbb P_x(T_r<T_\rho)=\frac{\log\rho-\log|x|}{\log\rho-\log r}\to1$, so the ball is hit
- $(r/|x|)^{d-1}$, the ratio of $|x|^{1-d}-\rho^{1-d}$ to $r^{1-d}-\rho^{1-d}$ in the limit
- $(r/|x|)^{d-2}$, the ratio of $|x|^{2-d}-\rho^{2-d}$ to $r^{2-d}-\rho^{2-d}$ in the limit
<!-- YW5zOjM= -->
> The stopped process is bounded, so optional stopping gives $|x|^{2-d}=p\,r^{2-d}+(1-p)\rho^{2-d}$, i.e. $p=\frac{|x|^{2-d}-\rho^{2-d}}{r^{2-d}-\rho^{2-d}}\to\frac{|x|^{2-d}}{r^{2-d}}=(r/|x|)^{d-2}<1$: transience. The first option inverts the ratio (a "probability" above $1$); the logarithmic formula is the $d=2$ case, where $\log|y|$ is the harmonic function and the limit $1$ gives recurrence; $|y|^{1-d}$ is not harmonic.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Bessel processes); Le Gall (LG) 5.3

## bdg

Q: Let $M$ be a continuous local martingale with $M_0=0$, $T$ a stopping time, $M^*_T=\sup_{t\le T}|M_t|$, localised so that $\mathbb E(M^*_T)^4<\infty$. From Itô on $x^4$, $\mathbb E M_T^4=6\,\mathbb E\int_0^TM^2d\langle M\rangle\le6\,\mathbb E[(M^*_T)^2\langle M\rangle_T]$, then Cauchy–Schwarz and Doob's $L^4$ inequality, which upper BDG constant $C_4$ in $\mathbb E(M^*_T)^4\le C_4\,\mathbb E\langle M\rangle_T^2$ follows?
- $C_4=6(4/3)^4$, dividing both sides by $(\mathbb E(M^*_T)^4)^{1/2}$ only once
- $C_4=(6(4/3)^4)^2$, dividing by $(\mathbb E(M^*_T)^4)^{1/2}$ and squaring
- $C_4=(12(4/3)^4)^2$, taking $p(p-1)=12$ from $(x^4)''$, without the Itô $\tfrac12$
- $C_4=(6\cdot4/3)^2$, taking Doob's constant $p/(p-1)$, without the power $p$
<!-- YW5zOjE= -->
> Itô: $\mathbb E M_T^4=\tfrac12\cdot12\,\mathbb E\int M^2d\langle M\rangle$. Doob: $\mathbb E(M^*_T)^4\le(4/3)^4\mathbb E M_T^4\le6(4/3)^4(\mathbb E(M^*_T)^4)^{1/2}(\mathbb E\langle M\rangle_T^2)^{1/2}$. Dividing by the finite (by localisation) $(\mathbb E(M^*_T)^4)^{1/2}$ bounds the square root, and squaring gives $C_4=(6(4/3)^4)^2\approx359.6$, the explicit constant Lab 08 tests against. Stopping after the division bounds $(\mathbb E(M^*)^4)^{1/2}$, not $\mathbb E(M^*)^4$.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Burkholder–Davis–Gundy) and Self-check question 5; Labs/lab-08-ito-formula-levy-bdg, measurable target (a)

Q: Let $M$ be a continuous local martingale with $M_0=0$ and $\mathbb E\langle M\rangle_\infty^{1/2}<\infty$. Using BDG with $p=1$, $\mathbb E\sup_t|M_t|\le C_1\,\mathbb E\langle M\rangle_\infty^{1/2}$, what follows?
- $\sup_t|M_t|$ is integrable and dominates every $M_\tau$, so $M$ is of class D: a UI martingale
- Only $\sup_t\mathbb E|M_t|<\infty$ follows, which does not rule out a strict local martingale
- $M\in\mathbb H^2$, since $\mathbb E\langle M\rangle_\infty^{1/2}<\infty$ gives $\mathbb E\langle M\rangle_\infty<\infty$ by Jensen
- Nothing: BDG is proved only for $p\ge2$, and for $p=1$ the terminal value replaces the maximum
<!-- YW5zOjA= -->
> BDG holds for every $p>0$ with the maximal function, so $\sup_t|M_t|\in L^1$. A local martingale dominated by an integrable variable is a martingale (dominated convergence along the reducing sequence), and the family $\{M_\tau\}$ is dominated, hence UI: class D. Jensen goes the other way, $(\mathbb E\langle M\rangle^{1/2})^2\le\mathbb E\langle M\rangle$, so $\mathbb H^2$ does not follow; $L^1$-boundedness alone is what a strict local martingale can have, which is why the maximal function matters.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Burkholder–Davis–Gundy) and Self-check question 7; Le Gall (LG) 5.3
