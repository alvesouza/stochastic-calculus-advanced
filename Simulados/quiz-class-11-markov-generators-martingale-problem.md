---
quiz: "Class 11 — Markov Processes, Generators and the Martingale Problem: derivations"
tags:
  semigroups: "Semigroups, generators and resolvents"
  dynkin: "Dynkin's formula"
  martingale-problem: "The Stroock–Varadhan martingale problem"
  one-dim: "Scale, speed and stationary laws"
---

## semigroups

Q: Let $W$ be a one-dimensional Brownian motion with transition density $p_t(x,y)=(2\pi t)^{-1/2}e^{-(y-x)^2/2t}$, $\lambda>0$, and $R_\lambda f(x)=\int_0^\infty e^{-\lambda t}\mathbb E_xf(W_t)\,dt=\int r_\lambda(x,y)f(y)\,dy$. Which resolvent kernel $r_\lambda$ is correct, and which equation does $R_\lambda f$ solve for $f\in C_0$?
- $r_\lambda(x,y)=\frac1{\sqrt\lambda}e^{-\sqrt\lambda|y-x|}$, and $(\lambda-\frac{d^2}{dx^2})R_\lambda f=f$, the generator of BM being $\frac{d^2}{dx^2}$
- $r_\lambda(x,y)=\frac1{\sqrt{2\lambda}}e^{-\sqrt{2\lambda}|y-x|}$, and $(\lambda-\tfrac12\frac{d^2}{dx^2})R_\lambda f=f$, i.e. $R_\lambda=(\lambda-L)^{-1}$
- $r_\lambda(x,y)=\frac1{2\sqrt{2\lambda}}e^{-\sqrt{2\lambda}|y-x|}$, and $(\lambda-\tfrac12\frac{d^2}{dx^2})R_\lambda f=f$, i.e. $R_\lambda=(\lambda-L)^{-1}$
- $r_\lambda(x,y)=\frac1{\sqrt{2\lambda}}e^{-\sqrt{2\lambda}|y-x|}$, and $(\lambda+\tfrac12\frac{d^2}{dx^2})R_\lambda f=f$, i.e. $R_\lambda=(\lambda+L)^{-1}$
<!-- YW5zOjE= -->
> $\int_0^\infty e^{-\lambda t}(2\pi t)^{-1/2}e^{-r^2/2t}dt=e^{-r\sqrt{2\lambda}}/\sqrt{2\lambda}$. Check: with $a=\sqrt{2\lambda}$, $g(r)=e^{-a|r|}/a$ has $\tfrac12g''=\lambda g$ off $0$ and a jump $-2$ in $g'$ at $0$, so $(\lambda-\tfrac12\partial^2)g=\delta$: $R_\lambda=(\lambda-L)^{-1}$ with $L=\tfrac12\frac{d^2}{dx^2}$. The first option is the resolvent of BM run at double speed (generator $\frac{d^2}{dx^2}$), the classic dropped $\tfrac12$; halving the kernel loses mass ($\lambda R_\lambda1$ must be $1$); the $+$ sign has no positive solution.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (Feller semigroups); Le Gall (LG) 6.2 (deck: "Example 1 (Le Gall \S6.1--6.2): resolvent and generator of BM --- problem")

Q: Let $(Q_t)$ be a Feller semigroup on $C_0(E)$ with generator $L$, $f\in D(L)$, $\lambda>0$ and $R_\lambda f=\int_0^\infty e^{-\lambda t}Q_tf\,dt$. Using $\frac{d}{dt}Q_tf=Q_tLf$ and integrating by parts in $t$, which identity follows?
- $R_\lambda Lf=\lambda R_\lambda f+f$, so $R_\lambda(\lambda+L)f=f$ and $R_\lambda=(\lambda+L)^{-1}$ on $D(L)$
- $R_\lambda Lf=R_\lambda f-\lambda f$, so $R_\lambda(1-L)f=\lambda f$ and $R_\lambda=\lambda(1-L)^{-1}$ on $D(L)$
- $R_\lambda Lf=\lambda R_\lambda f$, so $R_\lambda(\lambda-L)f=0$ and $R_\lambda$ annihilates the range of $\lambda-L$
- $R_\lambda Lf=\lambda R_\lambda f-f$, so $R_\lambda(\lambda-L)f=f$ and $R_\lambda=(\lambda-L)^{-1}$ on $D(L)$
<!-- YW5zOjM= -->
> $R_\lambda Lf=\int_0^\infty e^{-\lambda t}\frac{d}{dt}Q_tf\,dt=[e^{-\lambda t}Q_tf]_0^\infty+\lambda\int_0^\infty e^{-\lambda t}Q_tf\,dt=-f+\lambda R_\lambda f$, since $\|Q_tf\|\le\|f\|$ kills the boundary term at $\infty$ and $Q_0f=f$ gives $-f$ at $0$. Hence $R_\lambda(\lambda-L)f=f$; with $(\lambda-L)R_\lambda g=g$ (Le Gall Prop. 6.12) this makes $R_\lambda=(\lambda-L)^{-1}$. Dropping the boundary term gives the third option; a sign slip in the integration by parts gives the first.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (Feller semigroups) and Self-check 1; Le Gall (LG) 6.2 (deck: "Resolvent = inverse of $\lambda-L$ (Le Gall Prop.~6.12)")

