---
quiz: "Class 07 — Stochastic Integration: foundations"
tags:
  foundations: "Foundations: construction and characterisation"
  formal-setup: "Formal setup: integrands and spaces"
  conditions: "Conditions: moments and Riemann sums"
  assumptions: "Assumptions and what each one buys"
  formal-results: "Formal statements: DCT, localised integral"
  empirics: "Numerical verification by simulation"
---

## foundations

Q: Which ordered outline matches the course's construction of $\int H\,dX$ for a continuous semimartingale $X=X_0+M+A$?
- Define $\int H\,dM$ pathwise as a Stieltjes integral for continuous $H$, extend by Riemann sums to progressive $H$, then add the $dA$ part
- Define Riemann sums at any evaluation point, show they converge a.s. for continuous $H$, and extend to $L^2(M)$ by a monotone class
- Elementary $H$ for $M\in\mathbb H^2$; isometry into $L^2(\mathbb P)$ at each $t$; extend by Fatou to locally bounded $H$; add $\int H\,dA$
- Elementary $H$ for $M\in\mathbb H^2$; isometry $L^2(M)\to\mathbb H^2$; extend by density; localise for local $M$; add $\int H\,dA$
<!-- YW5zOjM= -->
> The integral is built where it is an isometry: elementary integrands into $\mathbb H^2$, then the unique continuous extension to $L^2(M)$ using density of elementary processes, then stopping times for local martingales and $H\in L^2_{\rm loc}(M)$, and finally the Stieltjes integral against the FV part. A pathwise Stieltjes integral is impossible against Brownian paths, which have infinite variation, and Riemann sums converge only in probability and only at the left endpoint.
> Ref: rules/07_stochastic-integration.md, Key concepts (Spaces, Elementary integrands, Localisation); Le Gall (LG) 5.1 (deck: "Motivation 3: the construction in one picture")

Q: For $M\in\mathbb H^2$ and $H\in L^2(M)$, the course characterises $H\cdot M$ by a bracket identity. Which statement is correct?
- $H\cdot M$ is the unique element of $\mathbb H^2$ such that $\langle H\cdot M\rangle=H\cdot\langle M\rangle$ holds
- $H\cdot M$ is the unique element of $\mathbb H^2$ with $\langle H\cdot M,N\rangle=H\cdot\langle M,N\rangle$ for every $N\in\mathbb H^2$
- $H\cdot M$ is some element of $\mathbb H^2$ with $\langle H\cdot M,N\rangle=H^2\cdot\langle M,N\rangle$ for every $N\in\mathbb H^2$
- $H\cdot M$ is the unique local martingale with $\langle H\cdot M,M\rangle=H\cdot\langle M\rangle$, tested against $M$ alone
<!-- YW5zOjE= -->
> Testing against every $N\in\mathbb H^2$ is what gives uniqueness: if $X,X'$ both qualify, take $N=X-X'$ to get $\langle X-X'\rangle=0$, so $X=X'$. Every algebraic rule follows: $N=H\cdot M$ gives $\langle H\cdot M\rangle=H^2\cdot\langle M\rangle$ (squared, so the first option has the wrong power), and associativity and stopping follow the same way. Testing against $M$ alone does not determine the process.
> Ref: rules/07_stochastic-integration.md, Key concepts (Characterisation); Le Gall (LG) Thm. 5.4 (deck: "Proof, step 3", "Proof, step 4")

## formal-setup

Q: Which is the course's class of elementary integrands, for which $(H\cdot M)_t=\sum_iH_{(i)}(M_{t_{i+1}\wedge t}-M_{t_i\wedge t})$?
- $H=\sum_iH_{(i)}\mathbf 1_{(t_i,t_{i+1}]}$ with each $H_{(i)}$ bounded and $\mathcal F_{t_i}$-measurable
- $H=\sum_iH_{(i)}\mathbf 1_{[t_i,t_{i+1})}$ with each $H_{(i)}$ bounded and $\mathcal F_{t_{i+1}}$-measurable
- $H=\sum_iH_{(i)}\mathbf 1_{(t_i,t_{i+1}]}$ with each $H_{(i)}$ square-integrable and $\mathcal F_\infty$-measurable
- $H=\sum_iH_{(i)}\mathbf 1_{(t_i,t_{i+1}]}$ with each $H_{(i)}$ bounded and independent of $\mathcal F_{t_i}$
<!-- YW5zOjA= -->
> The coefficient on $(t_i,t_{i+1}]$ is known at the left endpoint, which is what makes the integral a martingale transform and the isometry hold; left-continuous intervals make $H$ predictable. A coefficient measurable only at $t_{i+1}$ anticipates the increment it multiplies, the most common way to break the construction; independence from $\mathcal F_{t_i}$ is neither needed nor sufficient.
> Ref: rules/07_stochastic-integration.md, Key concepts (Elementary integrands) (deck: "Elementary processes", "Pitfall 2: measurability of the integrand")

