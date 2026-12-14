---
quiz: "Class 06 — Local Martingales, Quadratic Variation and Continuous Semimartingales: foundations"
tags:
  foundations: "Foundations: definitions, conditions and results together"
  formal-setup: "Formal setup: semimartingales and the bracket"
  conditions: "Conditions: martingale criteria and bracket characterisation"
  assumptions: "Assumptions and what each one buys"
  formal-results: "Formal statements: QV theorem, H2"
  empirics: "Numerical verification by simulation"
---

## foundations

Q: Which is the course's definition of a continuous local martingale $M$ on $(\Omega,\mathcal F,(\mathcal F_t),\mathbb P)$?
- $M$ is adapted, continuous, $M_0=0$, and $M^{t_n}$ is a martingale along deterministic times $t_n\uparrow\infty$
- $M$ is adapted, continuous, $M_0=0$, and there are stopping times $T_n\uparrow\infty$ with each $M^{T_n}$ a (UI) martingale
- $M$ is adapted, continuous, integrable, $M_0=0$, and there are stopping times $T_n\uparrow\infty$ with $\mathbb E M_{T_n}=0$
- $M$ is adapted, continuous, $M_0=0$, and there are bounded stopping times $T_n$ with each $M^{T_n}$ a martingale
<!-- YW5zOjE= -->
> Localisation is by stopping times tending to infinity; one can always take $T_n=\inf\{t:|M_t|\ge n\}$, which makes each $M^{T_n}$ bounded and hence a UI martingale. Deterministic times would make $M$ a martingale outright. Integrability of $M_t$ is not required (and not sufficient), and $\mathbb E M_{T_n}=0$ is a single moment condition, not the martingale property. Bounded stopping times that do not tend to infinity localise nothing.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (Local martingales); Le Gall (LG) 4.2

Q: Let $B$ be a 3-dimensional Brownian motion from $x\ne0$ and $X_t=1/|B_t|$, a continuous local martingale with $\mathbb E X_t^2<\infty$ for every $t$. Which conclusion is correct?
- $X$ is a martingale, since a local martingale that is square-integrable at each fixed time is a true martingale
- $X$ is a martingale on each $[0,T]$, since $\{X_t:t\le T\}$ is bounded in $L^2$ and therefore uniformly integrable
- $X$ is a submartingale, since $y\mapsto1/|y|$ is convex on $\mathbb R^3\setminus\{0\}$ and Jensen applies to $B$
- $X$ is a strict local martingale: $\mathbb E_xX_t$ decreases in $t$, as $X$ is not of class DL despite its $L^2$ bounds
<!-- YW5zOjM= -->
> $\mathbb E_x[1/|B_t|]=\frac1{|x|}(2\Phi(|x|/\sqrt t)-1)<X_0$, so $X$ is not a martingale. The trap is that uniform integrability of $\{X_t:t\le T\}$ at deterministic times is not enough: a local martingale is a martingale iff the family $\{X_\tau\}$ over bounded stopping times is UI (class DL), and that fails here because $X$ can be sampled near its rare large values. Being nonnegative, $X$ is a supermartingale, never a strict submartingale.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (Strict local martingales) and Common pitfalls; Le Gall (LG) 4.2

## formal-setup

Q: Which is the correct definition of a continuous semimartingale $X$ and of its quadratic variation?
- $X=X_0+M+A$, $M$ a continuous local martingale and $A$ adapted, continuous, of finite variation, both null at $0$; $\langle X\rangle:=\langle M\rangle$
- $X=X_0+M+A$, $M$ a continuous martingale and $A$ adapted, continuous and increasing, both null at $0$; $\langle X\rangle:=\langle M\rangle+\langle A\rangle$
- $X=X_0+M+A$, $M$ a continuous local martingale and $A$ any adapted process of finite variation, both null at $0$; $\langle X\rangle:=\langle M\rangle+A$
- $X=X_0+M+A$, $M$ a continuous local martingale and $A$ adapted, continuous, of finite quadratic variation; $\langle X\rangle:=\langle M\rangle+\langle A\rangle$
<!-- YW5zOjA= -->
> Local (not true) martingale part, continuous finite-variation part, both null at $0$: under these conditions the decomposition is unique, because the difference of two decompositions is a continuous FV local martingale, hence constant. A continuous FV process has zero quadratic variation, so $\langle X\rangle=\langle M\rangle$, again the limit of sums of squares. Allowing a discontinuous FV part breaks uniqueness, and allowing $A$ of nonzero quadratic variation makes "finite variation" meaningless.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (Continuous semimartingales); Le Gall (LG) 4.5

