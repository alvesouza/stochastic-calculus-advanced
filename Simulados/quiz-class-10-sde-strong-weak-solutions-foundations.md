---
quiz: "Class 10 — SDEs: Strong and Weak Solutions: foundations"
tags:
  foundations: "Foundations: what solving an SDE means"
  formal-setup: "Formal setup: solutions and uniqueness notions"
  conditions: "Conditions: explosion and boundary tests"
  assumptions: "Assumptions and what breaks without them"
  formal-results: "Formal statements of the theorems"
  empirics: "Numerical verification of convergence orders"
---

## foundations

Q: Let $dX_t=b(t,X_t)dt+\sigma(t,X_t)dW_t$, $X_0=\xi$, with $W$ a Brownian motion and $\xi$ independent of $W$. What separates a strong solution from a weak solution?
- Strong: on a given space with given $W$ and $\xi$, $X$ is adapted to the augmented filtration of $(\xi,W)$; weak: space, filtration, $W$, $X$ are chosen together
- Strong: $X$ has continuous paths and finite second moments; weak: $X$ solves the equation only in distribution, with no Brownian motion $W$ attached to it
- Strong: $X$ is unique pathwise; weak: $X$ is unique in law; the two words concern uniqueness of $X$, not how $X$ and $W$ are constructed on a space
- Strong: $X$ is adapted to the filtration of $W$ alone, never using $\xi$; weak: $X$ is adapted to a filtration in which $W$ need not be a Brownian motion
<!-- YW5zOjA= -->
> A strong solution is a functional of the given inputs $(\xi,W)$; a weak solution is a whole set-up $(\Omega,\mathcal F,(\mathcal F_t),\mathbb P,W,X)$ in which $W$ is an $(\mathcal F_t)$-BM and the integral equation holds. A weak solution still has a Brownian motion (it is not "a solution in distribution only"). Existence and uniqueness notions are separate axes: Tanaka's equation has a weak solution, unique in law, but no strong solution. The initial condition is part of the input in both cases.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Setting); Karatzas–Shreve (KS) 5.2.A, 5.3.A; Le Gall (LG) 8.1 (deck: "Solutions of $E(\sigma,b)$ (Le Gall Def.~8.1)")

Q: Let $E(\sigma,b)$ denote the SDE $dX=b(X)dt+\sigma(X)dW$. Which implication between existence and uniqueness notions is the Yamada–Watanabe theorem?
- Pathwise uniqueness for $E(\sigma,b)$ implies weak existence, and uniqueness in law implies pathwise uniqueness for $E(\sigma,b)$
- Uniqueness in law plus weak existence for $E(\sigma,b)$ implies strong existence, Tanaka's equation being a degenerate exception
- Weak existence plus pathwise uniqueness for $E(\sigma,b)$ implies strong existence and uniqueness in law for $E(\sigma,b)$
- Strong existence for $E(\sigma,b)$ implies pathwise uniqueness, since a solution that is a functional of $W$ is unique
<!-- YW5zOjI= -->
> Yamada–Watanabe: weak existence + pathwise uniqueness ⇒ strong existence (the solution is a measurable functional of $(\xi,W)$) and uniqueness in law. Uniqueness in law does *not* give pathwise uniqueness or strong existence: Tanaka's equation is the counterexample, not an exception to a theorem. Strong existence does not imply uniqueness either (the Itô–Watanabe example has uncountably many strong solutions). Both hypotheses are needed: weak existence alone gives no adaptedness, pathwise uniqueness alone gives nothing to be unique.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Yamada–Watanabe) and Common pitfalls; Karatzas–Shreve (KS) 5.3.D (deck: "Input--output picture and the implication diagram")

## formal-setup

