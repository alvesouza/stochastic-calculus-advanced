---
quiz: "Class 05 — Brownian Path Properties: foundations"
tags:
  foundations: "Foundations: setup, conditions and results together"
  formal-setup: "Formal setup: filtrations, maxima, passage times"
  conditions: "Conditions: stopping times and optional stopping"
  assumptions: "Assumptions and what each one buys"
  formal-results: "Formal statements: LIL, zero set"
  empirics: "Numerical verification by simulation"
---

## foundations

Q: On a filtered probability space $(\Omega,\mathcal F,(\mathcal F_t),\mathbb P)$, which is the correct definition of "$W$ is an $(\mathcal F_t)$-Brownian motion", the one the Markov and strong Markov properties are stated for?
- $W$ has continuous paths, $W_0=0$, and for $s<t$ the increment $W_t-W_s\sim N(0,t-s)$ is independent of $\sigma(W_r:r\le s)$
- $W$ is adapted with $W_0=0$, and for $s<t$ the increment $W_t-W_s\sim N(0,t-s)$ is independent of $\mathcal F_s$
- $W$ is adapted with continuous paths, $W_0=0$, and for $s<t$, $W_t-W_s\sim N(0,t-s)$ is independent of $\mathcal F_s$
- $W$ is adapted with continuous paths, $W_0=0$, and $W$ is a martingale with $\mathbb E[W_t^2]=t$ for every $t\ge0$
<!-- YW5zOjI= -->
> Three ingredients: adaptedness, continuous paths, and increments independent of the whole $\mathcal F_s$ (not only of the past of $W$). Independence from $\sigma(W_r:r\le s)$ makes $W$ a Brownian motion in its own filtration, but the strong Markov property is then available only for that filtration. Dropping continuity loses the reflection principle (no exact hit of the level). A continuous martingale with $\mathbb E W_t^2=t$ need not be Brownian: Lévy's characterisation needs $\langle W\rangle_t=t$, a pathwise statement, not a moment.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Markov property); Le Gall (LG) 2.4 (deck: "Setting", "Brownian filtrations")

Q: For a standard Brownian motion $W$, the statement "for each fixed $s\ge0$, a.s. $W$ is not differentiable at $s$" and the Paley–Wiener–Zygmund statement "a.s., $W$ is differentiable at no $s\ge0$" differ in the order of quantifiers. Which comparison is correct?
- The second implies the first; the first is Blumenthal at one fixed time, the second needs a reduction to countably many events
- The two are equivalent, since a countable union of null events is null and $[0,\infty)$ is covered by the rational times
- The first implies the second by Fubini, since the set of differentiability times then has Lebesgue measure zero a.s.
- The second implies the first, and both follow from the simple Markov property applied at every time $s$ separately
<!-- YW5zOjA= -->
> "A.s., for all $s$" is stronger than "for each $s$, a.s.": there are uncountably many $s$, so the null sets cannot simply be united. The fixed-time statement follows from $\limsup_{t\downarrow0}W_t/\sqrt t=+\infty$ (Blumenthal) and simple Markov. PWZ needs a new argument: a derivative at some unknown $s$ forces three small consecutive increments on a grid, a countable family of events. Fubini only shows the set of differentiability times is Lebesgue-null, not empty.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Nowhere differentiability); Karatzas–Shreve (KS) Thm. 2.9.18 (deck: "Pitfall 2: for each $t$, a.s. vs a.s., for all $t$")

## formal-setup

Q: Let $W$ be a standard Brownian motion, $M_t=\max_{s\le t}W_s$, $a>0$, and $\tau_a=\inf\{s:W_s=a\}$. The reflection principle starts from an identity between events. Which identity holds, and what does it use?
- $\{M_t\ge a\}=\{W_t\ge a\}$, because the maximum over $[0,t]$ is attained at the endpoint $t$
- $\{M_t\ge a\}=\{\tau_a\ge t\}$, because the level $a$ is reached only after the maximum is taken
- $\{M_t\ge a\}=\{\tau_a\le t\}$, valid for càdlàg paths too, because jumps cannot skip a level
- $\{M_t\ge a\}=\{\tau_a\le t\}$, by continuity of paths and the intermediate value theorem
<!-- YW5zOjM= -->
> A continuous path from $0$ whose maximum on $[0,t]$ is at least $a$ must cross $a$ at some time $\le t$ (intermediate value theorem), and conversely. With jumps the path can leap over $a$ without ever equalling it, so $\tau_a=\inf\{s:W_s=a\}$ can be infinite while $M_t\ge a$: the identity, and the reflection argument built on it, need continuity. The endpoint version confuses the maximum with $W_t$.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Reflection principle); Le Gall (LG) Thm. 2.21 (deck: "Reflection principle")