Q: For a continuous local martingale $M$, which property defines $\langle M\rangle$ uniquely?
- the unique adapted increasing process $A$ with $A_0=0$ such that $M^2-A$ is a true martingale
- any continuous adapted increasing process $A$ with $A_0=0$ such that $M^2-A$ is a local martingale
- the unique continuous adapted increasing $A$ with $A_0=0$ making $M^2-A$ a local martingale
- the unique continuous adapted FV process $A$ with $A_0=M_0^2$ making $M^2-A$ a supermartingale
<!-- YW5zOjI= -->
> Continuity of $A$ is what gives uniqueness: two candidates differ by a continuous FV local martingale, which is constant. "Any" such process is the same object, so the second option is not wrong in content but denies uniqueness, which is the point. A true martingale $M^2-A$ requires integrability that a local martingale may lack, and a supermartingale condition does not pin $A$ down at all.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (Quadratic variation); Le Gall (LG) 4.3

## conditions

Q: For a continuous local martingale $M$, which list gives conditions under which $M$ is a true martingale (or a UI martingale), as the course states them?
- $M_t$ integrable for each $t$ implies a martingale; $L^2$-bounded on $[0,t]$ implies a martingale there; $M\ge0$ implies a martingale
- $M\ge0$ implies a martingale by Fatou; class D implies a martingale; $\mathbb E\langle M\rangle_t=\infty$ implies a strict local martingale
- $\mathbb E M_t=M_0$ for all $t$ implies a martingale for any sign of $M$; class DL implies UI; bounded implies a martingale
- $M$ bounded, or $\sup_{s\le t}|M_s|$ integrable, implies a martingale; class DL iff martingale; class D iff UI martingale
<!-- YW5zOjM= -->
> Domination of the running supremum lets dominated convergence pass the martingale property of $M^{T_n}$ to the limit; class DL (UI over bounded stopping times) is the exact characterisation, and class D gives UI. Integrability or $L^2$ bounds at fixed times are not enough (inverse Bessel(3)); nonnegativity gives only a supermartingale; $\mathbb E M_t=M_0$ characterises martingales among nonnegative local martingales, not in general; and infinite $\mathbb E\langle M\rangle_t$ only rules out $\mathbb H^2$.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (Local martingales); Le Gall (LG) 4.2

Q: For continuous local martingales $M,N$, which conditions characterise $\langle M,N\rangle$?
- the unique continuous FV process null at $0$ with $MN-\langle M,N\rangle$ a local martingale; also the limit in probability of $\sum\Delta M\Delta N$
- the unique continuous increasing process null at $0$ with $MN-\langle M,N\rangle$ a local martingale; also the a.s. limit of $\sum\Delta M\Delta N$
- the process $\langle M\rangle^{1/2}\langle N\rangle^{1/2}$, which makes $MN-\langle M,N\rangle$ a local martingale by the Kunita–Watanabe inequality
- the unique continuous FV process null at $0$ with $MN-\langle M,N\rangle$ a true martingale; also $\tfrac12(\langle M+N\rangle-\langle M-N\rangle)$
<!-- YW5zOjA= -->
> $\langle M,N\rangle=\tfrac14(\langle M+N\rangle-\langle M-N\rangle)$ is a difference of increasing processes, so it is FV but not increasing in general (it can be negative, e.g. $N=-M$). It is characterised by making $MN-\langle M,N\rangle$ a local martingale, and is the limit in probability of $\sum\Delta M\Delta N$. Kunita–Watanabe bounds $|\langle M,N\rangle|$ by $\langle M\rangle^{1/2}\langle N\rangle^{1/2}$; it does not equal it, and the polarisation constant is $\tfrac14$, not $\tfrac12$.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (Brackets and Kunita–Watanabe); Le Gall (LG) 4.4

## assumptions

