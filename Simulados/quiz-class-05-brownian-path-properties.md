---
quiz: "Class 05 — Brownian Path Properties: derivations"
tags:
  reflection: "Reflection principle and passage times"
  markov: "Markov, strong Markov and optional stopping"
  path-regularity: "Nowhere differentiability and time inversion"
  quadratic-variation: "Quadratic variation of Brownian paths"
---

## reflection

Q: Let $W$ be a standard Brownian motion with $W_0=0$, $M_t=\max_{s\le t}W_s$, $\tau_a=\inf\{s:W_s=a\}$ for a level $a>0$, $b\le a$ a real number, and $\Phi$ the standard normal CDF. Applying the strong Markov property at $\tau_a$ and reflecting the post-$\tau_a$ path in the level $a$, what is $\mathbb P(M_t\ge a,\ W_t\le b)$?
- $1-\Phi\bigl((2b-a)/\sqrt t\bigr)$, reflecting the endpoint $b$ in the level $a$ after $\tau_a$
- $1-\Phi\bigl((2a-b)/\sqrt t\bigr)$, since after $\tau_a$ ending below $b$ maps to ending above $2a-b$
- $2\bigl(1-\Phi(a/\sqrt t)\bigr)\,\Phi(b/\sqrt t)$, taking $\{M_t\ge a\}$ and $\{W_t\le b\}$ as independent
- $2\bigl(1-\Phi(a/\sqrt t)\bigr)-\bigl(1-\Phi(b/\sqrt t)\bigr)$, removing the paths that end above $b$
<!-- YW5zOjE= -->
> On $\{\tau_a\le t\}$, $W_t-a=W'_{t-\tau_a}$ with $W'$ a Brownian motion independent of $\mathcal F_{\tau_a}$, so $(\tau_a,W')\overset d=(\tau_a,-W')$ and $\{W_t\le b\}$ is mapped to $\{W_t\ge2a-b\}$. Since $2a-b\ge a$, that event already forces $\tau_a\le t$, so the answer is $\mathbb P(W_t\ge2a-b)=1-\Phi((2a-b)/\sqrt t)$. The last option is the correct formula only when $b>a$ (then $\{W_t>b\}\subseteq\{M_t\ge a\}$); the product form ignores the strong dependence between the maximum and the endpoint, and the first option reflects the wrong point.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Reflection principle) and Common pitfalls; Karatzas–Shreve (KS) 2.6; Le Gall (LG) Thm. 2.21 (deck: "Reflection principle")

Q: Let $W$ be a standard Brownian motion from $0$, $a>0$ a level, $\tau_a=\inf\{t:W_t=a\}$, and $\Phi$ the standard normal CDF. Starting from $\mathbb P(\tau_a\le t)=2(1-\Phi(a/\sqrt t))$, which density $f$ of $\tau_a$ and which value of $\mathbb E\tau_a$ follow?
- $f(t)=\frac{2a}{\sqrt{2\pi t^3}}e^{-a^2/2t}$, and $\mathbb E\tau_a=\infty$ because $tf(t)\sim c\,t^{-1/2}$
- $f(t)=\frac{a}{\sqrt{2\pi t^3}}e^{-a^2/2t}$, and $\mathbb E\tau_a=a^2$ by Wald's identity for $W_t^2-t$
- $f(t)=\frac{1}{\sqrt{2\pi t}}e^{-a^2/2t}$, and $\mathbb E\tau_a=a^2$ by Wald's identity for $W_t^2-t$
- $f(t)=\frac{a}{\sqrt{2\pi t^3}}e^{-a^2/2t}$, and $\mathbb E\tau_a=\infty$ because $tf(t)\sim c\,t^{-1/2}$
<!-- YW5zOjM= -->
> $\frac{d}{dt}\bigl[-2\Phi(at^{-1/2})\bigr]=2\varphi(at^{-1/2})\cdot\frac a2t^{-3/2}$, which is the stated density: the chain rule produces the $\frac12$ that cancels the $2$ (the first option keeps the $2$ and integrates to $2$). For large $t$, $tf(t)\approx\frac{a}{\sqrt{2\pi}}t^{-1/2}$ is not integrable, so $\mathbb E\tau_a=\infty$ although $\tau_a<\infty$ a.s. Wald's identity $\mathbb E W_\tau^2=\mathbb E\tau$ needs $\mathbb E\tau<\infty$ (or a bounded stopped process), which fails here; applied anyway it gives the false value $a^2$.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Passage times) and Common pitfalls; Le Gall (LG) Cor. 2.22 (deck: "Joint law of $(B_t,S_t)$ and the law of $T_a$", in-class exercise 3)

