---
quiz: "Class 15 — Frontiers: Malliavin, Rough Paths, fBm, G-Expectation: derivations"
tags:
  malliavin: "(a) Malliavin calculus: Clark–Ocone, Skorokhod integral, sensitivities"
  rough-paths: "(b) Rough paths: Brownian lifts and Chen's relation"
  fbm: "(c) Fractional Brownian motion"
  g-expectation: "(d) G-expectation and the G-heat equation"
---

## malliavin

Q: Let $W$ be a standard Brownian motion on $[0,T]$ with filtration $(\mathcal F_t)$, $F=W_T^3$, and $D_tF$ its Malliavin derivative. By Clark–Ocone, $F=\mathbb EF+\int_0^TH_t\,dW_t$ with $H_t=\mathbb E[D_tF\mid\mathcal F_t]$. What is $H_t$?
- $H_t=3W_t^2$, since $D_tF=3W_T^2$ and $W_T$ is replaced by its conditional mean $W_t$ inside the square
- $H_t=3(W_t^2+T-t)$, since $D_tF=3W_T^2$ and $\mathbb E[W_T^2\mid\mathcal F_t]=W_t^2+(T-t)$
- $H_t=3(W_t^2+t)$, since $D_tF=3W_T^2$ and $\mathbb E[W_T^2\mid\mathcal F_t]=W_t^2+t$ by the bracket
- $H_t=3W_T^2$, since $D_tF=3W_T^2$ already integrates against $dW_t$ without any conditioning
<!-- YW5zOjE= -->
> Chain rule: $D_tW_T^3=3W_T^2\mathbf 1_{[0,T]}(t)$; $W_T=W_t+(W_T-W_t)$ with an independent increment of variance $T-t$ gives $\mathbb E[W_T^2\mid\mathcal F_t]=W_t^2+T-t$. Check by Itô on $\mathbb E[W_T^3\mid\mathcal F_t]=W_t^3+3W_t(T-t)$: its $dW$ coefficient is $3W_t^2+3(T-t)$. Replacing $W_T$ by $W_t$ inside a square forgets the conditional variance; the unconditioned integrand is not adapted.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (a) Clark–Ocone; rules/09_representation-girsanov.md, Key concepts (Clark–Ocone, statement); BHOZ App. A (deck: "Clark--Ocone theorem")

Q: Let $W$ be a standard Brownian motion on $[0,T]$ with filtration $(\mathcal F_t)$ and $F=e^{W_T}$. Using Clark–Ocone, $F=\mathbb EF+\int_0^T\mathbb E[D_tF\mid\mathcal F_t]\,dW_t$, with $D_tF=e^{W_T}$ for $t\le T$, which representation is correct?
- $e^{W_T}=1+\int_0^Te^{W_t}\,dW_t$, since $e^{W_t}$ is the conditional expectation of $e^{W_T}$
- $e^{W_T}=e^{T/2}+\int_0^Te^{W_t-(T-t)/2}\,dW_t$, from $\mathbb E[e^{W_T-W_t}]=e^{-(T-t)/2}$
- $e^{W_T}=1+\int_0^Te^{W_t+(T-t)/2}\,dW_t$, from $\mathbb E[e^{W_T-W_t}]=e^{(T-t)/2}$
- $e^{W_T}=e^{T/2}+\int_0^Te^{W_t+(T-t)/2}\,dW_t$, from $\mathbb E[e^{W_T-W_t}]=e^{(T-t)/2}$
<!-- YW5zOjM= -->
> $\mathbb Ee^{W_T}=e^{T/2}$ and $\mathbb E[e^{W_T}\mid\mathcal F_t]=e^{W_t}e^{(T-t)/2}$. The martingale is $e^{W_t-t/2}$, not $e^{W_t}$, so the first option drops both Itô corrections; a constant term $1$ gives the wrong mean. Check with Itô: $d\bigl(e^{W_t+(T-t)/2}\bigr)=e^{W_t+(T-t)/2}dW_t$.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (a), Self-check question 1; BHOZ App. A (deck: "Exercise 2 (chaos and Clark--Ocone for $e^{W_T}$)")