Q: For $M\in\mathbb H^2$, which is the course's integrand space $L^2(M)$?
- adapted $H$ with $\mathbb E\int_0^\infty H_s^2\,ds<\infty$, the norm weighted by Lebesgue time as for Brownian motion
- progressive $H$ with $\int_0^tH_s^2\,d\langle M\rangle_s<\infty$ a.s. for every $t$, the norm being that integral
- progressive $H$ with $\mathbb E\int_0^\infty H_s^2\,d\langle M\rangle_s<\infty$, a Hilbert space
- predictable $H$ with $\mathbb E\sup_tH_t^2<\infty$, a Banach space with the norm $\mathbb E[\sup_tH_t^2]^{1/2}$
<!-- YW5zOjI= -->
> The weight is $d\langle M\rangle$, which need not be absolutely continuous, so $dt$ is wrong for a general $M$. The a.s. finiteness condition defines the larger space $L^2_{\rm loc}(M)$ used after localisation; it gives no norm. With the expectation, $L^2(M)$ is an $L^2$ space of the measure $d\mathbb P\otimes d\langle M\rangle$ on progressive sets, hence Hilbert, and $H\mapsto H\cdot M$ is an isometry from it onto a subspace of $\mathbb H^2$.
> Ref: rules/07_stochastic-integration.md, Key concepts (Spaces) and Common pitfalls (deck: "The space $L^2(M)$")

## conditions

Q: Let $M$ be a continuous local martingale and $H\in L^2_{\rm loc}(M)$. Which condition makes $\mathbb E[(H\cdot M)_t]=0$ and $\mathbb E[(H\cdot M)_t^2]=\mathbb E\int_0^tH^2d\langle M\rangle$ hold?
- None: both identities hold for every $H\in L^2_{\rm loc}(M)$, because $H\cdot M$ is a continuous local martingale
- $\mathbb E\int_0^tH_s^2\,d\langle M\rangle_s<\infty$, making the integral an $\mathbb H^2$ martingale on $[0,t]$
- $\int_0^tH_s^2\,d\langle M\rangle_s<\infty$ a.s., exactly what $H\in L^2_{\rm loc}(M)$ adds to progressive measurability
- $H\ge0$, since a nonnegative integrand gives a nonnegative local martingale, which is then a true martingale
<!-- YW5zOjE= -->
> The moment identities are $\mathbb H^2$ facts and need $\mathbb E\int_0^tH^2d\langle M\rangle<\infty$; for $H\in L^2_{\rm loc}\setminus L^2$ the integral is only a local martingale, and both can fail (the 3-d inverse Bessel process is a stochastic integral with decreasing mean). A nonnegative integrand does not give a nonnegative integral, and a nonnegative local martingale is only a supermartingale.
> Ref: rules/07_stochastic-integration.md, Key concepts (Localisation) and Common pitfalls (deck: "Pitfall 3: moments after localisation")

Q: For a continuous semimartingale $X$ and an adapted process $H$, under which conditions do Riemann sums converge to $\int_0^tH\,dX$?
- Any evaluation point $s_i\in[t_i,t_{i+1}]$, $H$ continuous, mesh $\to0$; convergence almost surely
- Left endpoint $H_{t_i}$, $H$ merely progressive and locally bounded, mesh $\to0$; convergence in $L^2$
- Right endpoint $H_{t_{i+1}}$, $H$ continuous and adapted, mesh $\to0$; convergence in probability
- Left endpoint $H_{t_i}$, $H$ adapted with continuous paths, mesh $\to0$; convergence in probability
<!-- YW5zOjM= -->
> The left-point sums are integrals of the left-continuous step process $H^n_s=H_{t_i}$, which converges pointwise to $H$ when $H$ is continuous (or left-continuous) and is dominated by the locally bounded $\sup_{r\le s}|H_r|$; the stochastic DCT then gives convergence in probability. Right-point sums of $\int X\,dX$ converge to $\int X\,dX+\langle X\rangle_t$, a different limit; for a merely progressive $H$ the step approximation need not converge.
> Ref: rules/07_stochastic-integration.md, Key concepts (Stochastic dominated convergence); Le Gall (LG) Prop. 5.9 (deck: "Left-point Riemann sums", "Right-point sums fail")

## assumptions