Q: The theorem "a continuous local martingale of finite variation is constant" fails for $N_t-\lambda t$, with $N$ a Poisson process of rate $\lambda$. Which assumption does the counterexample drop, and where is it used in the proof?
- Integrability: $N_t-\lambda t$ is not bounded, and the proof needs $|M|\le K$ without any localisation
- Continuity: the proof needs $\max_i|\Delta M_i|\to0$ along partitions, which fails when $M$ jumps
- Adaptedness: $\lambda t$ is deterministic and hence not adapted, which breaks the martingale transform step
- Finite variation: $N_t-\lambda t$ has infinite variation on compacts, so the Stieltjes bound is unavailable
<!-- YW5zOjE= -->
> The proof bounds $\sum(\Delta M_i)^2\le V_t\max_i|\Delta M_i|$ and needs the maximum increment to vanish, which is uniform continuity of the path. $N_t-\lambda t$ is a martingale with finite variation ($V_t=N_t+\lambda t$) and adapted (deterministic processes are adapted); boundedness is obtained by localisation, so it is not a real hypothesis. For càdlàg processes this is why the bracket $[M]$ differs from $\langle M\rangle$.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (FV + local martingale ⇒ constant) and Common pitfalls; Le Gall (LG) 4.1–4.2

Q: For a continuous local martingale $M$ and deterministic partitions $\pi_n$ of $[0,t]$ with mesh $\to0$, $\sum_{\pi_n}(\Delta M)^2\to\langle M\rangle_t$. Which statement about the mode of convergence and its assumptions is correct?
- The convergence is almost sure for every such sequence, because $\langle M\rangle$ is a pathwise property of $M$
- The convergence is in $L^2$ for every continuous local martingale, with no integrability assumption on $M$
- The convergence is in probability; a.s. convergence needs more, e.g. a subsequence or $\sum_n\|\pi_n\|<\infty$
- The convergence is in probability only for $\mathbb H^2$ martingales; for local martingales it fails in general
<!-- YW5zOjI= -->
> The theorem gives convergence in probability for every continuous local martingale: it is first proved in $L^2$ for bounded $M$, then transferred by localisation, and localisation preserves convergence in probability but not $L^2$ convergence. Almost-sure convergence needs extra summability (as for Brownian motion along dyadic partitions) or a subsequence. The bracket is not a pathwise 2-variation: over all partitions the sums are unbounded.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (Quadratic variation) and Common pitfalls; Karatzas–Shreve (KS) Thm. 1.5.8

## formal-results

Q: Which statement of the quadratic-variation theorem for a continuous local martingale $M$ is correct and complete?
- There is a unique continuous increasing adapted $\langle M\rangle$, $\langle M\rangle_0=0$, with $M^2-\langle M\rangle$ a local martingale; for any partitions of $[0,t]$ with mesh $\to0$, $\sum(\Delta M)^2\to\langle M\rangle_t$ in probability
- There is a continuous increasing adapted $\langle M\rangle$, unique up to an additive martingale, with $M^2-\langle M\rangle$ a local martingale; for dyadic partitions of $[0,t]$, $\sum(\Delta M)^2\to\langle M\rangle_t$ almost surely
- There is a unique continuous increasing adapted $\langle M\rangle$, $\langle M\rangle_0=0$, with $M^2-\langle M\rangle$ a true martingale; for any partitions of $[0,t]$ with mesh $\to0$, $\sum(\Delta M)^2\to\langle M\rangle_t$ in $L^1$
- There is a unique continuous increasing adapted $\langle M\rangle$, $\langle M\rangle_0=0$, with $M^2-\langle M\rangle$ a local martingale; for some partitions of $[0,t]$ chosen after $M$, $\sum(\Delta M)^2\to\langle M\rangle_t$ almost surely
<!-- YW5zOjA= -->
> The statement has two halves: existence and uniqueness of a continuous increasing compensator of $M^2$ in the local-martingale sense, and its identification as a limit in probability along any deterministic partitions with mesh $\to0$. Uniqueness is exact (not up to a martingale), the martingale property of $M^2-\langle M\rangle$ is only local in general, and convergence modes stronger than "in probability" need extra assumptions.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (Quadratic variation); Le Gall (LG) 4.3; Karatzas–Shreve (KS) Thm. 1.5.8

