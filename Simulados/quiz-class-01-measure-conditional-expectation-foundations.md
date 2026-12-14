---
quiz: "Class 01 — Measure-theoretic probability and conditional expectation: foundations"
tags:
  foundations: "Foundations: what conditional expectation is"
  formal-setup: "Formal setup: σ-algebras as information"
  conditions: "Conditions: when each property holds"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal statements of the results"
  empirics: "Numerical verification by simulation and testing"
---

## foundations

Q: Let $X\in L^1(\Omega,\mathcal F,\mathbb P)$ and $\mathcal G\subseteq\mathcal F$ a sub-σ-algebra. Which statement is the definition of "$Y$ is a version of $\mathbb E[X\mid\mathcal G]$"?
- $Y$ is $\mathcal F$-measurable and integrable, with $\mathbb E[X\mathbf 1_G]=\mathbb E[Y\mathbf 1_G]$ for all $G\in\mathcal G$
- $Y$ is $\mathcal G$-measurable and integrable, with $\mathbb E[X\mathbf 1_G]=\mathbb E[Y\mathbf 1_G]$ for all $G\in\mathcal G$
- $Y$ is $\mathcal G$-measurable and integrable, with $\mathbb E[Y]=\mathbb E[X]$ and $\operatorname{Var}Y\le\operatorname{Var}X$
- On each $G\in\mathcal G$ with $\mathbb P(G)>0$, $Y=\mathbb E[X\mathbf 1_G]/\mathbb P(G)$ pointwise on $G$
<!-- YW5zOjE= -->
> Both $\mathcal G$-measurability and the identity on every $G\in\mathcal G$ are needed; the object is then unique a.s. With only $\mathcal F$-measurability, $Y=X$ would always qualify, so conditioning would do nothing. Matching the mean is one test set ($G=\Omega$) out of many. The elementary ratio works only on atoms of a partition; for non-atomic $\mathcal G$ the sets of positive measure overlap and the formula is inconsistent.
> Ref: rules/01_measure-conditional-expectation.md, Key concepts (Conditional expectation); SMIM Ch. 27

Q: Let $X\in L^2(\Omega,\mathcal F,\mathbb P)$ and $\mathcal G\subseteq\mathcal F$. Which property characterises $Y=\mathbb E[X\mid\mathcal G]$ within $L^2$?
- $Y$ minimises $\mathbb E(X-Z)^2$ over the linear span of a set of generators of $\mathcal G$
- $Y\in L^2(\mathcal G)$ and $\mathbb E[(X-Y)X]=0$, i.e. the residual is orthogonal to $X$
- $Y\in L^2(\mathcal G)$ and $\mathbb E[X-Y]=0$, i.e. the residual has mean zero
- $Y\in L^2(\mathcal G)$ and $\mathbb E[(X-Y)Z]=0$ for every $Z\in L^2(\mathcal G)$
<!-- YW5zOjM= -->
> $L^2(\mathcal G)$ is a closed subspace of the Hilbert space $L^2$, and $Y$ is the orthogonal projection onto it: the residual is orthogonal to the *whole subspace*, which is equivalent to minimising $\mathbb E(X-Z)^2$ over $Z\in L^2(\mathcal G)$. Projecting on the span of generators is linear regression, which coincides with conditional expectation only in special cases such as jointly Gaussian vectors. Mean-zero residual is the single test $Z=1$.
> Ref: rules/01_measure-conditional-expectation.md, Key concepts (Route 2, projection); SMIM Ch. 27

## formal-setup

Q: Let $\mathcal G=\sigma(B_1,\dots,B_m)$ where $\{B_1,\dots,B_m\}$ is a partition of $\Omega$ with $\mathbb P(B_i)>0$, and $X\in L^1$. Which formula is a version of $\mathbb E[X\mid\mathcal G]$?
- $\sum_{i=1}^m\frac{\mathbb E[X\mathbf 1_{B_i}]}{\mathbb P(B_i)}\mathbf 1_{B_i}$, constant on each cell
- $\sum_{i=1}^m\mathbb E[X\mathbf 1_{B_i}]\,\mathbf 1_{B_i}$, the contribution of each cell weighted by its indicator
- $\sum_{i=1}^m\frac{\mathbb E[X\mathbf 1_{B_i}]}{\mathbb P(B_i)}$, the sum of the cell averages of $X$
- $\sum_{i=1}^m\mathbb P(B_i)\,X\,\mathbf 1_{B_i}$, the variable $X$ reweighted by the size of its cell
<!-- YW5zOjA= -->
> A $\mathcal G$-measurable variable is constant on each atom $B_i$; testing the definition on $G=B_i$ forces the constant to be $\mathbb E[X\mathbf 1_{B_i}]/\mathbb P(B_i)$. Without the division the identity fails unless $\mathbb P(B_i)=1$; the sum of averages is a number, not a random variable; reweighting $X$ is not $\mathcal G$-measurable. In this setup "information" means knowing which cell $\omega$ lies in.
> Ref: rules/01_measure-conditional-expectation.md, Key concepts (Conditional expectation); deck class 01, "Information as a partition (finite case)"