Q: Let $N$ be a Poisson process of rate $\mu>0$ started at $x\in\mathbb Z$, with generator $Lf(x)=\mu(f(x+1)-f(x))$, $\lambda>0$, and $f$ bounded. Which formula gives the resolvent $R_\lambda f(x)=\int_0^\infty e^{-\lambda t}\mathbb E_xf(N_t)\,dt$?
- $R_\lambda f(x)=\sum_{k\ge0}\frac{\mu^k}{(\lambda+\mu)^{k+1}}f(x+k)$, from $\int_0^\infty e^{-(\lambda+\mu)t}\frac{(\mu t)^k}{k!}dt$
- $R_\lambda f(x)=\sum_{k\ge0}\frac{\mu^k}{(\lambda+\mu)^{k}}f(x+k)$, from $\int_0^\infty e^{-(\lambda+\mu)t}\frac{(\mu t)^k}{k!}dt$
- $R_\lambda f(x)=\sum_{k\ge0}\frac{\lambda^k}{(\lambda+\mu)^{k+1}}f(x+k)$, from $\int_0^\infty e^{-(\lambda+\mu)t}\frac{(\lambda t)^k}{k!}dt$
- $R_\lambda f(x)=\sum_{k\ge0}\frac{\mu^k}{\lambda^{k+1}}f(x+k)$, from $\int_0^\infty e^{-\lambda t}\frac{(\mu t)^k}{k!}dt$
<!-- YW5zOjA= -->
> $\mathbb E_xf(N_t)=\sum_ke^{-\mu t}\frac{(\mu t)^k}{k!}f(x+k)$ and $\int_0^\infty t^ke^{-(\lambda+\mu)t}dt=k!/(\lambda+\mu)^{k+1}$, giving $\frac{\mu^k}{(\lambda+\mu)^{k+1}}$: a geometric number of jumps before an independent exponential($\lambda$) clock rings, with total mass $\lambda R_\lambda1=1$. The second option loses the power $k+1$ (mass $\neq1/\lambda$); the last forgets the $e^{-\mu t}$ of the Poisson law and diverges for $\mu\ge\lambda$. Check: $(\lambda-L)R_\lambda f=f$ term by term.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (Feller semigroups, examples); Le Gall (LG) 6.2 (deck: "Exercise 4: resolvent of the Poisson process")

## dynkin

Q: Let $B$ be a $d$-dimensional Brownian motion from $x$ with $|x|<R$, $\tau=\inf\{t:|B_t|=R\}$, and $f(y)=|y|^2$ (modified outside the ball to lie in $C^2_c$). Applying Dynkin's formula with generator $\tfrac12\Delta$, what is $\mathbb E_x\tau$, and how is the step $\mathbb E_x\tau<\infty$ handled?
- $\mathbb E_x\tau=R^2-|x|^2$, independent of $d$, since $\mathbb E_x|B_\tau|^2=R^2$ in every dimension; Dynkin at $\tau$ directly
- $\mathbb E_x\tau=(R^2-|x|^2)/(2d)$, from $\Delta|y|^2=2d$; Dynkin at $\tau\wedge n$, then monotone convergence in $n$
- $\mathbb E_x\tau=d\,(R^2-|x|^2)$, from $\tfrac12\Delta|y|^2=1/d$; Dynkin at $\tau\wedge n$, then monotone convergence in $n$
- $\mathbb E_x\tau=(R^2-|x|^2)/d$, from $\tfrac12\Delta|y|^2=d$; Dynkin at $\tau\wedge n$, then monotone convergence in $n$
<!-- YW5zOjM= -->
> $\tfrac12\Delta|y|^2=\tfrac12\cdot2d=d$. Dynkin at the bounded time $\tau\wedge n$: $\mathbb E_x|B_{\tau\wedge n}|^2=|x|^2+d\,\mathbb E_x(\tau\wedge n)$; the left side is at most $R^2$, so $\mathbb E_x\tau<\infty$ by monotone convergence, and then bounded convergence gives $R^2=|x|^2+d\,\mathbb E_x\tau$. Using $\Delta$ instead of $\tfrac12\Delta$ halves the answer; the $d$-free answer forgets that $\mathcal Af=d$, not $1$. Applying Dynkin directly at $\tau$ presupposes $\mathbb E_x\tau<\infty$, which is what the localisation proves.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (Martingales from the generator) and Common pitfalls; Øksendal (OK) 7.4 (deck: "Example 2 (\O ksendal Example 7.4.2): exit time from a ball")