Q: Let $X^x_T=x\exp((r-\tfrac12\sigma^2)T+\sigma W_T)$ with $x,\sigma,T>0$, $r\in\mathbb R$, $W$ a standard Brownian motion, and $\phi$ bounded measurable (e.g. a digital). Using $\partial_xX^x_T=X^x_T/x$, $D_tX^x_T=\sigma X^x_T$ for $t\le T$, and the duality $\mathbb E[\langle D G,u\rangle]=\mathbb E[G\,\delta(u)]$ with $\delta(\mathbf 1_{[0,T]})=W_T$, which Malliavin weight $\pi$ gives $\partial_x\mathbb E\phi(X^x_T)=\mathbb E[\phi(X^x_T)\pi]$?
- $\pi=\dfrac{W_T}{x\sigma T}$, from $\partial_xX_T=\frac1{x\sigma T}\int_0^TD_tX_T\,dt$ and duality with $u=\mathbf 1_{[0,T]}$
- $\pi=\dfrac{W_T}{\sigma T}$, from $\partial_xX_T=\frac1{\sigma T}\int_0^TD_tX_T\,dt$ and duality with $u=\mathbf 1_{[0,T]}$
- $\pi=\dfrac{W_T}{x\sigma^2T}$, from $\partial_xX_T=\frac1{x\sigma^2T}\int_0^TD_tX_T\,dt$ and duality with $u=\mathbf 1_{[0,T]}$
- $\pi=\dfrac{W_T-\sigma T}{x\sigma T}$, from $\partial_xX_T=\frac1{x\sigma T}\int_0^TD_tX_T\,dt$ and a Girsanov shift by $\sigma$
<!-- YW5zOjA= -->
> $\int_0^TD_tX_Tdt=\sigma TX_T=\sigma Tx\,\partial_xX_T$, so $\phi'(X_T)\partial_xX_T=\frac1{x\sigma T}\int_0^TD_t\phi(X_T)dt$, and duality with $u=\mathbf 1_{[0,T]}$ gives $\mathbb E[\phi(X_T)W_T]/(x\sigma T)$, with no derivative on $\phi$. Dropping $x$ ignores $\partial_xX_T=X_T/x$; the $\sigma^2$ version miscounts $D_tX_T$; no change of measure enters the weight under $\mathbb P$.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (a) Integration by parts for sensitivities, Self-check question 2; BHOZ App. A (deck: "Sensitivity by integration by parts", Example 1)

Q: Let $W$ be a standard Brownian motion on $[0,T]$, $W(h)=\int_0^Th\,dW$, and $u_t=W_T$ for $t\in[0,T]$ (constant in time, not adapted). Using the product rule $\delta(Fh)=F\,W(h)-\langle DF,h\rangle_{L^2[0,T]}$ with $F=W_T$, $h=\mathbf 1_{[0,T]}$, what is the Skorokhod integral $\delta(u)$?
- $\delta(u)=W_T^2$, since $u$ is constant in $t$ and $\delta$ acts like $W_T\int_0^TdW_t$
- $\delta(u)=W_T^2-\tfrac12T$, since the correction is the Stratonovich half of $\langle DF,h\rangle$
- $\delta(u)=W_T^2-T$, since $D_tW_T=\mathbf 1_{[0,T]}(t)$ and $\langle DF,h\rangle=\int_0^T1\,dt=T$
- $\delta(u)=W_T^2+T$, since $D_tW_T=\mathbf 1_{[0,T]}(t)$ and $\langle DF,h\rangle=\int_0^T1\,dt=T$
<!-- YW5zOjI= -->
> $W(h)=W_T$ and $\langle DW_T,\mathbf 1\rangle=T$, so $\delta(u)=W_T^2-T$, which has mean $0$ as every Skorokhod integral must (duality with $F=1$). The naive $W_T\int dW=W_T^2$ has mean $T$, which already shows it is not $\delta(u)$; the half-correction mixes in a Stratonovich convention that $\delta$ does not use.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (a) Skorokhod integral, Common pitfalls; BHOZ App. A (deck: "Exercise 1 (Skorokhod integral of an anticipating process)")

## rough-paths