Q: Let $W$ be a standard Brownian motion from $0$, $M_t=\max_{s\le t}W_s$, and take the reflection identity $\mathbb P(M_t\ge m,\ W_t\le w)=1-\Phi\bigl((2m-w)/\sqrt t\bigr)$ for $m\ge0$, $w\le m$, with $\Phi$ the standard normal CDF. Taking $-\partial_m\partial_w$ of this identity gives the joint density $f(m,w)$ of $(M_t,W_t)$; which density, and which law of $M_t-W_t$, follow?
- $f=\frac{(2m-w)}{\sqrt{2\pi t^3}}e^{-(2m-w)^2/2t}$, and $M_t-W_t\overset d=|W_t|$ by the symmetry of $f$ in $(m,\,m-w)$
- $f=\frac{2(2m-w)}{\sqrt{2\pi t}}e^{-(2m-w)^2/2t}$, and $M_t-W_t\overset d=|W_t|$ by the symmetry of $f$ in $(m,\,m-w)$
- $f=\frac{2(2m-w)}{\sqrt{2\pi t^3}}e^{-(2m-w)^2/2t}$, and $M_t-W_t\overset d=|W_t|$ by the symmetry of $f$ in $(m,\,m-w)$
- $f=\frac{2(2m-w)}{\sqrt{2\pi t^3}}e^{-(2m-w)^2/2t}$, and $M_t-W_t$ is independent of $M_t$ as $f$ factorises in $(m,\,m-w)$
<!-- YW5zOjI= -->
> With $x=(2m-w)/\sqrt t$: $\partial_w=\varphi(x)/\sqrt t$, and $\partial_m$ of that is $-x\varphi(x)\cdot2/t$, so $f=\frac{2(2m-w)}{t^{3/2}}\varphi(x)$; the factor $2$ comes from $\partial_m(2m)$ and the power $t^{3/2}$ from the two $t^{-1/2}$ factors (dropping either gives a function that does not integrate to $1$). In the variables $(m,y)$ with $y=m-w\ge0$, the density depends on $m+y$ only, so it is symmetric and $Y=M_t-W_t\overset d=M_t\overset d=|W_t|$; it does not factorise, so independence is false.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Reflection principle); Karatzas–Shreve (KS) Prop. 2.8.1; Le Gall (LG) (2.2) (deck: "Joint law of $(B_t,S_t)$", worked example 1)

## markov

Q: Let $W$ be a standard Brownian motion from $0$, $a,b>0$, and $\tau=\inf\{t:W_t\notin(-a,b)\}$. Using optional stopping for the martingales $W_t$ and $W_t^2-t$ (bounded convergence on $W_{t\wedge\tau}$, monotone convergence on $t\wedge\tau$), what are $\mathbb P(W_\tau=b)$ and $\mathbb E\tau$?
- $\mathbb P(W_\tau=b)=\frac{a}{a+b}$ and $\mathbb E\tau=ab$
- $\mathbb P(W_\tau=b)=\frac{b}{a+b}$ and $\mathbb E\tau=a^2-ab+b^2$
- $\mathbb P(W_\tau=b)=\frac{a}{a+b}$ and $\mathbb E\tau=(a+b)^2/4$
- $\mathbb P(W_\tau=b)=\frac{b}{a+b}$ and $\mathbb E\tau=ab$
<!-- YW5zOjA= -->
> $0=\mathbb E W_\tau=bp-a(1-p)$ gives $p=a/(a+b)$: the far barrier is the less likely one (the $\frac{b}{a+b}$ options swap the roles). Then $\mathbb E\tau=\mathbb E W_\tau^2=b^2\frac{a}{a+b}+a^2\frac{b}{a+b}=ab$. Plugging the swapped probability into the same second-moment step gives $\frac{a^3+b^3}{a+b}=a^2-ab+b^2$, a consistent but wrong derivation; $(a+b)^2/4$ is the value only for a start at the midpoint.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Passage times, exit from $(-a,b)$); Karatzas–Shreve (KS) 2.8 (deck: "BM on an interval")
> Similar: Karatzas–Shreve Problem 2.8.14 (deck: in-class exercise 1)