Q: Let $W$ be a standard Brownian motion with filtration $(\mathcal F_t)$ and $\mathcal F_s^+=\bigcap_{u>s}\mathcal F_u$. Which is the simple Markov property as the course states it, for a fixed $s\ge0$?
- $\widetilde W_t=W_{s+t}-W_s$ is a Brownian motion independent of $\mathcal F_\infty$, the whole history and future
- $\widetilde W_t=W_{s+t}-W_s$ is a Brownian motion independent of $\mathcal F_s^+$, hence also of $\mathcal F_s$
- $\widetilde W_t=W_{s+t}-W_s$ is a Brownian motion independent of $\mathcal F_s$, but not of the larger $\mathcal F_s^+$
- $\widetilde W_t=W_{s+t}$ is a Brownian motion started at $0$ and independent of $\mathcal F_s^+$, for every $s$
<!-- YW5zOjE= -->
> The course states independence from the germ field $\mathcal F_s^+$, which contains $\mathcal F_s$; at $s=0$ this is exactly what gives Blumenthal's 0-1 law ($\mathcal F_{0+}$ is independent of the whole path, hence trivial). Independence from $\mathcal F_\infty$ is impossible, since $\widetilde W$ is itself $\mathcal F_\infty$-measurable. $W_{s+t}$ without subtracting $W_s$ starts at $W_s$, not at $0$.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Markov property, Blumenthal 0-1 law); Karatzas–Shreve (KS) 2.5, 2.7 (deck: "Blumenthal's zero-one law")

## conditions

Q: To prove the strong Markov property at a stopping time $\tau$ (that is, $\{\tau\le t\}\in\mathcal F_t$ for all $t$), one approximates $\tau$ by dyadic random times with countably many values. Which approximation is a stopping time, and why?
- $\tau_n=\lceil2^n\tau\rceil2^{-n}$: $\{\tau_n\le k2^{-n}\}=\{\tau\le k2^{-n}\}\in\mathcal F_{k2^{-n}}$, and $\tau_n\downarrow\tau$
- $\tau_n=\lfloor2^n\tau\rfloor2^{-n}$: $\{\tau_n\le k2^{-n}\}=\{\tau<(k+1)2^{-n}\}\in\mathcal F_{k2^{-n}}$, and $\tau_n\uparrow\tau$
- $\tau_n=\lfloor2^n\tau\rfloor2^{-n}$: a random time with countably many values is a stopping time, and $\tau_n\uparrow\tau$
- $\tau_n=\lceil2^n\tau\rceil2^{-n}$: it is a stopping time only if $\tau$ is bounded, since otherwise $\tau_n$ may be infinite
<!-- YW5zOjA= -->
> Rounding up uses only the past: $\tau_n\le k2^{-n}$ iff $\tau\le k2^{-n}$, an $\mathcal F_{k2^{-n}}$ event, and $\tau_n\downarrow\tau$ lets path continuity pass the simple Markov property at each dyadic value to the limit. Rounding down needs to know at time $k2^{-n}$ whether $\tau$ occurs before $(k+1)2^{-n}$, which is in the future; countably many values do not make a random time a stopping time. $\tau_n=\infty$ on $\{\tau=\infty\}$ is harmless: the statement is conditional on $\{\tau<\infty\}$.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Strong Markov property); Le Gall (LG) Thm. 2.20 (deck: "Proof of the strong Markov property")

Q: For a standard Brownian motion $W$ from $0$ and $a,b>0$, optional stopping gives $\mathbb P(W_\tau=b)=a/(a+b)$ for $\tau=\inf\{t:W_t\notin(-a,b)\}$. The same argument applied to $\tau_b=\inf\{t:W_t=b\}$ would give $\mathbb E W_{\tau_b}=0$, which is false since $W_{\tau_b}=b$. Which condition holds for $\tau$ and fails for $\tau_b$?
- $\tau$ is a stopping time, whereas $\tau_b$ depends on the whole path and is not a stopping time of $(\mathcal F_t)$
- $\tau<\infty$ a.s., whereas $\tau_b=\infty$ with positive probability, so $W_{\tau_b}$ is not defined
- $|W_{t\wedge\tau}|\le\max(a,b)$ allows bounded convergence, whereas $W_{t\wedge\tau_b}$ is not bounded below
- $W_{t\wedge\tau}$ is a martingale, whereas $W_{t\wedge\tau_b}$ is only a supermartingale for $b>0$
<!-- YW5zOjI= -->
> Both are stopping times, both are finite a.s., and both stopped processes are martingales with $\mathbb E W_{t\wedge\tau}=0$ for every $t$. The difference is in passing $t\to\infty$: for $\tau$ the stopped process is bounded, so $\mathbb E W_\tau=\lim\mathbb E W_{t\wedge\tau}=0$; for $\tau_b$ the process can go arbitrarily far below $0$ before hitting $b$, no domination holds, and the limit of expectations differs from the expectation of the limit.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Passage times) (deck: "BM on an interval", "Pitfall 4")