Q: For a continuous local martingale $M$ with $M_0=0$, which characterisation of $\mathbb H^2$ (continuous $L^2$-bounded martingales) does the course state?
- $M\in\mathbb H^2$ iff $\mathbb E\langle M\rangle_t<\infty$ for every $t$, and then $\mathbb E M_t^2=\mathbb E\langle M\rangle_t$ at each $t$
- $M\in\mathbb H^2$ iff $\sup_t\mathbb E|M_t|<\infty$, and then $\mathbb E M_\infty^2=\mathbb E\langle M\rangle_\infty$ by Doob's inequality
- $M\in\mathbb H^2$ iff $\mathbb E\langle M\rangle_\infty<\infty$, and then $\mathbb E M_\infty^2=\mathbb E\langle M\rangle_\infty$
- $M\in\mathbb H^2$ iff $\langle M\rangle_\infty<\infty$ a.s., and then $M_t$ converges a.s. and in $L^2$ as $t\to\infty$
<!-- YW5zOjI= -->
> $L^2$-boundedness over all times corresponds to the bracket at $t=\infty$ having finite mean, with the isometry $\mathbb E M_\infty^2=\mathbb E\langle M\rangle_\infty$; this is the norm of the Hilbert space $\mathbb H^2$ in which the stochastic integral is built. Finite $\mathbb E\langle M\rangle_t$ for each $t$ gives a square-integrable martingale on each $[0,t]$, not a bounded one (Brownian motion). $\langle M\rangle_\infty<\infty$ a.s. gives a.s. convergence only, and $L^1$ bounds give no $L^2$ conclusion.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts ($L^2$-bounded martingales); Le Gall (LG) 4.3

## empirics

Q: Lab 06 checks $\mathbb E_x[1/|B_t|]=\frac1{|x|}(2\Phi(|x|/\sqrt t)-1)$ for a 3-dimensional Brownian motion $B$ from $x$, with $\Phi$ the normal CDF. Which test design is sound?
- Simulate $B$ by an Euler scheme with small steps, since $1/|B|$ is path-dependent, and compare within 3 SE
- Sample $B_t=x+\sqrt t\,Z$ exactly, but report no SE, since $1/|B_t|$ has infinite variance in dimension $3$
- Sample $B_t=x+\sqrt t\,Z$ exactly and accept if the mean equals $1/|x|$, the martingale value, within 3 SE
- Sample $B_t=x+\sqrt t\,Z$ exactly; $\mathbb E|B_t|^{-2}<\infty$ in dimension $3$, so require 3 SE and 1% agreement
<!-- YW5zOjM= -->
> The target depends only on the law of $B_t$, which is sampled exactly, so there is no time-stepping error. $\mathbb E|B_t|^{-p}<\infty$ iff $p<3$, so $X_t\in L^2$ and the standard error is meaningful; the lab requires agreement within 3 SE and 1% at $t\in\{0.5,1,2,5\}$, and the four values must decrease. Testing against $1/|x|$ tests the false martingale hypothesis, which the data reject.
> Ref: rules/06_semimartingales-quadratic-variation.md, Code patterns (inverse Bessel(3)); Labs/lab-06-semimartingales-quadratic-variation, tasks 2–3

Q: To show by simulation that $X=1/|B|$, $B$ a 3-dimensional Brownian motion from $x\ne0$, is a local but not a true martingale, Lab 06 uses $\tau_n=\inf\{t:X_t\ge n\}$. Which pair of estimates supports the claim, and what is the main threat?
- $\mathbb E X_t<X_0$ and $\mathbb E X_{t\wedge\tau_n}<X_0$; threat: Monte Carlo error larger than the gap
- $\mathbb E X_{t\wedge\tau_n}\approx X_0$ while $\mathbb E X_t<X_0$; threat: a grid-detected $\tau_n$ is late
- $\mathbb E X_{t\wedge\tau_n}\approx X_0$ and $\mathbb E X_t\approx X_0$; threat: heavy tails of $X_t$ hiding the decline
- $\mathbb E X_t>X_0$ while $\mathbb E X_{t\wedge\tau_n}\approx X_0$; threat: the convexity of $1/|y|$ adding a drift
<!-- YW5zOjE= -->
> The stopped process $X^{\tau_n}$ is bounded by $n$, hence a true martingale with mean $X_0$, while the unstopped mean falls: that contrast is the definition of a strict local martingale made visible. On a grid the crossing of level $n$ is detected late, so the stopped value overshoots and biases the stopped mean; vary the step to separate that bias from Monte Carlo error. A nonnegative local martingale is a supermartingale, so $\mathbb E X_t>X_0$ cannot occur.
> Ref: rules/06_semimartingales-quadratic-variation.md, Key concepts (Strict local martingales); Labs/lab-06-semimartingales-quadratic-variation, task 4