Q: Why must Itô integrands be progressive (non-anticipating), and what goes wrong with $H_s=W_1$ for $s\le1$, $W$ a standard Brownian motion?
- Progressivity keeps each $H_{(i)}$ in the past of its increment, so cross terms vanish; "$\int_0^1W_1\,dW_s=W_1^2$" has mean $1$, not $0$
- Progressivity matters only for joint measurability in $(s,\omega)$; $H=W_1$ is progressive, so $\int_0^1W_1\,dW_s=W_1^2$ is an Itô integral
- Progressivity matters only when $\langle M\rangle$ is absolutely continuous; for Brownian motion $H=W_1$ is admissible, with mean $0$
- Progressivity makes $H$ continuous; $H=W_1$ is constant in $s$, hence continuous, and its integral is $W_1^2-1$, with mean $0$
<!-- YW5zOjA= -->
> $W_1$ is not $\mathcal F_s$-measurable for $s<1$, so $H$ is not adapted, let alone progressive. The isometry and the martingale property rely on each coefficient being known before its increment; "$W_1\cdot W_1$" anticipates, has mean $1$, and is not an Itô integral (anticipating calculus, Unit 15, gives a different object). KS need progressivity precisely when $\langle M\rangle$ may be singular with respect to Lebesgue measure.
> Ref: rules/07_stochastic-integration.md, Common pitfalls and Self-check question 7; Karatzas–Shreve (KS) 3.2 (deck: "Pitfall 2: measurability of the integrand")