Q: Let $b,\sigma$ be the coefficients of $dX=b(t,X)dt+\sigma(t,X)dW$ on $[0,T]$, $K$ a constant and $p\ge1$. Which statement of Itô's existence and uniqueness theorem has the right hypotheses and conclusion?
- If $b,\sigma$ are locally Lipschitz in $x$ and $\mathbb E|\xi|^2<\infty$, there is a unique continuous strong solution on $[0,T]$, with $\mathbb E\sup_{t\le T}|X_t|^{2p}<\infty$
- If $|b(t,x)-b(t,y)|+|\sigma(t,x)-\sigma(t,y)|\le K|x-y|$, $|b|^2+|\sigma|^2\le K^2(1+|x|^2)$ and $\mathbb E|\xi|^2<\infty$, there is a unique continuous strong solution
- If $|b(t,x)-b(t,y)|+|\sigma(t,x)-\sigma(t,y)|\le K|x-y|$ and $\xi$ is any random variable, there is a unique continuous weak solution on $[0,T]$, unique in law only
- If $|b|^2+|\sigma|^2\le K^2(1+|x|^2)$ and $\mathbb E|\xi|^2<\infty$, there is a unique continuous strong solution on $[0,T]$, with $\mathbb E\sup_{t\le T}|X_t|^2<\infty$
<!-- YW5zOjE= -->
> Global Lipschitz gives existence via Picard and pathwise uniqueness via Gronwall; linear growth plus $\mathbb E|\xi|^2<\infty$ gives the moment bound $\mathbb E\sup|X|^{2p}\le C(1+\mathbb E|\xi|^{2p})e^{CT}$ and excludes explosion. Locally Lipschitz coefficients only give a unique solution up to an explosion time ($dX=X^2dt$ explodes). Growth alone gives no uniqueness. Under Lipschitz conditions the conclusion is strong existence and pathwise uniqueness, not merely a weak solution.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Itô's theorem); Karatzas–Shreve (KS) 5.2.B; Le Gall (LG) 8.2 (deck: "It\^o's existence and uniqueness theorem")

Q: Let $dX=b(X)dt+\sigma(X)dW$, $X_0=\xi$. Which pair of definitions of the two uniqueness notions is correct?
- Pathwise: two solutions on one space with the same $W$ have the same law; in law: two solutions on one space with the same $W$ are indistinguishable
- Pathwise: two solutions with the same $\xi$ agree a.s. at each fixed $t$; in law: their one-dimensional marginals $X_t$ agree for every $t\ge0$ as random variables
- Pathwise: two solutions driven by different Brownian motions coincide a.s.; in law: any two strong solutions have the same law on $C(\mathbb R_+)$
- Pathwise: two solutions on one space with the same $W$ and $\xi$ are indistinguishable; in law: weak solutions with the same initial law have equal laws
<!-- YW5zOjM= -->
> Pathwise uniqueness compares solutions on the *same* space, same $W$, same $\xi$, and asks for indistinguishability; uniqueness in law compares weak solutions on possibly different spaces through their laws on path space. The first option swaps the two; equality of one-dimensional marginals is weaker than equality of laws on $C(\mathbb R_+)$; solutions driven by different Brownian motions cannot be expected to coincide pathwise. Tanaka's equation separates the notions: unique in law, not pathwise unique.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Two uniquenesses); Karatzas–Shreve (KS) 5.3.A; Le Gall (LG) 8.1 (deck: "Existence and uniqueness notions (Le Gall Def.~8.2)")

## conditions