Q: Let $X$ be the Ornstein–Uhlenbeck process $dX=-\kappa X\,dt+\sigma dW$, $X_0=x$, with $\kappa,\sigma>0$, generator $\mathcal Af=-\kappa yf'+\tfrac12\sigma^2f''$, and $m(t)=\mathbb E_xX_t^2$. Applying Dynkin's formula to $f(y)=y^2$, which ODE and solution follow?
- $m'=-2\kappa m+\sigma^2$, so $m(t)=x^2e^{-2\kappa t}+\frac{\sigma^2}{2\kappa}(1-e^{-2\kappa t})$, tending to the stationary variance
- $m'=-2\kappa m+\tfrac12\sigma^2$, so $m(t)=x^2e^{-2\kappa t}+\frac{\sigma^2}{4\kappa}(1-e^{-2\kappa t})$, tending to the stationary variance
- $m'=-\kappa m+\sigma^2$, so $m(t)=x^2e^{-\kappa t}+\frac{\sigma^2}{\kappa}(1-e^{-\kappa t})$, tending to the stationary variance
- $m'=-2\kappa m$, so $m(t)=x^2e^{-2\kappa t}$, the $\tfrac12\sigma^2f''$ term vanishing in expectation as a martingale part
<!-- YW5zOjA= -->
> $\mathcal A(y^2)=-\kappa y\cdot2y+\tfrac12\sigma^2\cdot2=-2\kappa y^2+\sigma^2$, and Dynkin gives $m(t)=x^2+\int_0^t(-2\kappa m(s)+\sigma^2)ds$ (OU has all moments, so the localisation is harmless). The second option forgets that $f''=2$ cancels the $\tfrac12$; the third differentiates $y^2$ to $y$; the last confuses the generator's second-order term with the martingale $M^f$, which is what the formula removes. Limit: $\sigma^2/(2\kappa)$, the OU stationary variance.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (Martingales from the generator; One-dimensional diffusions) (deck: "Example 3: Ornstein--Uhlenbeck, generator and stationary law")

## martingale-problem

Q: Let $\mathbb P$ solve the martingale problem for $\mathcal Af=\tfrac12\sum a_{ij}\partial_{ij}f+\sum b_i\partial_if$ from $x$, $X$ the coordinate process, $a=\sigma\sigma^\top$, and $M=X-X_0-\int_0^\cdot b(X_s)ds$. Using (localised) $f(y)=y_i$ and $f(y)=y_iy_j$, what is identified, and what remains to build a weak solution?
- $M$ is a continuous local martingale with $\langle M^i,M^j\rangle=\int_0^\cdot\tfrac12a_{ij}(X_s)ds$; $W$ is then read off as $\int\sigma^{-1}dM$ on the same probability space
- $M$ is a continuous local martingale with $\langle M^i,M^j\rangle=\int_0^\cdot\sigma_{ij}(X_s)ds$; this identifies $\sigma$ and so the driving $W$
- $M$ is a continuous local martingale with $\langle M^i,M^j\rangle=\int_0^\cdot a_{ij}(X_s)ds$; $W$ needs a representation, on an enlarged space if $\sigma$ is degenerate
- $M$ is a true martingale with $\langle M^i,M^j\rangle=\int_0^\cdot a_{ij}(X_s)ds$; $W$ is $\int\sigma^{-1}dM$, which always exists on the same space
<!-- YW5zOjI= -->
> $f=y_i$ gives $M^i$; $f=y_iy_j$ and Itô's product rule give $X^iX^j-\int(X^ib_j+X^jb_i+a_{ij})ds$ as a local martingale, whence $\langle M^i,M^j\rangle=\int a_{ij}(X)ds$ — the $\tfrac12$ in $\mathcal A$ is cancelled by $\partial_{ij}(y_iy_j)=1$ counted twice. Only $a=\sigma\sigma^\top$ is identified, never $\sigma$. If $\sigma$ is invertible, $W=\int\sigma^{-1}(X)dM$; otherwise one enlarges the space with an independent BM. Localisation is needed: $M$ is a local martingale in general.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (Martingale problem) and Common pitfalls; Karatzas–Shreve (KS) 5.4.B (deck: "Proof of 2 (1/2): identify the brackets")