Q: Let $X\in L^1$ and $Y$ a real random variable with a continuous distribution, so $\mathbb P(Y=y)=0$ for every $y$. What is the correct formal meaning of "$\mathbb E[X\mid Y=y]$"?
- $\mathbb E[X\mathbf 1_{\{Y=y\}}]/\mathbb P(Y=y)$, extended by continuity in $y$ from the discrete case
- $\lim_{\varepsilon\downarrow0}\mathbb E[X\mid |Y-y|<\varepsilon]$, which exists for every $y$ and is the unique answer
- $h(y)$, where $\mathbb E[X\mid Y]=h(Y)$ and $h$ is Borel and unique only $\mathbb P_Y$-a.e.
- $\mathbb E[X]$ for every $y$, since $\{Y=y\}$ is a null event and conditioning on it adds no information
<!-- YW5zOjI= -->
> By Doob–Dynkin, $\mathbb E[X\mid\sigma(Y)]=h(Y)$ for some Borel $h$, and $h$ is determined only $\mathbb P_Y$-a.e.; evaluating at a single $y$ picks a version (usually the continuous one, when it exists). Conditioning is relative to a σ-algebra, not to a null event: the Borel–Kolmogorov paradox shows that different limiting procedures for the same null set give different answers, so the $\varepsilon$-limit is not canonical and the ratio is $0/0$.
> Ref: rules/01_measure-conditional-expectation.md, Common pitfalls; deck class 01, Pitfall 1

## conditions

Q: Let $X\in L^1$, $\mathcal G\subseteq\mathcal F$ and $Z$ a random variable. Under which hypotheses does "taking out what is known", $\mathbb E[ZX\mid\mathcal G]=Z\,\mathbb E[X\mid\mathcal G]$ a.s., hold?
- $Z$ is $\mathcal G$-measurable and $ZX\in L^1$ (or $Z,X\ge0$ with values in $[0,\infty]$)
- $Z$ is $\mathcal G$-measurable, with no integrability needed since $X\in L^1$ already
- $Z$ is independent of $X$ and integrable, so that $\mathbb E[ZX]=\mathbb E Z\,\mathbb E X$
- $Z$ is bounded and $\mathcal F$-measurable, so that $ZX\in L^1$ automatically holds
<!-- YW5zOjA= -->
> The property needs $Z$ to be known given $\mathcal G$ ($\mathcal G$-measurable) and the left side to be defined ($ZX\in L^1$, or both nonnegative). With $Z$ unbounded and only $X\in L^1$, $ZX$ may not be integrable and $\mathbb E[ZX\mid\mathcal G]$ is undefined — the same failure that separates local martingales from martingales. Boundedness without $\mathcal G$-measurability does not let $Z$ out.
> Ref: rules/01_measure-conditional-expectation.md, Key concepts (Properties); deck class 01, Pitfall 2

Q: Let $X\in L^1$ and $\mathcal H\subseteq\mathcal G\subseteq\mathcal F$. Which pair of identities holds a.s.?
- $\mathbb E[\mathbb E[X\mid\mathcal G]\mid\mathcal H]=\mathbb E[X\mid\mathcal H]$ and $\mathbb E[\mathbb E[X\mid\mathcal H]\mid\mathcal G]=\mathbb E[X\mid\mathcal G]$
- $\mathbb E[\mathbb E[X\mid\mathcal G]\mid\mathcal H]=\mathbb E[X\mid\mathcal H]$ and $\mathbb E[\mathbb E[X\mid\mathcal H]\mid\mathcal G]=\mathbb E[X\mid\mathcal H]$
- $\mathbb E[\mathbb E[X\mid\mathcal G]\mid\mathcal H]=\mathbb E[X\mid\mathcal G]$ and $\mathbb E[\mathbb E[X\mid\mathcal H]\mid\mathcal G]=\mathbb E[X\mid\mathcal H]$
- Both orders equal $\mathbb E[X\mid\mathcal G\cap\mathcal H]$, and the nesting $\mathcal H\subseteq\mathcal G$ is not needed for it
<!-- YW5zOjE= -->
> The smaller σ-algebra wins in both orders: the tower property gives the first, and the second holds because $\mathbb E[X\mid\mathcal H]$ is already $\mathcal H\subseteq\mathcal G$-measurable, so conditioning on $\mathcal G$ leaves it unchanged. For non-nested $\mathcal G,\mathcal H$ the two iterated expectations differ in general, and neither need equal $\mathbb E[X\mid\mathcal G\cap\mathcal H]$.
> Ref: rules/01_measure-conditional-expectation.md, Key concepts (Properties); deck class 01, Pitfall 4

