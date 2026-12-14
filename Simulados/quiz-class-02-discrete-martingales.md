---
quiz: "Class 02 — Discrete-time martingales: derivations"
tags:
  doob-decomposition: "Martingale transforms and the Doob decomposition"
  optional-stopping: "Optional stopping"
  inequalities: "Upcrossing, maximal and concentration inequalities"
  convergence: "Convergence, closure and backward martingales"
---

## doob-decomposition

Q: Let $M$ be a square-integrable martingale on $(\Omega,\mathcal F,(\mathcal F_n)_{n\ge0},\mathbb P)$ with $M_0=0$, and $\Delta M_k=M_k-M_{k-1}$. In the Doob decomposition $M_n^2=N_n+A_n$ ($N$ a martingale, $A$ predictable, $A_0=0$), what is $A_n$?
- $\sum_{k\le n}(\Delta M_k)^2$, the realised square function, since $M_n^2-\sum_{k\le n}(\Delta M_k)^2$ is a martingale
- $\sum_{k\le n}\mathbb E[(\Delta M_k)^2\mid\mathcal F_{k-1}]$, since the cross term $2M_{k-1}\Delta M_k$ has conditional mean $0$
- $\sum_{k\le n}\mathbb E[(\Delta M_k)^2\mid\mathcal F_{k}]$, from $\mathbb E[M_k^2-M_{k-1}^2\mid\mathcal F_{k}]=\mathbb E[(\Delta M_k)^2\mid\mathcal F_{k}]$
- $\sum_{k\le n}2M_{k-1}\Delta M_k$, from expanding $M_k^2-M_{k-1}^2=2M_{k-1}\Delta M_k+(\Delta M_k)^2$ and keeping the cross term
<!-- YW5zOjE= -->
> $A_n=\sum_{k\le n}\mathbb E[X_k-X_{k-1}\mid\mathcal F_{k-1}]$ with $X=M^2$, and $M_k^2-M_{k-1}^2=2M_{k-1}\Delta M_k+(\Delta M_k)^2$ where the cross term has zero conditional mean. This is $\langle M\rangle_n$. The realised sum $[M]_n$ also makes $M^2-[M]$ a martingale but is not predictable, so it is not the Doob compensator (uniqueness needs predictability); conditioning on $\mathcal F_k$ just returns $[M]$; $\sum 2M_{k-1}\Delta M_k$ is the martingale part.
> Ref: rules/02_discrete-martingales.md, Key concepts (Doob decomposition); Resnick 10.4–10.15