Q: Let $X$ be a regular one-dimensional diffusion $dX=b(X)dt+\sigma(X)dW$ on $(l,r)$, $c\in(l,r)$, with scale density $p'(y)=\exp(-\int_c^y2b/\sigma^2)$. Which condition is Feller's test for possible explosion to $r$ in finite time?
- $v(r-)<\infty$ with $v(x)=\int_c^xp'(y)\int_c^y\frac{dz}{p'(z)\sigma^2(z)}dy$, the factor $2$ being absorbed into the scale density
- $p(r-)<\infty$ with $p(x)=\int_c^xp'(y)dy$, since a finite scale at $r$ means the process drifts to $r$ and reaches it
- $v(r-)<\infty$ with $v(x)=\int_c^xp'(y)\int_c^y\frac{2\,dz}{p'(z)\sigma^2(z)}dy$, the speed density integrated against the scale
- $v(r-)<\infty$ with $v(x)=\int_c^x\frac1{p'(y)}\int_c^y\frac{2p'(z)\,dz}{\sigma^2(z)}dy$, the speed density placed on the outer integral
<!-- YW5zOjI= -->
> Feller's test uses $v(x)=\int_c^xp'(y)\int_c^ym(z)dz\,dy$ with speed density $m=2/(p'\sigma^2)$: explosion at $r$ is possible iff $v(r-)<\infty$. The factor $2$ belongs to the speed density (the generator has $\tfrac12\sigma^2$); dropping it changes $v$ by a constant factor but signals the wrong $m$; swapping scale and speed in the nested integral gives a different function. $p(r-)<\infty$ means $X$ tends to $r$ with positive probability, not that it gets there in finite time (BM with positive drift: $p(\infty)<\infty$, no explosion).
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Feller's test); Karatzas–Shreve (KS) 5.5.C (deck: "Feller's test for explosions (KS Thm.~5.5.29)")

Q: Let $r$ solve the CIR equation $dr_t=\kappa(\theta-r_t)dt+\sigma\sqrt{r_t}\,dW_t$, $r_0>0$, with $\kappa,\theta,\sigma>0$. Which condition, and what does it guarantee?
- $2\kappa\theta\ge\sigma^2$ (Feller's condition): the boundary $0$ is never attained, so $r_t>0$ for all $t$ a.s.
- $2\kappa\theta\ge\sigma^2$ (Feller's condition): it is needed for pathwise uniqueness, as $\sqrt r$ is not Lipschitz
- $\kappa\theta\ge\sigma^2$ (Feller's condition): the boundary $0$ is never attained, so $r_t>0$ for all $t$ a.s.
- $2\kappa\theta<\sigma^2$ (Feller's condition): the boundary $0$ is never attained, as the noise pushes $r$ away
<!-- YW5zOjA= -->
> Pathwise uniqueness holds for every parameter choice by the Hölder-½ criterion ($|\sqrt x-\sqrt y|\le\sqrt{|x-y|}$), so the condition is not about uniqueness. It is a boundary condition: with $2\kappa\theta\ge\sigma^2$ the mean reversion at $0$ dominates the noise and Feller's test shows $0$ is not reached; with $2\kappa\theta<\sigma^2$, $0$ is hit (and reflected). The constant is $2\kappa\theta$ against $\sigma^2$, the same ratio $4\kappa\theta/\sigma^2$ that gives the degrees of freedom of the exact non-central $\chi^2$ transition.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Feller's test; Yamada–Watanabe); Karatzas–Shreve (KS) 5.5.C (deck: "Example 3 (Le Gall \S8.4.3): squared Bessel processes --- existence and uniqueness")

## assumptions

Q: Let $dX=b(X)dt+\sigma(X)dW$ on $\mathbb R$ with $b,\sigma$ locally Lipschitz but without a linear growth bound. What do the two halves of Itô's hypotheses buy, and what breaks when growth is dropped?
- Local Lipschitz gives existence on $[0,\infty)$ by Picard on balls; growth is only needed for the moment bound $\mathbb E\sup|X|^2<\infty$
- Growth gives uniqueness by Gronwall; local Lipschitz gives existence, so without growth the solution exists but may be non-unique
- Local Lipschitz gives a unique solution up to an explosion time $\zeta$; growth gives $\zeta=\infty$, and without it $dX=X^2dt$ explodes
- Local Lipschitz gives a unique solution up to an explosion time $\zeta$; growth is irrelevant to $\zeta$, which Lipschitz noise always prevents
<!-- YW5zOjI= -->
> Lipschitz (local) controls *differences* of solutions: uniqueness and existence until the solution leaves every ball. Linear growth controls the *size*: it gives the moment bound that keeps the solution from leaving every ball in finite time. Without it, explosion is possible already for ODEs ($X_0=1$, $dX=X^2dt$ gives $X_t=1/(1-t)$), so neither "existence on $[0,\infty)$" nor "noise prevents explosion" is true in general; Feller's test decides in 1-d.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Itô's theorem; Feller's test); Karatzas–Shreve (KS) 5.2.B (deck: "Pitfalls (2/4): local Lipschitz is not enough")

Q: Let $dX=b(X)dt+\sigma(X)dW$ with $|\sigma(x)-\sigma(y)|\le h(|x-y|)$, $h$ increasing, $h(0)=0$, $\int_{0+}h^{-2}=\infty$ (e.g. $h(u)=u^{1/2}$). What does this Yamada–Watanabe criterion require of the rest of the problem?
- Nothing more: the Hölder condition on $\sigma$ alone gives pathwise uniqueness in any dimension, whatever the drift $b$
- The state space must be one-dimensional and $b$ Lipschitz; with $b(x)=3x^{1/3}$ uniqueness fails although $\sigma$ qualifies
- The state space must be one-dimensional, but $b$ may be any continuous function, since the drift enters only through $\int b\,ds$
- The drift $b$ must be Lipschitz, but the criterion holds in every dimension $d$, with $|\cdot|$ the Euclidean norm on $\mathbb R^d$
<!-- YW5zOjE= -->
> The proof applies Itô to $\psi_n(X-Y)$ with $\psi_n\uparrow|x|$ on $\mathbb R$; it is a one-dimensional argument, and the drift term is controlled by $K\mathbb E|X-Y|$, which needs (near-)Lipschitz $b$. The Itô–Watanabe example $X=3\int X^{1/3}ds+3\int X^{2/3}dW$ has a qualifying $\sigma$ but uncountably many solutions because of the non-Lipschitz drift. The Hölder-½ criterion is about $\sigma$ only; it does not transfer to $d\ge2$.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Yamada–Watanabe); Karatzas–Shreve (KS) 5.2.C, Exercise 5.2.17 (deck: "Pitfalls (3/4): the H\"older-$\frac12$ criterion is one-dimensional")

## formal-results

Q: Let $X^1,X^2$ solve $dX^i=b_i(X^i)dt+\sigma(X^i)dW$ on one space with one $W$. Which statement of the comparison theorem is correct and complete?
- In 1-d, with common Hölder-½ $\sigma$, $b_1\le b_2$, one $b_i$ Lipschitz and $X^1_0\le X^2_0$: $X^1_t\le X^2_t$ for all $t$ a.s.
- In any dimension, with common Lipschitz $\sigma$, $b_1\le b_2$ componentwise and $X^1_0\le X^2_0$: $X^1_t\le X^2_t$ componentwise for all $t$ a.s.
- In 1-d, with possibly different $\sigma_i$ Hölder-½, $b_1\le b_2$, one $b_i$ Lipschitz and $X^1_0\le X^2_0$: $X^1_t\le X^2_t$ for all $t$ a.s.
- In 1-d, with common $\sigma$ satisfying the Hölder-½ condition, $b_1\le b_2$ and $X^1_0\le X^2_0$: only $\mathbb EX^1_t\le\mathbb EX^2_t$ for each $t$
<!-- YW5zOjA= -->
> The comparison theorem is pathwise ("for all $t$, a.s."), one-dimensional, and uses the same diffusion coefficient for both equations; its proof is the Yamada–Watanabe argument applied to $(X^1-X^2)^+$, which is why the Hölder-½ condition and one Lipschitz drift appear. With different $\sigma_i$ the noise can push the paths across each other; in $d\ge2$ there is no order to preserve in general. Concluding only an inequality of means understates the theorem.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Comparison); Karatzas–Shreve (KS) 5.2.C (deck: "Comparison theorem (KS Prop.~5.2.18)")

Q: Let $dX=a(X)dt+b(X)dW$ on $[0,T]$, $h$ the step, strong error $\mathbb E|X_T-Y_N|$ and weak error $|\mathbb Ef(X_T)-\mathbb Ef(Y_N)|$. Which statement of the orders, with the conditions they need, is correct?
- Euler: strong $1$, weak $1$ for Lipschitz $a,b$; Milstein: strong $1$ in every dimension, as its correction term is always computable
- Euler: strong $\tfrac12$, weak $\tfrac12$ for Lipschitz $a,b$; Milstein: strong $1$ in 1-d, weak $2$ under smooth coefficients
- Euler: strong $\tfrac12$, weak $1$ for any $f$ continuous; Milstein: strong $1$ in every dimension when the Lévy areas are dropped
- Euler: strong $\tfrac12$ (Lipschitz, growth), weak $1$ (smooth $a,b,f$); Milstein: strong $1$ in 1-d, or in $d$ dims with commuting noise
<!-- YW5zOjM= -->
> Euler's strong order $\tfrac12$ (KP Thm. 10.2.2) needs Lipschitz and growth conditions; its weak order $1$ (KP Thm. 14.1.5) needs smooth coefficients *and* smooth test functions $f$. Milstein's strong order $1$ holds in 1-d; in $d\ge2$ it needs commutative noise or the Lévy areas, and dropping them falls back to order $\tfrac12$ (Clark–Cameron). Milstein's weak order is still $1$, not $2$; Euler's weak order is not $\tfrac12$.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Numerical orders) and Common pitfalls; Kloeden–Platen (KP) 10.2–10.3, 14.1 (deck: "Schemes and convergence orders (Kloeden--Platen)")

## empirics

Q: Let $X$ be geometric BM with known exact solution $X_T=x\exp((\mu-\tfrac12\sigma^2)T+\sigma W_T)$, and $Y^h$ an Euler or Milstein scheme with step $h$. Which experiment measures the strong order correctly?
- Simulate $Y^h$ and $X_T$ with independent Brownian increments for each $h$, average $|X_T-Y^h_T|$, and fit the log–log slope over two values of $h$
- Simulate one fine Brownian path per sample, sum its increments to drive $Y^h$ and $X_T$, average $|X_T-Y^h_T|$, and fit the log–log slope over $\ge5$ values of $h$
- Simulate one fine Brownian path per sample, drive $Y^h$ with it, compare $\mathbb EY^h_T$ with $\mathbb EX_T$, and fit the log–log slope over $\ge5$ values of $h$
- Simulate one fine Brownian path per sample, drive $Y^h$ with it, and compare $Y^h_T$ with $Y^{h/2}_T$ on a fresh, independent path for each step size
<!-- YW5zOjE= -->
> A strong error compares the scheme and the exact solution *on the same path*: coarse increments are sums of the fine ones, and $X_T$ uses $W_T$ from the same path. An independent reference measures the spread of two unrelated variables, not the error (the coupling mistake the deck warns against). Comparing means measures the weak error. The order is the least-squares slope of $\log$ error on $\log h$ over at least 5 step sizes in the asymptotic range (deck results: Euler $0.497$, Milstein $0.967$).
> Ref: rules/10_sde-strong-weak-solutions.md, Code patterns and Common pitfalls; Kloeden–Platen (KP) 9.6–9.7 (deck: "Numerical verification: threats")

Q: Let $Y^h$ be the Euler scheme with step $h$ for an SDE, $f$ a smooth test function and $n$ the number of Monte Carlo paths. To estimate the weak error $|\mathbb Ef(X_T)-\mathbb Ef(Y^h_T)|=O(h)$ reliably at small $h$, what is required?
- Nothing special: $n=10^4$ paths suffice at every $h$, since the weak error is a bias and Monte Carlo noise averages out of it
- The same $n$ paths for all $h$, since common random numbers remove the Monte Carlo error from each difference completely
- $n\propto h^{-2}$ or exact means, because the Monte Carlo SE $\sim n^{-1/2}$ must fall below the $O(h)$ bias to be measured
- $n\propto h^{-1}$, because the Monte Carlo SE $\sim n^{-1/2}$ must fall below the strong error $O(h^{1/2})$ to be measured
<!-- YW5zOjI= -->
> The quantity to resolve is an $O(h)$ bias; Monte Carlo adds an independent error of order $n^{-1/2}$, so $n$ must grow like $h^{-2}$, or one uses exact means (GBM: $\mathbb EY_N=x(1+\mu h)^N$), common random numbers or Richardson extrapolation, and reports SEs. Common random numbers reduce, but do not remove, the noise in differences. The strong error is the wrong target for a weak-error experiment.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Numerical orders); Kloeden–Platen (KP) 14.1 (deck: "Numerical verification: threats")