Q: Let $W$ be a standard Brownian motion from $0$, $a>0$, $\tau_a=\inf\{t:W_t=a\}$, $\lambda>0$, and $Z^\theta_t=\exp(\theta W_t-\theta^2t/2)$ for a real $\theta$. Which derivation of $\mathbb E[e^{-\lambda\tau_a}]$ is correct, hypotheses included?
- Take $\theta=-\sqrt{2\lambda}$; optional stopping holds for either root, giving $\mathbb E e^{-\lambda\tau_a}=e^{a\sqrt{2\lambda}}$
- Take $\theta=\sqrt{2\lambda}$; $0\le Z^\theta_{t\wedge\tau_a}\le e^{\theta a}$, so bounded convergence gives $e^{-a\sqrt{2\lambda}}$
- Take $\theta=\sqrt{\lambda}$; $0\le Z^\theta_{t\wedge\tau_a}\le e^{\theta a}$, so bounded convergence gives $e^{-a\sqrt{\lambda}}$
- Take $\theta=\sqrt{2\lambda}$; $\tau_a$ is a bounded stopping time, so optional stopping gives $e^{-a\sqrt{2\lambda}}$
<!-- YW5zOjE= -->
> We need $\theta^2/2=\lambda$, so $\theta=\pm\sqrt{2\lambda}$ (the option with $\sqrt\lambda$ drops the $2$). Only $\theta>0$ works: then $W_{t\wedge\tau_a}\le a$ bounds the stopped martingale by $e^{\theta a}$, and on $\{\tau_a=\infty\}$ it tends to $0$, so bounded convergence gives $\mathbb E[e^{\theta a-\lambda\tau_a}]=1$. With $\theta<0$ the stopped process is unbounded and the "answer" exceeds $1$, impossible for $\mathbb E e^{-\lambda\tau_a}$. $\tau_a$ is finite a.s. but not bounded.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Passage times) and Self-check question 3; Karatzas–Shreve (KS) 2.8 (deck: "Joint law of $(B_t,S_t)$ and the law of $T_a$")

Q: Let $W$ be a Brownian motion started at $x>0$ under $\mathbb P^x$, $T_0=\inf\{t:W_t=0\}$, $\Phi$ the standard normal CDF and $p_t(x,y)=(2\pi t)^{-1/2}e^{-(y-x)^2/2t}$. Reflecting each path after $T_0$, what is the density of $W_t$ on $\{T_0>t\}$ at $y>0$, and what does integrating it over $y>0$ give?
- $p_t(x,y)-p_t(x,-y)$, which integrates to $\mathbb P^x(T_0>t)=2(1-\Phi(x/\sqrt t))$
- $p_t(x,y)+p_t(x,-y)$, which integrates to $\mathbb P^x(T_0>t)=1$ for every $t$
- $p_t(x,y)\,(2\Phi(x/\sqrt t)-1)$, the free density times the survival probability
- $p_t(x,y)-p_t(x,-y)$, which integrates to $\mathbb P^x(T_0>t)=2\Phi(x/\sqrt t)-1$
<!-- YW5zOjM= -->
> A path from $x$ that hits $0$ and ends at $y>0$ corresponds, after reflection at $T_0$, to a path ending at $-y$; subtracting those gives $p_t(x,y)-p_t(x,-y)$. Integrating over $y>0$: $\mathbb P(x+\sqrt tZ>0)-\mathbb P(x+\sqrt tZ<0)=2\Phi(x/\sqrt t)-1$, a sub-probability. The $+$ version is the reflected (not absorbed) kernel, and $2(1-\Phi(x/\sqrt t))=\mathbb P^x(T_0\le t)$ is the complement. Multiplying by the survival probability wrongly assumes the endpoint and survival are independent.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Reflection principle); Karatzas–Shreve (KS) Problem 2.8.6 (deck: "BM on a half-line: absorbed and reflected")