Q: Let $S_n=\sum_{k\le n}\xi_k$ be a simple random walk ($\xi_k=\pm1$ iid fair, $S_0=0$) with natural filtration $(\mathcal F_n)$. In the Doob decomposition $|S_n|=M_n+A_n$, what is the predictable increasing part $A_n$?
- $A_n=0$: $x\mapsto|x|$ applied to a martingale gives a martingale by conditional Jensen
- $A_n=n$: each step changes $|S|$ by exactly one unit, so $\mathbb E\bigl[|S_k|-|S_{k-1}|\bigr]=1$
- $A_n=\sum_{k\le n}\mathbf 1_{\{S_k=0\}}$: $|S|$ is pushed up only by the visits of the walk to zero
- $A_n=\sum_{k\le n}\mathbf 1_{\{S_{k-1}=0\}}$: the conditional drift of $|S|$ is positive only at $0$
<!-- YW5zOjM= -->
> If $S_{k-1}\ne0$, $|S_k|-|S_{k-1}|=\pm1$ with equal probability, mean $0$; if $S_{k-1}=0$, $|S_k|=1$ surely. So $A$ counts visits to $0$ strictly before time $n$ — a discrete local time (Unit 13's Tanaka formula). Jensen makes $|S|$ a submartingale, not a martingale; the visits up to time $k$ give an adapted but non-predictable process; $|S_k|-|S_{k-1}|$ is $\pm1$, not $+1$.
> Ref: rules/02_discrete-martingales.md, Key concepts (Doob decomposition) and Self-check 1

## optional-stopping

Q: A simple random walk $X$ starts at $j_0$ with $0<j_0<N$ and $\nu=\inf\{n:X_n\in\{0,N\}\}$. Using the martingale $X_n^2-n$, which value of $\mathbb E\nu$ and which justification are correct?
- $j_0(N-j_0)$, by optional stopping at $\nu$ directly, which is valid because $\nu<\infty$ a.s.
- $Nj_0$, since $\mathbb E X_\nu^2=N^2(1-p)$ with ruin probability $p=1-j_0/N$ and $\mathbb E[X_\nu^2-\nu]=0$
- $j_0(N-j_0)$, by bounded stopping at $\nu\wedge n$, then DCT as $|X_{\nu\wedge n}|\le N$ and MCT for $\nu\wedge n$
- $Nj_0+j_0^2$, by bounded stopping at $\nu\wedge n$, then DCT as $|X_{\nu\wedge n}|\le N$ and MCT for $\nu\wedge n$
<!-- YW5zOjI= -->
> Bounded OST gives $\mathbb E X^2_{\nu\wedge n}=j_0^2+\mathbb E[\nu\wedge n]$; the left side converges by dominated convergence to $\mathbb E X_\nu^2=N^2(1-p)=Nj_0$, the right by monotone convergence, so $\mathbb E\nu=Nj_0-j_0^2$. "$\nu<\infty$ a.s." alone never justifies OST: with the upper barrier removed, $\nu_0<\infty$ a.s. yet $\mathbb E X_{\nu_0}=0\ne j_0$. The other two values forget the starting term $j_0^2$ or flip its sign.
> Ref: rules/02_discrete-martingales.md, Key concepts (Optional stopping) and Self-check 7; deck class 02, Worked example 3 (Resnick §10.9.1, §10.17 Ex. 14)

Q: In the doubling strategy, fair tosses $\xi_k=\pm1$ are bet with stakes $H_k=2^{k-1}$ until the first win at $\tau$, giving $M_n=(H\cdot S)_n$ and $M_\tau=1$ a.s. Why does $\mathbb E M_\tau=1\ne0=\mathbb E M_0$ not contradict optional stopping?
- $|M_{\tau\wedge N}|=2^N-1$ on $\{\tau>N\}$, an event of probability $2^{-N}$: the stopped family is not UI
- $\tau$ is not a stopping time: whether the first win has occurred by time $n$ depends on the future tosses
- $\mathbb E\tau=\infty$ for the waiting time of the first win, so $\mathbb E\tau<\infty$ fails and stopping is not allowed
- $M$ is not a martingale: the stakes $H_k=2^{k-1}$ are unbounded, so $H\cdot S$ fails to be a martingale
<!-- YW5zOjA= -->
> Each $H_k$ is a bounded predictable constant, so $M$ is a martingale, and $\tau$ is a geometric stopping time with $\mathbb E\tau=2$. Bounded OST gives $\mathbb E M_{\tau\wedge N}=0$ for every $N$. What fails is uniform integrability: the loss $2^N-1$ on an event of probability $2^{-N}$ carries mass $\to1$, exactly the non-UI pattern $n\mathbf 1_{(0,1/n)}$. The criterion "$\mathbb E\tau<\infty$ and bounded increments" fails through the increments, not through $\tau$.
> Ref: rules/02_discrete-martingales.md, Key concepts (Optional stopping) and Code patterns; deck class 02, Worked example 2 (Resnick §10.17 Ex. 23)

## inequalities

Q: Let $X\ge0$ be a submartingale, $X^*=\max_{k\le n}X_k$, $p>1$, and assume $\lambda\mathbb P(X^*\ge\lambda)\le\mathbb E[X_n\mathbf 1_{\{X^*\ge\lambda\}}]$. With the layer-cake formula and Tonelli, which chain proves $\|X^*\|_p\le\frac{p}{p-1}\|X_n\|_p$?
- $\mathbb E(X^*)^p\le p\,\mathbb E[X_n(X^*)^{p-1}]\le p\|X_n\|_p\|X^*\|_p^{p-1}$, using Hölder with exponents $(p,\frac{p}{p-1})$
- $\mathbb E(X^*)^p\le\frac{1}{p-1}\mathbb E[X_n(X^*)^{p-1}]\le\frac{1}{p-1}\|X_n\|_p\|X^*\|_p^{p-1}$, Hölder with $(p,\frac{p}{p-1})$
- $\mathbb E(X^*)^p\le\frac{p}{p-1}\mathbb E[X_n(X^*)^{p-1}]\le\frac{p}{p-1}\|X_n\|_p\|X^*\|_p^{p-1}$, Hölder with $(p,\frac{p}{p-1})$
- $\mathbb E(X^*)^p\le\frac{p}{p-1}\mathbb E[X_n(X^*)^{p-1}]\le\frac{p}{p-1}\|X_n\|_p\|X^*\|_p^{p}$, using Hölder with exponents $(p,p)$
<!-- YW5zOjI= -->
> $\mathbb E(X^*)^p=\int_0^\infty p\lambda^{p-1}\mathbb P(X^*\ge\lambda)d\lambda\le\mathbb E\bigl[X_n\int_0^{X^*}p\lambda^{p-2}d\lambda\bigr]=\frac p{p-1}\mathbb E[X_n(X^*)^{p-1}]$; Hölder with conjugate exponents $p$ and $p/(p-1)$ gives $\|(X^*)^{p-1}\|_{p/(p-1)}=\|X^*\|_p^{p-1}$, and dividing (legitimate since $X^*\le\sum_kX_k\in L^p$) finishes. The constant $p$ forgets the integral of $\lambda^{p-2}$, $\frac1{p-1}$ forgets the factor $p$, and Hölder needs conjugate exponents.
> Ref: rules/02_discrete-martingales.md, Key concepts (Doob's maximal inequalities) and Proofs to write out

Q: Let $X$ be a submartingale, $a<b$, $Y=(X-a)^+$, $U_N$ the number of upcrossings of $[a,b]$ by $X$ up to $N$, and $H\in\{0,1\}$ the predictable "buy below $a$, sell above $b$" strategy. Which step yields $(b-a)\mathbb EU_N\le\mathbb EY_N-\mathbb EY_0$?
- $(b-a)U_N\le(H\cdot Y)_N$ and $\mathbb E((1-H)\cdot Y)_N\ge0$, so $\mathbb E(H\cdot Y)_N\le\mathbb EY_N-\mathbb EY_0$
- $(b-a)U_N\le(H\cdot Y)_N$ and $\mathbb E(H\cdot Y)_N=0$, because a transform of a submartingale is a martingale
- $(b-a)U_N\ge(H\cdot Y)_N$ and $\mathbb E((1-H)\cdot Y)_N\le0$, so $\mathbb E(H\cdot Y)_N\ge\mathbb EY_N-\mathbb EY_0$
- $(b-a)U_N\le(H\cdot X)_N$ with $H$ adapted, so $\mathbb E(H\cdot X)_N\le\mathbb EX_N-\mathbb EX_0$ by peeking ahead
<!-- YW5zOjA= -->
> Each completed upcrossing earns at least $b-a$ on $Y$ and an unfinished one loses nothing because $Y\ge0$; $(1-H)$ is a nonnegative bounded predictable process, so $(1-H)\cdot Y$ is a submartingale started at $0$; and $(H\cdot Y)_N+((1-H)\cdot Y)_N=Y_N-Y_0$. A transform of a submartingale is a submartingale, not a martingale (that would force $\mathbb EU_N=0$); the strategy must be predictable.
> Ref: rules/02_discrete-martingales.md, Key concepts (Upcrossing inequality) and Self-check 2

Q: Let $M$ be a martingale with $|M_k-M_{k-1}|\le c_k$ and $\mathbb E[e^{\theta\Delta M_k}\mid\mathcal F_{k-1}]\le e^{\theta^2c_k^2/2}$ (Hoeffding's lemma). After iterating and applying Chernoff, which bound on $\mathbb P(M_n-M_0\ge\lambda)$ does the optimal $\theta$ give?
- $\exp\bigl(-\lambda^2/\sum_{k\le n}c_k^2\bigr)$, at $\theta^*=\lambda/\sum_{k\le n}c_k^2$ in $e^{-\theta\lambda+\theta^2\sum c_k^2/2}$
- $\exp\bigl(-\lambda/(2\sum_{k\le n}c_k^2)\bigr)$, at $\theta^*=1/(2\sum_{k\le n}c_k^2)$ in $e^{-\theta\lambda+\theta^2\sum c_k^2/2}$
- $\exp\bigl(-\lambda^2/(2(\sum_{k\le n}c_k)^2)\bigr)$, at $\theta^*=\lambda/(\sum_{k\le n}c_k)^2$ after the iteration
- $\exp\bigl(-\lambda^2/(2\sum_{k\le n}c_k^2)\bigr)$, at $\theta^*=\lambda/\sum_{k\le n}c_k^2$ in $e^{-\theta\lambda+\theta^2\sum c_k^2/2}$
<!-- YW5zOjM= -->
> Iterating the conditional bound by the tower property gives $\mathbb E e^{\theta(M_n-M_0)}\le e^{\theta^2\sum c_k^2/2}$; Markov gives $e^{-\theta\lambda+\theta^2\sum c_k^2/2}$, minimised at $\theta^*=\lambda/\sum c_k^2$ with value $e^{-\lambda^2/(2\sum c_k^2)}$. Dropping the $\frac12$ is the evaluation slip; $(\sum c_k)^2$ is what you get by bounding the increments jointly instead of iterating conditionally — a valid but weaker bound, not the one derived; the linear exponent comes from a wrong $\theta^*$.
> Ref: rules/02_discrete-martingales.md, Key concepts (Azuma–Hoeffding) and Self-check 6

## convergence

Q: Let $Y_i$ be iid with $\mathbb P(Y_i=\frac12)=\mathbb P(Y_i=\frac32)=\frac12$ and $X_n=\prod_{i\le n}Y_i$, a nonnegative martingale with $\mathbb EX_n=1$. What is its a.s. limit, and why?
- $X_\infty$ with $\mathbb EX_\infty=1$: a nonnegative martingale converges a.s. and in $L^1$, being bounded in $L^1$
- $X_\infty=0$ a.s.: $\frac1n\log X_n\to\mathbb E\log Y_1=\frac12\log\frac34<0$ by the SLLN, so $X$ is not UI
- No a.s. limit: $\mathbb E\log Y_1=\log\mathbb EY_1=0$, so $\log X_n$ is a driftless walk that keeps oscillating
- $X_\infty=1$ a.s.: the martingale property and the SLLN force $X_n\to\mathbb EY_1^n=1$ along almost every path
<!-- YW5zOjE= -->
> A nonnegative martingale converges a.s.; the SLLN on $\log X_n=\sum\log Y_i$ with $\mathbb E\log Y_1=\frac12\log\frac34<0$ forces $\log X_n\to-\infty$, so $X_\infty=0$ and $\mathbb EX_\infty=0<1$: the family is not UI and Fatou's inequality is strict. $L^1$-boundedness gives a.s. convergence, not $L^1$ convergence; and Jensen gives $\mathbb E\log Y_1<\log\mathbb EY_1=0$, strictly.
> Ref: rules/02_discrete-martingales.md, Key concepts ($L^p$ convergence and UI) and Self-check 4; deck class 02, Worked example 4 (Resnick §10.17 Ex. 28)

Q: A Pólya urn starts with one red and one black ball; at each step a ball is drawn and returned with one more of its colour. With $r$ red balls among $t$ after $n$ draws ($t=n+2$) and $R_n=r/t$, which computation and limit are correct?
- $\mathbb E[R_{n+1}\mid\mathcal F_n]=\frac{r(r+1)+(t-r)r}{t(t+1)}=\frac rt$; $R_n\to R_\infty\sim\mathrm{Unif}[0,1]$ a.s. and in $L^1$
- $\mathbb E[R_{n+1}\mid\mathcal F_n]=\frac{r(r+1)+(t-r)r}{t(t+1)}=\frac rt$; $R_n\to\frac12$ a.s. by the strong law of large numbers
- $\mathbb E[R_{n+1}\mid\mathcal F_n]=\frac{r+1}{t+1}\ge\frac rt$, a submartingale; $R_n\to R_\infty\in\{0,1\}$ a.s., each with probability $\frac12$
- $\mathbb E[R_{n+1}\mid\mathcal F_n]=\frac{r(r+1)+(t-r)r}{t(t+1)}=\frac rt$; $R_n\to R_\infty\sim\mathrm{Beta}(2,2)$ a.s. and in $L^1$
<!-- YW5zOjA= -->
> With probability $r/t$ the next fraction is $(r+1)/(t+1)$, otherwise $r/(t+1)$; the average is $r/t$. $R$ is a bounded martingale, so it converges a.s. and in $L^1$; the number of red additions after $n$ draws is uniform on $\{0,\dots,n\}$, so the limit is Beta$(1,1)=$ Uniform$[0,1]$. Draws are not independent, so no LLN to $\frac12$; the "rich get richer" absorption at $\{0,1\}$ would need a non-martingale reinforcement.
> Ref: rules/02_discrete-martingales.md, Key concepts (Pólya urn); deck class 02, Worked example 1 (Resnick §10.17 Ex. 17)

Q: Let $X_1,X_2,\dots$ be iid with $X_1\in L^1$, $S_n=\sum_{i\le n}X_i$, and $\mathcal G_{-n}=\sigma(S_n,S_{n+1},\dots)$. Which argument proves $S_n/n\to\mathbb EX_1$ a.s. by backward martingales?
- $S_n/n=\mathbb E[X_1\mid\sigma(X_1,\dots,X_n)]$, a forward martingale bounded in $L^1$; it converges a.s., to $\mathbb EX_1$ by Kolmogorov's 0–1 law
- $S_n/n=\mathbb E[X_1\mid\mathcal G_{-n}]$; backward convergence needs $\sup_n\mathbb E(S_n/n)^2<\infty$, so the proof requires $X_1\in L^2$
- $S_n/n=\mathbb E[X_1\mid\mathcal G_{-n}]$ converges to $\mathbb E[X_1\mid\bigcap_n\mathcal G_{-n}]$, which equals $X_1$ because $X_1=S_1$
- $S_n/n=\mathbb E[X_1\mid\mathcal G_{-n}]$ by exchangeability; it converges with only $X_1\in L^1$, to a tail-measurable, hence constant, limit
<!-- YW5zOjM= -->
> By symmetry $\mathbb E[X_i\mid\mathcal G_{-n}]$ is the same for $i\le n$ and sums to $S_n$. A reversed martingale $\mathbb E[X\mid\mathcal G_{-n}]$ with decreasing $\mathcal G$ converges a.s. and in $L^1$ with no UI or $L^2$ condition; the limit $L=\limsup S_n/n$ does not depend on any finite set of the $X_i$, so it is tail-measurable and a.s. constant by Kolmogorov's 0–1 law, and $L^1$ convergence gives $L=\mathbb EX_1$. With the forward filtration, $\mathbb E[X_1\mid\sigma(X_1,\dots,X_n)]=X_1$; $S_1$ is not in $\mathcal G_{-n}$ for $n\ge2$.
> Ref: rules/02_discrete-martingales.md, Key concepts (Backward martingales) and Self-check 5; Resnick 10.15