## assumptions

Q: The reflection principle uses $W_{\tau_a}=a$ exactly at $\tau_a=\inf\{t:W_t=a\}$ for a standard Brownian motion $W$ and a level $a>0$. If the maximum is instead taken over a grid $\{k\Delta\}$, which consequence does the course state?
- Nothing changes: $\max_kW_{k\Delta}$ and $M_T$ have the same law, since both are suprema taken over the same path
- The grid maximum overestimates $\mathbb P(M_T\ge a)$, because the grid points add an overshoot above the level $a$
- The grid maximum underestimates $\mathbb P(M_T\ge a)$, by order $\Delta$, which Richardson extrapolation removes exactly
- The grid maximum underestimates $\mathbb P(M_T\ge a)$, by order $\sqrt\Delta$, fixed by a level shift $\beta\sqrt\Delta$
<!-- YW5zOjM= -->
> The grid maximum is at most the true maximum, so it misses crossings that happen between grid points: the probability is biased down, by $O(\sqrt\Delta)$, not $O(\Delta)$. Broadie–Glasserman–Kou show that $\mathbb P(\max_kW_{k\Delta}\ge a)\approx\mathbb P(M_T\ge a+\beta\sqrt\Delta)$ with $\beta=-\zeta(\tfrac12)/\sqrt{2\pi}\approx0.5826$, the mean overshoot of a Gaussian random walk. The exact alternative is the Brownian-bridge crossing probability on each step.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Discrete monitoring and the continuity correction); Glasserman (GL) 6.4 (deck: worked example 4)

Q: For a standard Brownian motion $W$, $\sum_i(W_{t_{i+1}}-W_{t_i})^2\to t$ along partitions of $[0,t]$ with mesh $\to0$. Which hypothesis on the partitions is essential, and what happens without it?
- Partitions must be uniform; for non-uniform deterministic partitions the limit is $\int_0^tc(s)\,ds$, $c$ the local point density
- Partitions must be deterministic (fixed before the path is seen); over all partitions $\sup_\pi\sum(\Delta W)^2=+\infty$ a.s.
- Partitions must be nested; without nesting the sums converge to $t$ in $L^2$ only along dyadic subsequences
- Partitions must be deterministic; if chosen from the path, the limit is still $t$, but only in probability
<!-- YW5zOjE= -->
> The variance computation $\mathrm{Var}=2\sum\delta_i^2$ uses that the grid is independent of the increments. Choosing grid points after seeing the path (at local extrema, say) inflates the sum, and the true 2-variation over all partitions is infinite a.s.; $p$-variation is finite only for $p>2$. Uniformity and nesting are not needed for $L^2$ convergence: any deterministic sequence with mesh $\to0$ works.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Quadratic variation vs $p$-variation) and Common pitfalls (deck: "Pitfall 3: quadratic variation is not a pathwise 2-variation")

## formal-results

Q: Let $W$ be a standard Brownian motion. Which is the correct statement of Khinchin's law of the iterated logarithm at infinity, with its quantifiers?
- For every large $t$, $\max_{s\le t}W_s\le\sqrt{2t\log\log t}$ a.s., with equality in the limit
- A.s., $\limsup_{t\to\infty}W_t/\sqrt{2t\log\log t}=1$ (and $\liminf=-1$ by symmetry)
- A.s., $\limsup_{t\to\infty}W_t/\sqrt{2t\log t}=1$, the same scale as Lévy's modulus
- $W_t/\sqrt{2t\log\log t}\to1$ in probability as $t\to\infty$, and a.s. along $t=2^n$
<!-- YW5zOjE= -->
> The LIL is an almost-sure statement about the $\limsup$ of the path as $t\to\infty$, on the scale $\sqrt{2t\log\log t}$. It says nothing about $\max_{s\le t}$ at a fixed $t$ (a simulated path can exceed the envelope at finite times). The ratio does not converge to $1$ in any sense: $W_t/\sqrt t$ is $N(0,1)$ for every $t$, so the ratio tends to $0$ in probability. Lévy's modulus is the uniform small-scale statement, on the scale $\sqrt{2\delta\log(1/\delta)}$.
> Ref: rules/05_brownian-path-properties.md, Key concepts (LIL and modulus) and Common pitfalls; Karatzas–Shreve (KS) Thm. 2.9.23 (deck: "Law of the iterated logarithm")