## assumptions

Q: Two probability measures $\mu,\nu$ on $(\Omega,\sigma(\mathcal C))$ satisfy $\mu(C)=\nu(C)$ for every $C\in\mathcal C$. Which hypothesis on $\mathcal C$ makes $\mu=\nu$ on $\sigma(\mathcal C)$, and why?
- $\mathcal C$ generates $\sigma(\mathcal C)$; generation alone suffices, by Carathéodory's extension
- $\mathcal C$ is closed under complements; then $\{A:\mu(A)=\nu(A)\}$ is a σ-algebra
- $\mathcal C$ is closed under countable unions; then $\{A:\mu(A)=\nu(A)\}$ is a monotone class
- $\mathcal C$ is a π-system; $\{A:\mu(A)=\nu(A)\}$ is a λ-system, so Dynkin's π–λ theorem applies
<!-- YW5zOjM= -->
> The class where two probability measures agree is always a λ-system (it contains $\Omega$, is closed under proper differences and increasing unions) but not in general closed under intersections. Dynkin's theorem bridges the gap when the generating class is a π-system. Agreement on a generating class that is not a π-system does not identify the measure — a standard pitfall; this is why finite-dimensional cylinder sets (a π-system) determine the law of a process.
> Ref: rules/01_measure-conditional-expectation.md, Key concepts (σ-algebras and generators); SMIM Ch. 5

Q: Let $H=(H_s)_{s\in[0,T]}$ be a real process on $(\Omega,\mathcal F,\mathbb P)$. What does the identity $\mathbb E\int_0^T|H_s|\,ds=\int_0^T\mathbb E|H_s|\,ds$ require, and what breaks without it?
- Each $H_s$ is $\mathcal F$-measurable; this alone makes $s\mapsto\mathbb E|H_s|$ measurable and Tonelli applies
- $\sup_s\mathbb E|H_s|<\infty$; boundedness of the integrand in $L^1$ is what Fubini needs on $[0,T]\times\Omega$
- $(s,\omega)\mapsto H_s(\omega)$ jointly measurable; without it $\int_0^T|H_s|\,ds$ need not be a random variable
- $H$ has continuous paths; continuity is the hypothesis of Tonelli and replaces measurability in $s$
<!-- YW5zOjI= -->
> Tonelli on the product $\mathcal B([0,T])\otimes\mathcal F$ with $|H|\ge0$ needs joint measurability (in later units: progressive measurability); nothing else. Measurability of each $H_s$ separately does not make the path integral measurable in $\omega$. An $L^1$ bound is a Fubini condition for signed integrands, not a substitute for measurability; continuity of paths is one sufficient way to get joint measurability, not the hypothesis itself.
> Ref: rules/01_measure-conditional-expectation.md, Key concepts (Product measures and Fubini–Tonelli); SMIM Ch. 14

## formal-results

Q: Let $X_n,X$ be random variables with $X\in L^1$. Which is the correct statement of Vitali's convergence theorem?
- $X_n\to X$ a.s. and $\sup_n\mathbb E|X_n|<\infty$ if and only if $X_n\to X$ in $L^1$
- $X_n\to X$ in probability and $\sup_n\mathbb E|X_n|<\infty$ if and only if $X_n\to X$ in $L^1$
- $\{X_n\}$ is uniformly integrable if and only if $X_n\to X$ a.s. and in $L^1$
- $X_n\to X$ in probability and $\{X_n\}$ uniformly integrable if and only if $X_n\to X$ in $L^1$
<!-- YW5zOjM= -->
> The hypotheses are convergence in probability (weaker than a.s.) plus uniform integrability, and the equivalence is with $L^1$ convergence. $L^1$-boundedness is strictly weaker than UI: $X_n=n\mathbf 1_{(0,1/n)}$ is bounded in $L^1$, converges a.s. to $0$, and has $\mathbb E X_n=1$. UI alone says nothing about convergence.
> Ref: rules/01_measure-conditional-expectation.md, Key concepts (Uniform integrability); SMIM Ch. 22