Q: The Stratonovich integral $\int Y\circ dX=\int Y\,dX+\tfrac12\langle Y,X\rangle$ obeys the ordinary chain rule. Which assumption does it need, and what does Wong–Zakai say about it?
- $Y$ only progressive and in $L^2(X)$, as for Itô; smooth approximations of $W$ in the SDE converge to the Itô solution
- $Y$ a semimartingale; smooth approximations of $W$ converge to the Itô solution with an extra drift $-\tfrac12\sigma\sigma'$
- $Y$ a semimartingale (so $\langle Y,X\rangle$ exists); ODEs driven by smoothed $W$ converge to the Stratonovich solution
- $Y$ deterministic; for random integrands the Stratonovich sum diverges, and Wong–Zakai covers only additive noise
<!-- YW5zOjI= -->
> The correction term needs the bracket $\langle Y,X\rangle$, so $Y$ must be a semimartingale (for $Y=f'(X)$, $f\in C^2$ at least, $C^3$ for the clean chain rule). Wong–Zakai: ODEs $\dot X=b+\sigma\dot B^{(n)}$ with $C^1$ approximations $B^{(n)}\to B$ converge to the Stratonovich SDE, which is the Itô SDE with the extra drift $+\tfrac12\sigma\sigma'$. Smoothing the noise selects Stratonovich, not anticipating selects Itô; they agree when $\sigma$ does not depend on $x$.
> Ref: rules/07_stochastic-integration.md, Key concepts (Stratonovich integral) and Common pitfalls; Øksendal (OK) 3.3 (deck: "Why Stratonovich appears: Wong–Zakai")

## formal-results

Q: Which is the stochastic dominated convergence theorem for a continuous semimartingale $X$, as stated in the course?
- If $H^n\to H$ pointwise and $|H^n|\le K$, $K$ locally bounded progressive, then $(H^n\cdot X)_t\to(H\cdot X)_t$ a.s. for each $t$
- If $H^n\to H$ in $L^2(\mathbb P\otimes dt)$ and $|H^n|\le K$, $K$ integrable, then $\sup_{s\le t}|(H^n\cdot X)_s-(H\cdot X)_s|\to0$ in $L^2$
- If $H^n\to H$ pointwise and $|H^n|\le K$, $K$ locally bounded progressive, then $\sup_{s\le t}|(H^n\cdot X)_s-(H\cdot X)_s|\to0$ in probability
- If $H^n\to H$ pointwise with each $H^n$ progressive, then $\sup_{s\le t}|(H^n\cdot X)_s-(H\cdot X)_s|\to0$ in probability, with no domination
<!-- YW5zOjI= -->
> Hypotheses: pointwise convergence and a locally bounded progressive dominating process; conclusion: uniform-on-compacts convergence in probability. The proof localises so that $K$ and the brackets are bounded, applies ordinary dominated convergence to $\mathbb E\int(H^n-H)^2d\langle M\rangle$ and pathwise DCT to the FV part. Without domination there is no control; a.s. convergence is not claimed, and integrability of $K$ is not the right notion for a process.
> Ref: rules/07_stochastic-integration.md, Key concepts (Stochastic dominated convergence); Le Gall (LG) 5.1 (deck: "Stochastic dominated convergence")

Q: For a continuous local martingale $M$ and $H\in L^2_{\rm loc}(M)$, which statement about $H\cdot M$ is correct and complete?
- $H\cdot M$ is a continuous local martingale, and it is in $\mathbb H^2$ iff $\mathbb E\int_0^\infty H^2d\langle M\rangle<\infty$
- $H\cdot M$ is a continuous martingale, and it lies in $\mathbb H^2$ iff $\int_0^\infty H^2d\langle M\rangle<\infty$ almost surely
- $H\cdot M$ is a continuous local martingale, and it is a true martingale iff $H$ is bounded on every compact interval
- $H\cdot M$ is a continuous semimartingale with nonzero drift, unless $\mathbb E\int_0^\infty H^2d\langle M\rangle<\infty$
<!-- YW5zOjA= -->
> Localisation with $T_n=\inf\{t:\int_0^tH^2d\langle M\rangle+|M_t|\ge n\}$ yields a continuous local martingale, consistent across $n$ by the stopping rule; the $\mathbb H^2$ criterion is the isometry norm. Boundedness of $H$ is sufficient for a true martingale when $M$ is, say, Brownian, but not necessary; a.s. finiteness only gives $L^2_{\rm loc}$; and the integral never has a drift.
> Ref: rules/07_stochastic-integration.md, Key concepts (Localisation); Le Gall (LG) Thm. 5.6 (deck: "Extension to continuous local martingales")

## empirics

Q: Lab 07 tests the isometry for $H_t=\sin(W_t)\mathbf 1_{\{t\le\tau\}}$ on $[0,1]$, with $W$ a standard Brownian motion and $\tau=\inf\{t:W_t=\tfrac12\}$, using left-point sums. Which test design and interpretation are sound?
- Compare $\overline{I^2}$ and $\overline{\int H^2}$ on independent path sets; a $t$-statistic above 3 is expected from the $O(n^{-1/2})$ bias
- Compare $\overline{I^2}$ with $\int_0^1\mathbb E\sin^2(W_t)\,dt$ in closed form; the stopping indicator can be ignored since $|H|\le1$
- Compute $I$ with right-point sums for better accuracy; a passing test then confirms the theorem rather than the code
- Compute both sides on the same paths, report the mean difference with its SE and require $|t|\le3$; failure flags anticipation
<!-- YW5zOjM= -->
> On the same paths the difference $I^2-\int H^2$ has a small variance, and the left-point scheme satisfies the discrete isometry exactly in expectation, so a significant difference signals a bug: evaluating $H$ after its increment or updating $\mathbf 1_{\{t\le\tau\}}$ too early. Right-point sums produce the backward integral, whose mean is $\approx\mathbb E\int\cos(W)\mathbf 1_{\{t\le\tau\}}dt\ne0$, and ignoring the stopping changes the integrand.
> Ref: rules/07_stochastic-integration.md, Code patterns (isometry with a stopped integrand) (deck: worked example 4, "Numerical verification: threats")

Q: Lab 07 compares left, right and average ($\tfrac12(W_{t_i}+W_{t_{i+1}})$) Riemann sums for $\int_0^1W\,dW$, $W$ a standard Brownian motion, against their closed-form limits on $n$-cell grids. Which reading of the results is correct?
- All three errors fall like $n^{-1/2}$ (slope $-0.5\pm0.05$); the average sum is preferred, its constant in front of the rate being smallest
- Left and right errors fall like $n^{-1/2}$; the average sum has zero error at every $n$, an identity that tests the code, not the theorem
- Left and right errors fall like $n^{-1}$ (the variance rate of the quadratic variation); the average sum converges at rate $n^{-3/2}$
- The left error falls like $n^{-1/2}$, but the right sum diverges, because right-point sums of a Brownian integrand have no limit
<!-- YW5zOjE= -->
> Left and right sums differ from their limits by $\mp\tfrac12(\sum(\Delta W)^2-1)$, whose $L^2$ norm is exactly $1/\sqrt{2n}$: slope $-\tfrac12$ (errors, not variances, so not $n^{-1}$). The trapezoid sum $\sum\tfrac12(W_{t_i}+W_{t_{i+1}})\Delta W$ telescopes to $\tfrac12W_1^2$ for every partition, so its "error" is rounding: it verifies the code, not a convergence theorem. Right sums converge, to $\tfrac12(W_1^2+1)$.
> Ref: rules/07_stochastic-integration.md, Key concepts (Endpoints matter) and Code patterns (deck: "Numerical verification: results", "Numerical verification: threats")