Q: Let the martingale problem for $\mathcal A$ be well posed (exactly one solution $\mathbb P_x$ for each $x$), $X$ the coordinate process, $\tau$ a finite stopping time, and $\mathbb Q_\omega$ a regular conditional distribution of the shifted path $X_{\tau+\cdot}$ given $\mathcal F_\tau$. Which step proves the strong Markov property?
- For a.e. $\omega$, $\mathbb Q_\omega$ solves the martingale problem from $X_\tau(\omega)$, but uniqueness is only needed for deterministic times
- For a.e. $\omega$, $\mathbb Q_\omega$ solves the martingale problem from $X_\tau(\omega)$, so $\mathbb Q_\omega=\mathbb P_{X_\tau(\omega)}$ by uniqueness
- For a.e. $\omega$, $\mathbb Q_\omega$ has the same one-dimensional marginals as $\mathbb P_{X_\tau(\omega)}$, so $\mathbb Q_\omega=\mathbb P_{X_\tau(\omega)}$
- For a.e. $\omega$, $\mathbb Q_\omega$ solves the martingale problem from $X_0$, so $\mathbb Q_\omega=\mathbb P_{X_0}$ by uniqueness, as $\mathcal A$ is homogeneous
<!-- YW5zOjE= -->
> Optional sampling at $\tau$ shows that, conditionally on $\mathcal F_\tau$, $f(X_{\tau+t})-f(X_\tau)-\int_\tau^{\tau+t}\mathcal Af(X_s)ds$ is still a martingale, so $\mathbb Q_\omega$ solves the problem started at $X_\tau(\omega)$ (countably many $f$ suffice, giving one null set). Uniqueness then forces $\mathbb Q_\omega=\mathbb P_{X_\tau(\omega)}$, which is the strong Markov property. The starting point is $X_\tau$, not $X_0$. Equality of marginals is not what the martingale problem gives; the regular conditional probabilities carry the proof.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (Well-posedness ⇒ strong Markov) and Self-check 4; Karatzas–Shreve (KS) 5.4.C (deck: "Well-posedness $\Rightarrow$ strong Markov (KS Def.~5.4.15, Thm.~5.4.20)")

## one-dim