## path-regularity

Q: In the Paley–Wiener–Zygmund proof, suppose a standard Brownian motion $W$ is differentiable at some $s\in[0,1]$ with $|W'(s)|<K$. Then for large $n$ there is $k\le n$ such that $m$ consecutive increments $W_{(j+1)/n}-W_{j/n}$, $j=k,\dots,k+m-1$, are each at most $CK/n$ in absolute value ($C$ a constant), and each increment is $N(0,1/n)$. Which $m$ makes the union bound over $k$ vanish, and why?
- $m=3$: $\mathbb P(|N(0,1/n)|\le CK/n)\le CK/\sqrt n$, so the bound is $n\,(CK/\sqrt n)^3\to0$
- $m=2$: $\mathbb P(|N(0,1/n)|\le CK/n)\le CK/\sqrt n$, so the bound is $n\,(CK/\sqrt n)^2\to0$
- $m=2$: $\mathbb P(|N(0,1/n)|\le CK/n)\le CK/n$, so the bound is $n\,(CK/n)^2\to0$ already
- $m=1$: $\mathbb P(|N(0,1/n)|\le CK/n)\le CK/\sqrt n$, so the bound is $CK/\sqrt n\to0$
<!-- YW5zOjA= -->
> A centred normal with standard deviation $n^{-1/2}$ has density at most $\sqrt n/\sqrt{2\pi}$, so the small-ball probability of radius $CK/n$ is $O(K/\sqrt n)$ (not $O(K/n)$: that treats the increment as if it had a bounded density on scale $1$). Independence of the $m$ increments and a union over $n$ values of $k$ give $n\cdot(CK/\sqrt n)^m=C^mK^mn^{1-m/2}$, which tends to $0$ only for $m\ge3$; $m=2$ gives a constant, and $m=1$ forgets the union over $k$, which is what turns "each fixed $s$" into "all $s$".
> Ref: rules/05_brownian-path-properties.md, Key concepts (Nowhere differentiability); Karatzas–Shreve (KS) Thm. 2.9.18 (deck: "PWZ proof, step 2", in-class exercise 4)

Q: Let $W$ be a standard Brownian motion, $X_0=0$ and $X_t=tW_{1/t}$ for $t>0$. Which argument correctly shows that $X$ is a Brownian motion and that $W_t/t\to0$ a.s. as $t\to\infty$?
- $\mathrm{Cov}(X_s,X_t)=st(\tfrac1s\vee\tfrac1t)=s\vee t$; $X$ is a Brownian motion run backwards in time, so $W_t/t=X_{1/t}\to0$
- $\mathrm{Cov}(X_s,X_t)=s\wedge t$; continuity at $0$ is automatic for any centred Gaussian process with this covariance, so $W_t/t\to0$
- $\mathrm{Cov}(X_s,X_t)=st(\tfrac1s\wedge\tfrac1t)=s\wedge t$; $X$ equals on $\mathbb Q_+$ a continuous modification, so $X_{1/t}=W_t/t\to0$
- $\mathrm{Cov}(X_s,X_t)=s\wedge t$; hence $\mathrm{Var}(W_t/t)=1/t\to0$, which gives $W_t/t\to0$ a.s. with no path argument at all
<!-- YW5zOjI= -->
> $\mathrm{Cov}(X_s,X_t)=st\,\mathbb E[W_{1/s}W_{1/t}]=st\min(1/s,1/t)=s\wedge t$, so $X$ is a pre-Brownian motion, continuous on $(0,\infty)$. Continuity at $0$ is the real step: a pre-Brownian motion has a continuous modification, which agrees with $X$ on $\mathbb Q_+$ a.s. and hence on $(0,\infty)$, so $X_t\to0$ as $t\downarrow0$. A covariance alone never gives path continuity (any modification has the same covariance), and variance going to $0$ gives convergence in $L^2$, not a.s.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Blumenthal 0-1 law, time inversion); Le Gall (LG) Prop. 2.5 (deck: "Invariances")
> Similar: Le Gall Exercise 2.25 (deck: in-class exercise 2)