Q: For a standard Brownian motion $W$, which is the full statement about the zero set $\mathcal Z=\{t\ge0:W_t=0\}$ proved in the course?
- A.s., $\mathcal Z$ is closed, unbounded and countable, with $0$ as its only accumulation point
- A.s., $\mathcal Z$ is closed and Lebesgue-null, and each of its points is isolated from the right
- A.s., $\mathcal Z$ has positive Lebesgue measure, is unbounded and has no isolated points
- A.s., $\mathcal Z$ is closed, unbounded, Lebesgue-null, has no isolated points, hence uncountable
<!-- YW5zOjM= -->
> Closed: preimage of $\{0\}$ under a continuous map. Lebesgue-null: Fubini, $\mathbb E\,\mathrm{Leb}(\mathcal Z)=\int_0^\infty\mathbb P(W_t=0)\,dt=0$. Unbounded: $\limsup=+\infty$, $\liminf=-\infty$. No isolated points: strong Markov at the countably many stopping times $\inf\{t>q:W_t=0\}$, $q\in\mathbb Q$, where BM returns to $0$ immediately. A nonempty closed set without isolated points is perfect, hence uncountable, so "countable" contradicts the theorem.
> Ref: rules/05_brownian-path-properties.md, Key concepts (Zero set); Karatzas–Shreve (KS) Thm. 2.9.6 (deck: "The zero set", "Zero set: no isolated points")

## empirics

Q: A simulation tests $\mathbb P(M_T\ge a)=2(1-\Phi(a/\sqrt T))$ for a standard Brownian motion $W$, with $M_T=\max_{t\le T}W_t$, $a>0$ and $\Phi$ the normal CDF, using the grid maximum over steps $\Delta=T/n$. Which test design is sound?
- Estimate at several $n$, check that the bias shrinks like $n^{-1/2}$, and test within 3 SE after bias correction
- Use one large $n$ and require agreement within 3 SE; the discretisation bias is of order $1/n$, below the Monte Carlo error
- Estimate at one $n$ and accept if the estimate exceeds the target, since the grid maximum overstates the true maximum
- Increase the number of paths until the SE is negligible; at fixed $n$ the estimate then converges to the continuous target
<!-- YW5zOjA= -->
> Discrete monitoring biases every path functional by $O(\sqrt\Delta)$, downward for the maximum. At one $n$ the bias and the Monte Carlo error are confounded, and more paths only shrink the SE around the biased value. The course design compares at two or more step sizes (bias ratio about $2$ when $n$ grows by $4$) and tests against the target only after the BGK or bridge correction.
> Ref: rules/05_brownian-path-properties.md, Code patterns (discrete vs continuous barrier) (deck: "Numerical verification: theorem $\to$ test", "Numerical verification: threats")

Q: Two claims for a standard Brownian motion $W$ on $[0,t]$: (i) $\mathrm{Var}\sum_{k<n}(\Delta W)^2=2t^2/n$ on the uniform $n$-cell grid; (ii) the dyadic sums converge to $t$ almost surely. Which simulation design matches each claim?
- (i) one fine path coarsened at many levels; (ii) many independent paths, regressing the log sample variance on $\log n$
- Both with many independent paths: an a.s. claim is tested by the fraction of paths within $\varepsilon$ of $t$ at one level
- (i) many independent paths, log–log regression of the sample variance on $n$ (slope $-1$); (ii) one path refined dyadically
- Both with one very fine path, since by ergodicity one path reproduces the variance across paths at each level
<!-- YW5zOjI= -->
> A variance is a statement about the distribution, so it needs independent replicates; the target is a log–log slope of $-1$ in $n$ (lab tolerance $\pm0.05$). An almost-sure convergence statement is about each path, so the check follows one path through finer dyadic levels and watches $|V_n-t|$ shrink. The fraction of paths near $t$ at a single level tests convergence in probability, a weaker claim.
> Ref: rules/05_brownian-path-properties.md, Code patterns (dyadic QV) (deck: "Numerical verification: threats", worked example 5)