Q: Let $\{\mu_{t_1,\dots,t_n}\}$ be a consistent family of finite-dimensional laws indexed by finite sets $\{t_1,\dots,t_n\}\subset[0,\infty)$. What does Kolmogorov's extension theorem give, and what does it not give?
- A probability on $(\mathbb R^{[0,\infty)},\mathcal B^{\otimes[0,\infty)})$ with these marginals; path continuity is not an event there
- A probability on $C([0,\infty))$ with these marginals, provided the family is consistent under permutation and marginalisation
- A probability on $(\mathbb R^{[0,\infty)},\mathcal B^{\otimes[0,\infty)})$ with these marginals, under which paths are continuous a.s.
- A probability on $(\mathbb R^{[0,\infty)},\mathcal B^{\otimes[0,\infty)})$ with these marginals, unique only if the laws are Gaussian
<!-- YW5zOjA= -->
> Consistency yields a unique probability on the product σ-algebra, which only contains events depending on countably many coordinates. Continuity depends on uncountably many coordinates, so it is not measurable there; a continuous modification needs Kolmogorov–Čentsov (Unit 04). Uniqueness holds for any consistent family because cylinder sets form a π-system.
> Ref: rules/01_measure-conditional-expectation.md, Key concepts (Regular conditional distributions and Kolmogorov extension); Self-check 5

## empirics

Q: To test the defining property of $\mathbb E[X\mid\mathcal B_n]$ on a dyadic σ-algebra $\mathcal B_n$ by simulation, one forms residuals $X-\hat Y$ and checks $|t|\le3$ for $\overline{(X-\hat Y)Z}$ against $\mathcal B_n$-measurable $Z$. Why must $\hat Y$ be the exact cell means rather than the sample cell means?
- Sample cell means are biased by $O(2^{-n})$, so every $t$-statistic drifts away from zero as $n$ grows
- Exact means reduce variance, so the $3$ standard-error rule controls the family-wise error rate
- Sample cell means make the residuals orthogonal to every cell indicator by construction, so $\max|t|=0$
- Sample cell means are not $\mathcal B_n$-measurable, so the residual is not orthogonal in $L^2$
<!-- YW5zOjI= -->
> Within each cell, the in-sample residuals sum to zero exactly, so their product with any $\mathcal B_n$-measurable $Z$ averages to zero: the test cannot fail ($\max|t|=0.00$ in the deck's first run). A test that cannot reject is not a test; deterministic quantities should be computed deterministically (quadrature), leaving Monte Carlo noise only where it belongs. Sample cell means are unbiased and $\mathcal B_n$-measurable.
> Ref: rules/01_measure-conditional-expectation.md, Code patterns; deck class 01, "Numerical verification: threats"

Q: Under $\mathbb P$ let $X\sim N(0,1)$ and $D=\exp(\theta X-\theta^2/2)$, so $\mathbb E_{\mathbb P}D=1$ and $\operatorname{Var}_{\mathbb P}D=e^{\theta^2}-1$. A test checks $|\bar D-1|\le3\,\mathrm{SE}$ from $N$ iid draws. What is the main threat as $\theta$ grows?
- The test becomes too strict: the CLT standard error $\sqrt{(e^{\theta^2}-1)/N}$ is overstated, so the test rejects true identities
- $D$ is heavy-tailed: the estimated SE is itself noisy, and $\bar D$ is usually below $1$ because the mass sits in rare draws
- Simulation bias: $\bar D$ is a biased estimator of $\mathbb E_{\mathbb P}D$ when $\theta\neq0$, so $|\bar D-1|$ grows like $\theta^2$
- Multiple testing: with several $\theta$ the family-wise error rate is $\approx0.0027$ per test, so exceedances are expected
<!-- YW5zOjE= -->
> $\bar D$ is unbiased, but $D$ has variance $e^{\theta^2}-1$ and most of its mean comes from rare large draws: in a typical sample those draws are missing, $\bar D$ falls below 1, and the sample SE underestimates the truth, so the $3$-SE rule is unreliable rather than conservative. Multiple testing is a real but separate threat (and 0.0027 is the per-test, not family-wise, rate).
> Ref: rules/01_measure-conditional-expectation.md, Key concepts (Radon–Nikodým); deck class 01, Worked example 5 and "Numerical verification: threats"