Q: Let $W$ be a $d$-dimensional standard Brownian motion, $W_{s,r}=W_r-W_s$, $\mathbb X^{\rm It\hat o}_{s,t}=\int_s^tW_{s,r}\otimes dW_r$ (Itô) and $\mathbb X^{\rm Strat}_{s,t}=\int_s^tW_{s,r}\otimes\circ dW_r$ (Stratonovich), with $I$ the $d\times d$ identity. Using $\int Y\circ dZ=\int Y\,dZ+\tfrac12\langle Y,Z\rangle$, what is $\mathbb X^{\rm Strat}_{s,t}-\mathbb X^{\rm It\hat o}_{s,t}$?
- $\tfrac12(t-s)I$, since $\langle W^i,W^j\rangle_{s,t}=\delta_{ij}(t-s)$; the antisymmetric parts (Lévy areas) agree
- $(t-s)I$, since $\langle W^i,W^j\rangle_{s,t}=\delta_{ij}(t-s)$; the antisymmetric parts (Lévy areas) agree
- $\tfrac12(t-s)(\mathbf 1\mathbf 1^\top-I)$, since only the cross terms $i\ne j$ carry a correction; the diagonals agree
- $0$, since $\langle W^i,W^j\rangle_{s,t}$ vanishes for $i\ne j$ and the diagonal is fixed by $\tfrac12(W^i_{s,t})^2$
<!-- YW5zOjA= -->
> Entrywise, $\int W^i_{s,r}\circ dW^j_r-\int W^i_{s,r}dW^j_r=\tfrac12\langle W^i,W^j\rangle_{s,t}=\tfrac12\delta_{ij}(t-s)$: a symmetric correction on the diagonal only, so the Lévy areas coincide. The cross brackets vanish (independent components), which is exactly why the correction is not on the off-diagonal; the diagonal of the Itô lift is $\tfrac12((W^i_{s,t})^2-(t-s))$, not $\tfrac12(W^i_{s,t})^2$.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (b) Brownian lifts, Self-check question 3; Friz–Hairer (FH) Ch. 3 "Brownian motion as a rough path" (deck: "Brownian motion as a rough path (FH \S3.2--3.3)")

Q: Let $W$ be a $d$-dimensional standard Brownian motion, $W_{s,t}=W_t-W_s$, $\mathbb X^{\rm It\hat o}_{s,t}=\int_s^tW_{s,r}\otimes dW_r$, $I$ the identity, and call a rough path $(W,\mathbb X)$ geometric iff $\mathrm{Sym}(\mathbb X_{s,t})=\tfrac12W_{s,t}\otimes W_{s,t}$. Using Itô's product rule on $W^i_{s,\cdot}W^j_{s,\cdot}$, what is $\mathrm{Sym}(\mathbb X^{\rm It\hat o}_{s,t})$ and is the Itô lift geometric?
- $\mathrm{Sym}(\mathbb X^{\rm It\hat o}_{s,t})=\tfrac12W_{s,t}\otimes W_{s,t}$, so the Itô lift is geometric, as Chen's relation holds for it
- $\mathrm{Sym}(\mathbb X^{\rm It\hat o}_{s,t})=\tfrac12\bigl(W_{s,t}\otimes W_{s,t}+(t-s)I\bigr)$, so the Itô lift is not geometric
- $\mathrm{Sym}(\mathbb X^{\rm It\hat o}_{s,t})=W_{s,t}\otimes W_{s,t}-(t-s)I$, so the Itô lift is not geometric, missing a factor $\tfrac12$
- $\mathrm{Sym}(\mathbb X^{\rm It\hat o}_{s,t})=\tfrac12\bigl(W_{s,t}\otimes W_{s,t}-(t-s)I\bigr)$, so the Itô lift is not geometric
<!-- YW5zOjM= -->
> Itô's product rule: $W^i_{s,t}W^j_{s,t}=\int W^i_{s,r}dW^j_r+\int W^j_{s,r}dW^i_r+\delta_{ij}(t-s)$, so the symmetric part of the Itô lift is $\tfrac12(W_{s,t}^{\otimes2}-(t-s)I)$; adding $\tfrac12(t-s)I$ (Stratonovich) restores geometricity. Chen's relation holds for both lifts, so it cannot decide geometricity; the $+(t-s)I$ sign is the Stratonovich-to-Itô conversion run backwards.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (b) Rough path, Brownian lifts; Friz–Hairer (FH) Ch. 2 "The space of rough paths", Ch. 3 (deck: "Rough paths and Chen's relation (FH Def.~2.1)")