Q: Let $dX=b(X)dt+\sigma(X)dW$ on $(l,r)$ with $\sigma>0$, $c\in(l,r)$, $a<x<b'$ in $(l,r)$, and $\tau_y$ the hitting time of $y$. Which scale function and exit formula are correct?
- $p(x)=\int_c^x\exp(+\int_c^y\frac{2b}{\sigma^2}dz)dy$, and $\mathbb P_x(\tau_a<\tau_{b'})=\frac{p(b')-p(x)}{p(b')-p(a)}$, by optional stopping of $p(X)$
- $p(x)=\int_c^x\exp(-\int_c^y\frac{2b}{\sigma^2}dz)dy$, and $\mathbb P_x(\tau_a<\tau_{b'})=\frac{p(x)-p(a)}{p(b')-p(a)}$, by optional stopping of $p(X)$
- $p(x)=\int_c^x\exp(-\int_c^y\frac{2b}{\sigma^2}dz)dy$, and $\mathbb P_x(\tau_a<\tau_{b'})=\frac{p(b')-p(x)}{p(b')-p(a)}$, by optional stopping of $p(X)$
- $p(x)=\int_c^x\exp(-\int_c^y\frac{b}{\sigma^2}dz)dy$, and $\mathbb P_x(\tau_a<\tau_{b'})=\frac{p(b')-p(x)}{p(b')-p(a)}$, by optional stopping of $p(X)$
<!-- YW5zOjI= -->
> $\mathcal Ap=bp'+\tfrac12\sigma^2p''=0$ gives $p''/p'=-2b/\sigma^2$, so $p'=\exp(-\int2b/\sigma^2)$: the minus sign and the $2$ both come from solving this ODE. $p(X)$ is a bounded martingale up to the exit time of $(a,b')$, so $p(x)=q\,p(a)+(1-q)p(b')$ with $q=\mathbb P_x(\tau_a<\tau_{b'})$, i.e. $q=\frac{p(b')-p(x)}{p(b')-p(a)}$. The second option gives $\mathbb P_x(\tau_{b'}<\tau_a)$; the $+$ sign makes $p(X)$ a submartingale or supermartingale, not a local martingale.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (One-dimensional diffusions); Karatzas–Shreve (KS) 5.5.A–B (deck: "Scale and speed as natural coordinates")

Q: Let $X$ be the Ornstein–Uhlenbeck process $dX=-\kappa X\,dt+\sigma dW$ on $\mathbb R$, $\kappa,\sigma>0$. Computing the scale density $p'$ and the speed density $m=2/(\sigma^2p')$, which stationary law follows?
- $p'(x)=e^{\kappa x^2/\sigma^2}$, $m(x)\propto e^{-\kappa x^2/\sigma^2}$, so the stationary law is $N(0,\sigma^2/(2\kappa))$
- $p'(x)=e^{-\kappa x^2/\sigma^2}$, $m(x)\propto e^{\kappa x^2/\sigma^2}$, so there is no stationary law, $m$ not being integrable
- $p'(x)=e^{2\kappa x^2/\sigma^2}$, $m(x)\propto e^{-2\kappa x^2/\sigma^2}$, so the stationary law is $N(0,\sigma^2/(4\kappa))$
- $p'(x)=e^{\kappa x^2/\sigma^2}$, $m(x)\propto e^{-\kappa x^2/\sigma^2}$, so the stationary law is $N(0,\sigma^2/\kappa)$
<!-- YW5zOjA= -->
> $p'(x)=\exp(-\int_0^x\frac{2(-\kappa z)}{\sigma^2}dz)=e^{\kappa x^2/\sigma^2}$, so $m\propto e^{-\kappa x^2/\sigma^2}=e^{-x^2/(2\cdot\sigma^2/(2\kappa))}$: variance $\sigma^2/(2\kappa)$. Using $a=\sigma^2$ without the $\tfrac12$ of the generator changes the speed by a factor of $2$ in the exponent (the third option); reading the exponent $\kappa x^2/\sigma^2$ as $x^2/(\text{variance})$ forgets the $2$ in the Gaussian density (the last). Both boundaries $\pm\infty$ are natural, so $\int m<\infty$ does give stationarity.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (One-dimensional diffusions) and Common pitfalls; Øksendal (OK) 8 (deck: "Example 3 (b): the speed measure gives $N(0,\sigma^2/2\kappa)$")

Q: Let $r$ solve $dr=\kappa(\theta-r)dt+\sigma\sqrt r\,dW$ on $(0,\infty)$ with $\kappa,\theta,\sigma>0$ and $2\kappa\theta\ge\sigma^2$. Computing $p'(x)=\exp(-\int_c^x\frac{2\kappa(\theta-z)}{\sigma^2z}dz)$ and $m=2/(\sigma^2x\,p')$, which stationary law follows?
- Gamma with shape $\kappa\theta/\sigma^2$ and rate $\kappa/\sigma^2$, as $m(x)\propto x^{\kappa\theta/\sigma^2-1}e^{-\kappa x/\sigma^2}$
- Gamma with shape $2\kappa\theta/\sigma^2+1$ and rate $2\kappa/\sigma^2$, as $m(x)\propto x^{2\kappa\theta/\sigma^2}e^{-2\kappa x/\sigma^2}$
- Gamma with shape $2\kappa\theta/\sigma^2$ and rate $\kappa/\sigma^2$, as $m(x)\propto x^{2\kappa\theta/\sigma^2-1}e^{-\kappa x/\sigma^2}$
- Gamma with shape $2\kappa\theta/\sigma^2$ and rate $2\kappa/\sigma^2$, as $m(x)\propto x^{2\kappa\theta/\sigma^2-1}e^{-2\kappa x/\sigma^2}$
<!-- YW5zOjM= -->
> $\int\frac{2\kappa(\theta-z)}{\sigma^2z}dz=\frac{2\kappa\theta}{\sigma^2}\log x-\frac{2\kappa}{\sigma^2}x$, so $p'(x)\propto x^{-2\kappa\theta/\sigma^2}e^{2\kappa x/\sigma^2}$ and $m\propto x^{-1}\cdot x^{2\kappa\theta/\sigma^2}e^{-2\kappa x/\sigma^2}$: Gamma(shape $2\kappa\theta/\sigma^2$, rate $2\kappa/\sigma^2$), mean $\theta$. Forgetting the $1/x$ from $\sigma^2(x)=\sigma^2x$ in $m$ shifts the shape by $1$; dropping the $2$ of $2b/\sigma^2$ halves shape and rate. Under $2\kappa\theta\ge\sigma^2$ the boundary $0$ is not attained, so the normalised speed measure is the stationary law.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (One-dimensional diffusions) and Self-check 5 (deck: "Example 4: CIR --- speed measure and the boundary at $0$")