## quadratic-variation

Q: Let $W$ be a standard Brownian motion, $\pi_n=\{0=t_0<\dots<t_{p_n}=t\}$ deterministic partitions of $[0,t]$ with mesh $\|\pi_n\|\to0$, $\delta_i=t_{i+1}-t_i$, and $V_n=\sum_i(W_{t_{i+1}}-W_{t_i})^2$. Using $\mathbb E Z^4=3$ for $Z\sim N(0,1)$, which computation is correct, and what does it give?
- $\mathrm{Var}\,V_n=3\sum_i\delta_i^2\le3t\|\pi_n\|$; Borel–Cantelli then gives a.s. convergence when $\sum_n\|\pi_n\|<\infty$
- $\mathrm{Var}\,V_n=2\sum_i\delta_i=2t$; the variance does not vanish, so $V_n\to t$ holds in mean but not in $L^2$
- $\mathrm{Var}\,V_n=2\sum_i\delta_i^2\le2t\|\pi_n\|$; $L^2$ convergence then gives a.s. convergence along every such $\pi_n$
- $\mathrm{Var}\,V_n=2\sum_i\delta_i^2\le2t\|\pi_n\|$; Borel–Cantelli then gives a.s. convergence when $\sum_n\|\pi_n\|<\infty$
<!-- YW5zOjM= -->
> The terms $(\Delta W_i)^2-\delta_i$ are independent and centred with variance $\delta_i^2(\mathbb E Z^4-1)=2\delta_i^2$ (using $\mathbb E Z^4$ without subtracting $(\mathbb E Z^2)^2$ gives the $3$). So $\mathrm{Var}\,V_n=2\sum\delta_i^2\le2t\|\pi_n\|\to0$. Chebyshev gives $\mathbb P(|V_n-t|>\varepsilon)\le2t\|\pi_n\|/\varepsilon^2$, summable when $\sum_n\|\pi_n\|<\infty$ (e.g. dyadic), and Borel–Cantelli gives a.s. convergence. $L^2$ convergence alone yields a.s. convergence only along a subsequence.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Quadratic variation vs $p$-variation); Le Gall (LG) Prop. 2.16; Karatzas–Shreve (KS) Problem 2.9.8 (deck: "Quadratic variation almost surely")

Q: Let $W$ be a standard Brownian motion, $\sigma>0$ and $\mu\in\mathbb R$ constants, $X_t=\sigma W_t+\mu t$, and $V_n=\sum_{i=0}^{n-1}(X_{t_{i+1}}-X_{t_i})^2$ on the uniform partition of $[0,t]$ into $n$ cells. What are the $L^2$ limit of $V_n$ and its exact variance at finite $n$?
- limit $\sigma^2t+\mu^2t^2$; variance $2\sigma^4t^2/n+4\sigma^2\mu^2t^3/n^2$
- limit $\sigma^2t$; variance $2\sigma^4t^2/n$, the cross term $2\sigma\mu\frac tn\sum\Delta W$ being deterministic
- limit $\sigma^2t$; variance $2\sigma^4t^2/n+4\sigma^2\mu^2t^3/n^2$
- limit $\sigma^2t$; variance $2\sigma^2t^2/n+4\sigma\mu t^3/n^2$
<!-- YW5zOjI= -->
> $V_n=\sigma^2\sum(\Delta W)^2+2\sigma\mu\frac tn\sum\Delta W+\mu^2\frac{t^2}n$. The last term is deterministic and $O(1/n)$, so drift is invisible in the limit $\sigma^2t$. The middle term is random, $2\sigma\mu\frac tnW_t$, with variance $4\sigma^2\mu^2t^3/n^2$, and it is uncorrelated with $\sum(\Delta W)^2$ because $\mathbb E(\Delta W)^3=0$; the first term has variance $\sigma^4\cdot2t^2/n$. The last option gets the powers of $\sigma$ and $\mu$ wrong (variance scales as the square of the coefficients).
> Ref: rules/05_brownian-path-properties.md, Key concepts (Quadratic variation vs $p$-variation) (deck: in-class exercise 5, "QV of a scaled path")