## fbm

Q: Let $B^H$ be a fractional Brownian motion with Hurst index $H\in(0,1)$, so $\mathbb E(B^H_t-B^H_s)^2=|t-s|^{2H}$, and $V_n=\sum_{k=0}^{n-1}(B^H_{(k+1)/n}-B^H_{k/n})^2$ on $[0,1]$. What is $\mathbb EV_n$, and what does it imply for $H\ne\tfrac12$?
- $\mathbb EV_n=n^{2H-1}$, so $V_n\to\infty$ for $H>\tfrac12$ and $V_n\to0$ for $H<\tfrac12$; the quadratic variation exists only at $H=\tfrac12$
- $\mathbb EV_n=n^{1-H}$, so $V_n\to\infty$ for every $H<1$; fBm has infinite quadratic variation and is never a semimartingale for $H\ne\tfrac12$
- $\mathbb EV_n=n^{1-2H}$, so $V_n\to0$ for $H>\tfrac12$ (zero QV with infinite variation) and $V_n\to\infty$ for $H<\tfrac12$
- $\mathbb EV_n=n^{-2H}$, so $V_n\to0$ for every $H\in(0,1)$; fBm has zero quadratic variation and is a finite-variation process
<!-- YW5zOjI= -->
> Each of the $n$ increments has variance $n^{-2H}$, so $\mathbb EV_n=n\cdot n^{-2H}=n^{1-2H}$ (the deck's table matches this to three digits). For $H>\tfrac12$ the QV vanishes while the paths, being only $C^{H-}$, have infinite variation — impossible for a continuous semimartingale; for $H<\tfrac12$ the QV blows up. The $n^{2H-1}$ option inverts the exponent; $n^{-2H}$ forgets the number of terms.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (c), Self-check question 5; BHOZ 1.8 (deck: "$p$-variation index of fBm (BHOZ \S1.8)", "Numerical verification (c): fractional BM")

Q: Let $B^H$ be a fractional Brownian motion, $H\in(0,1)$, with covariance $\mathbb EB^H_sB^H_t=\tfrac12(s^{2H}+t^{2H}-|t-s|^{2H})$, and $\rho(n)=\mathbb E[B^H_{1}(B^H_{n+1}-B^H_n)]$ the correlation of unit increments at lag $n\ge1$. Expanding $\rho(n)=\tfrac12((n+1)^{2H}-2n^{2H}+(n-1)^{2H})$ for large $n$, which asymptotics and conclusion hold?
- $\rho(n)\sim H(2H-1)n^{2H-1}$, so $\sum_n\rho(n)=\infty$ iff $H\ge0$, and every fBm has long memory
- $\rho(n)\sim H(2H-1)n^{2H-2}$, so $\sum_n\rho(n)=\infty$ iff $H>\tfrac12$ (long-range dependence), with $\rho<0$ for $H<\tfrac12$
- $\rho(n)\sim(2H-1)n^{2H-2}$, so $\sum_n\rho(n)=\infty$ iff $H<\tfrac12$ (long-range dependence), with $\rho>0$ for $H<\tfrac12$
- $\rho(n)\sim H(2H-1)n^{2H-2}$, so $\sum_n\rho(n)=\infty$ iff $H<\tfrac12$ (long-range dependence), with $\rho<0$ for $H<\tfrac12$
<!-- YW5zOjE= -->
> $\rho(n)=\tfrac12n^{2H}g(1/n)$ with $g(x)=(1+x)^{2H}-2+(1-x)^{2H}=2H(2H-1)x^2+O(x^4)$, so $\rho(n)\sim H(2H-1)n^{2H-2}$. The series $\sum n^{2H-2}$ diverges iff $2H-2\ge-1$, i.e. $H\ge\tfrac12$, and at $H=\tfrac12$ the coefficient vanishes: long memory iff $H>\tfrac12$. For $H<\tfrac12$ the increments are negatively correlated and summable — the opposite of long memory.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (c); BHOZ 1.3–1.4 (deck: "Correlated increments and long memory (BHOZ \S1.3--1.4)", Exercise 4)

## g-expectation

Q: Let $0<\underline\sigma\le\overline\sigma$, $G(a)=\tfrac12(\overline\sigma^2a^+-\underline\sigma^2a^-)$, $X$ a G-normal variable, and $u(t,x)=\hat{\mathbb E}\varphi(x+\sqrt tX)$, which solves the G-heat equation $u_t=G(u_{xx})$, $u(0,\cdot)=\varphi$. For $\varphi(x)=x^2$, try $u=x^2+ct$; what is $u$?
- $u(t,x)=x^2+\underline\sigma^2t$, since $u_{xx}=2>0$ selects the lower volatility $\underline\sigma$ in $G$
- $u(t,x)=x^2+\tfrac12(\overline\sigma^2+\underline\sigma^2)t$, averaging over the volatility interval
- $u(t,x)=x^2+\tfrac12\overline\sigma^2t$, since $G(2)=\tfrac12\overline\sigma^2$ for any positive argument of $G$
- $u(t,x)=x^2+\overline\sigma^2t$, since $u_{xx}=2>0$ gives $G(2)=\tfrac12\overline\sigma^2\cdot2=\overline\sigma^2$
<!-- YW5zOjM= -->
> With $u=x^2+ct$: $u_t=c$ and $G(u_{xx})=G(2)=\tfrac12\overline\sigma^2\cdot2=\overline\sigma^2$, so $c=\overline\sigma^2$: a convex payoff is priced at the top volatility, the classical heat solution with $\overline\sigma$. Forgetting that $a=2$ multiplies $\tfrac12\overline\sigma^2$ gives half the answer; the lower volatility is selected only for concave payoffs; $\hat{\mathbb E}$ is a supremum, not an average.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (d) G-normal, Self-check question 6; Peng (PE) Ch. 2 (deck: "Convex payoffs (Peng Prop.~2.2.15)")

Q: Let $0<\underline\sigma<\overline\sigma$, $G(a)=\tfrac12(\overline\sigma^2a^+-\underline\sigma^2a^-)$, and $X$ G-normal under the sublinear expectation $\hat{\mathbb E}$, so $\hat{\mathbb E}\varphi(x+\sqrt tX)$ solves $u_t=G(u_{xx})$. Solving with $\varphi(x)=x^2$ and $\varphi(x)=-x^2$ at $t=1$, $x=0$, what are $\hat{\mathbb E}[X^2]$ and $\hat{\mathbb E}[-X^2]$?
- $\hat{\mathbb E}[X^2]=\overline\sigma^2$ and $\hat{\mathbb E}[-X^2]=-\underline\sigma^2$, so $\hat{\mathbb E}[-X^2]\ne-\hat{\mathbb E}[X^2]$
- $\hat{\mathbb E}[X^2]=\overline\sigma^2$ and $\hat{\mathbb E}[-X^2]=-\overline\sigma^2$, so $\hat{\mathbb E}$ is linear on $\pm X^2$
- $\hat{\mathbb E}[X^2]=\underline\sigma^2$ and $\hat{\mathbb E}[-X^2]=-\overline\sigma^2$, so $\hat{\mathbb E}[-X^2]\ne-\hat{\mathbb E}[X^2]$
- $\hat{\mathbb E}[X^2]=\overline\sigma^2$ and $\hat{\mathbb E}[-X^2]=\underline\sigma^2-\overline\sigma^2$, from subadditivity
<!-- YW5zOjA= -->
> $u=-x^2+ct$ gives $c=G(-2)=-\tfrac12\underline\sigma^2\cdot2=-\underline\sigma^2$. So the upper expectation of $X^2$ is $\overline\sigma^2$ and $-\hat{\mathbb E}[-X^2]=\underline\sigma^2$ is the lower one: the gap $\overline\sigma^2-\underline\sigma^2$ is the volatility uncertainty. Treating $\hat{\mathbb E}$ as linear is the pitfall; subadditivity gives only $\hat{\mathbb E}[X^2]+\hat{\mathbb E}[-X^2]\ge0$, not a value.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (d), Common pitfalls (G-expectation); Peng (PE) Ch. 1–2 (deck: "Example 4 (d): $G$-normal expectations")
