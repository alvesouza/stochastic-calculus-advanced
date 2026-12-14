---
quiz: "Class 11 — Markov Processes, Generators and the Martingale Problem: foundations"
tags:
  foundations: "Foundations: Markov processes and their generators"
  formal-setup: "Formal setup: Feller semigroups and the martingale problem"
  conditions: "Conditions: Dynkin and well-posedness"
  assumptions: "Assumptions and what breaks without them"
  formal-results: "Formal statements of the theorems"
  empirics: "Numerical verification and testing"
---

## foundations

Q: Let $E$ be a state space, $(Q_t)_{t\ge0}$ a family of transition kernels on $E$, and $X$ an $(\mathcal F_t)$-adapted process. Which definition of "$X$ is Markov with semigroup $(Q_t)$" is correct?
- $\mathbb E[f(X_{s+t})\mid\mathcal F_s]=Q_tf(X_s)$ for bounded measurable $f$ and all $s,t\ge0$, with $Q_0=\mathrm{Id}$ and $Q_{t+s}=Q_tQ_s$
- $\mathbb E[f(X_{s+t})\mid X_s]=Q_tf(X_s)$ for bounded measurable $f$ and all $s,t\ge0$, with $Q_0=\mathrm{Id}$ and $Q_{t+s}=Q_t+Q_s$
- $\mathbb E[f(X_{s+t})\mid\mathcal F_s]=Q_sf(X_t)$ for bounded measurable $f$ and all $s,t\ge0$, with $Q_0=\mathrm{Id}$ and $Q_{t+s}=Q_tQ_s$
- $\mathbb E[f(X_{s+t})\mid\mathcal F_s]=Q_tf(X_s)$ for bounded $f$ and every stopping time $s$, with $Q_0=\mathrm{Id}$ and $Q_{t+s}=Q_tQ_s$
<!-- YW5zOjA= -->
> The Markov property conditions on the whole past $\mathcal F_s$ and says the future depends on it only through $X_s$, at deterministic times; the semigroup law $Q_{t+s}=Q_tQ_s$ is Chapman–Kolmogorov (composition, not addition). Requiring it at every stopping time is the *strong* Markov property, a theorem for Feller processes with the augmented filtration, not the definition. Swapping $s$ and $t$ evaluates the kernel at the wrong time.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (Transition semigroups); Le Gall (LG) 6.1 (deck: "Markov processes (Le Gall Def.~6.2, Thm.~6.3)")

Q: Let $X$ be a Feller process with semigroup $(Q_t)$ on $C_0(E)$ and generator $L$, and $f,g\in C_0(E)$. Which statement characterises $f\in D(L)$ with $Lf=g$ through martingales?
- $f\in D(L)$ and $Lf=g$ iff $f(X_t)-\int_0^tg(X_s)ds$ is a $\mathbb P_x$-local martingale for some starting point $x\in E$
- $f\in D(L)$ iff $f\in C^2(E)$, and then $Lf=g$ is the second-order operator applied to $f$ pointwise on all of $E$
- $f\in D(L)$ and $Lf=g$ iff $f(X_t)-\int_0^tg(X_s)ds$ is a $\mathbb P_x$-martingale for every $x\in E$
- $f\in D(L)$ and $Lf=g$ iff $\mathbb E_xf(X_t)=f(x)+t\,g(x)$ for every $t\ge0$ and every starting point $x\in E$
<!-- YW5zOjI= -->
> One direction is $Q_tf-f=\int_0^tQ_sLf\,ds$ plus the Markov property; the converse (Le Gall Thm. 6.14) uses the martingale property under *every* $\mathbb P_x$ to get $Q_tf-f=\int_0^tQ_sg\,ds$, hence $(Q_tf-f)/t\to g$ in sup norm. One starting point, or a local martingale, does not pin down the operator. $\mathbb E_xf(X_t)=f(x)+tg(x)$ is only the first-order expansion as $t\downarrow0$. $C^2$ is not the domain: on $C_0$ one needs decay at infinity.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (Martingales from the generator); Le Gall (LG) 6.2 (deck: "Martingale characterisation of the generator (Le Gall Thm.~6.14)")

## formal-setup

Q: Let $E$ be locally compact and separable, $C_0(E)$ the continuous functions vanishing at infinity with the sup norm, and $(Q_t)$ a transition semigroup on $E$. Which list of properties defines a Feller semigroup?
- $Q_t$ maps bounded measurable functions to continuous ones, $Q_t1=1$, and $Q_tf(x)\to f(x)$ pointwise as $t\downarrow0$ for each $f\in C_b(E)$
- $Q_tf\in C_0(E)$ for $f\in C_0(E)$, $0\le Q_tf\le1$ whenever $0\le f\le1$, and $\|Q_tf-f\|_\infty\to0$ as $t\downarrow0$ for each $f\in C_0(E)$
- $Q_tf\in C_b(E)$ for $f\in C_b(E)$, $0\le Q_tf\le1$ whenever $0\le f\le1$, and $\|Q_tf-f\|_\infty\to0$ as $t\downarrow0$ for each $f\in C_b(E)$
- $Q_tf\in C_0(E)$ for $f\in C_0(E)$, $Q_t$ is self-adjoint on $L^2(E)$, and $\|Q_tf-f\|_{L^2}\to0$ as $t\downarrow0$ for each $f\in C_0(E)$
<!-- YW5zOjE= -->
> Feller (Le Gall Def. 6.7): $Q_t$ preserves $C_0$, is sub-Markov (positive, $\le1$), and is strongly continuous in sup norm on $C_0$; these give a generator on $C_0$, Hille–Yosida, a càdlàg modification and the strong Markov property. Smoothing bounded measurable functions is the *strong* Feller property, a different notion. Strong continuity on $C_b$ fails already for BM (take $f(x)=\cos(x^2)$). Self-adjointness on $L^2$ is a symmetric-process notion, not Feller.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (Feller semigroups); Le Gall (LG) 6.2 (deck: "Feller semigroups (Le Gall Def.~6.7)")

Q: Let $a=\sigma\sigma^\top$ and $b$ be coefficients on $\mathbb R^d$, $\mathcal Af=\tfrac12\sum a_{ij}\partial_{ij}f+\sum b_i\partial_if$, $x\in\mathbb R^d$, and $\omega$ the coordinate path on $C([0,\infty),\mathbb R^d)$. When does a probability $\mathbb P$ on $C([0,\infty),\mathbb R^d)$ solve the martingale problem for $(\mathcal A,x)$?
- $\mathbb P(\omega_0=x)=1$ and $f(\omega_t)-f(\omega_0)-\int_0^t\mathcal Af(\omega_s)ds$ is a $\mathbb P$-martingale for $f(y)=y_i$, $i\le d$, only
- $\mathbb P(\omega_0=x)=1$ and there is a $\mathbb P$-BM $W$ on the same space with $\omega_t=x+\int_0^tb\,ds+\int_0^t\sigma\,dW$ for all $t$
- $\mathbb P(\omega_0=x)=1$ and $f(\omega_t)-f(\omega_0)-\int_0^t\mathcal Af(\omega_s)ds$ is a $\mathbb P$-local martingale for some $f\in C^\infty_c$
- $\mathbb P(\omega_0=x)=1$ and $f(\omega_t)-f(\omega_0)-\int_0^t\mathcal Af(\omega_s)ds$ is a $\mathbb P$-martingale for every $f\in C^\infty_c$
<!-- YW5zOjM= -->
> The martingale problem is a statement about a law on path space alone: the start and the martingale property for every test function in $C^\infty_c$ (equivalently $C^2$ with localisation). Linear $f$ only identify the drift, not the brackets ($f=y_iy_j$ is needed too). Requiring a BM $W$ on the same space is the weak-solution formulation, which the equivalence theorem recovers (possibly after enlarging the space). One test function determines nothing.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (Martingale problem); Karatzas–Shreve (KS) 5.4 (deck: "The (local) martingale problem (KS Defs.~5.4.5, 5.4.10)")

## conditions

Q: Let $X$ be a Feller diffusion with generator $\mathcal A$, $f\in C^2_c$, and $\tau$ a stopping time. Under which condition does Dynkin's formula $\mathbb E_xf(X_\tau)=f(x)+\mathbb E_x\int_0^\tau\mathcal Af(X_s)ds$ hold, and what goes wrong otherwise?
- It holds for every a.s. finite $\tau$, since $f(X_{t\wedge\tau})$ is bounded; for $\tau_a$ of BM with $f(y)=y$ near $[0,a]$ it gives $a=0$ correctly
- It needs $\tau$ bounded; $\mathbb E_x\tau<\infty$ is never enough, as the integral $\int_0^\tau\mathcal Af(X_s)ds$ need not be integrable then
- It needs $\mathbb E_x\tau<\infty$; for $\tau_a$ of BM from $0$ ($\mathbb E\tau_a=\infty$), $f(y)=y$ would give $a=0$, so use $\tau\wedge n$
- It needs only $f\in C^2$ with no condition on $\tau$ beyond $\tau<\infty$ a.s., the compact support of $f$ supplying all integrability
<!-- YW5zOjI= -->
> $M^f$ is a martingale, so optional stopping applies at $\tau\wedge n$; to pass to $n\to\infty$ one needs $|\int_0^\tau\mathcal Af|\le\|\mathcal Af\|_\infty\tau$ integrable, i.e. $\mathbb E_x\tau<\infty$. Without it the formula can fail: BM from $0$ hits $a$ a.s., but with $f(y)=y$ (so $\mathcal Af=0$) it would say $a=0$. Bounded $\tau$ is sufficient, not necessary; an a.s. finite $\tau$ is not enough.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (Dynkin's formula) and Common pitfalls; Øksendal (OK) 7.4 (deck: "Pitfalls (2/4): Dynkin with $\E_x\tau=\infty$")

Q: Let $a$ and $b$ be the coefficients of the martingale problem for $\mathcal A=\tfrac12\sum a_{ij}\partial_{ij}+\sum b_i\partial_i$ on $\mathbb R^d$. Which hypotheses does the Stroock–Varadhan theorem use to give well-posedness from every starting point?
- $a$ bounded, continuous and uniformly positive definite, $b$ bounded measurable: no regularity on $b$ and no Lipschitz condition on $a$
- $a$ bounded and Lipschitz and uniformly positive definite, $b$ bounded and Lipschitz: the conditions of Itô's theorem for the SDE
- $a$ bounded, continuous and only nonnegative definite, $b$ bounded measurable: degeneracy being handled by enlarging the space
- $a$ bounded and measurable and uniformly positive definite, $b$ bounded measurable: continuity of $a$ being needed only in $d=1$
<!-- YW5zOjA= -->
> Stroock–Varadhan: continuity and uniform ellipticity of $a$ plus bounded measurable $b$ suffice for existence and uniqueness of the martingale problem, far beyond the Lipschitz theory. Uniform positive definiteness is essential (degenerate $a$ can lose uniqueness, cf. $\sigma(x)=|x|^\alpha$, $\alpha<\tfrac12$); enlarging the space handles degeneracy in the *construction* of $W$, not in uniqueness. Measurable $a$ is not enough in $d\ge3$, so continuity is not a 1-d technicality.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (Martingale problem, Stroock–Varadhan statement); Karatzas–Shreve (KS) 5.4.D–E (deck: "Existence and uniqueness results (KS \S5.4.D--E)")

## assumptions

Q: Let $W$ be a one-dimensional Brownian motion with Feller semigroup on $C_0(\mathbb R)$ and generator $L$, and $f(x)=x^2$. Which statement about $f$ and the generator is correct?
- $f\in D(L)$ with $Lf=1$, since $f\in C^2$ and $(Q_tf-f)/t=1$ exactly for every $t>0$, uniformly in $x$
- $f\in D(L)$ with $Lf=1$, but only after modifying $f$ outside a ball, which leaves $L$ unchanged everywhere on $\mathbb R$
- $f\notin D(L)$, but $f(W_t)-t$ is not a martingale either, since $f\notin C_0$ breaks every martingale property
- $f\notin D(L)$ because $f\notin C_0(\mathbb R)$, although $f(W_t)-\int_0^t\tfrac12f''(W_s)ds=W_t^2-t$ is still a martingale
<!-- YW5zOjM= -->
> The domain is part of the generator: $D(L)\subset C_0$, so $x^2$ is not in it, even though $\tfrac12f''=1$ and $(Q_tf-f)/t=1$ (the limit exists, but not inside $C_0$). The martingale $W_t^2-t$ exists anyway, via Itô's formula: the "extended generator" acts on $C^2$ functions with localisation. Modifying $f$ outside a ball gives an element of $D(L)$ that agrees with $\tfrac12f''$ only inside the ball, which is why Dynkin-type arguments stop at the exit time.
> Ref: rules/11_markov-generators-martingale-problem.md, Common pitfalls (domain) (deck: "Pitfalls (1/4): the domain is part of the generator")

Q: Let $\sigma$ be a $d\times m$ matrix function, $a=\sigma\sigma^\top$, $b$ a drift, and $U$ an $m\times m$ orthogonal matrix. What does the martingale problem for $\mathcal A=\tfrac12\sum a_{ij}\partial_{ij}+\sum b_i\partial_i$ identify, and what does it not?
- It identifies $\sigma$ up to sign, so the weak solutions of $dX=b\,dt+\sigma\,dW$ and $dX=b\,dt-\sigma\,dW$ share a law, unlike those with $\sigma U$
- It identifies only $a=\sigma\sigma^\top$: the SDEs with $\sigma$ and with $\sigma U$ have the same martingale problem and so the same weak-solution laws
- It identifies $\sigma$ completely when $a$ is uniformly positive definite, so different square roots of $a$ give different martingale problems
- It identifies $a$ and $\sigma$ together, since the bracket $\langle M^i,M^j\rangle=\int\sigma_{ij}ds$ determines each entry of $\sigma$
<!-- YW5zOjE= -->
> The bracket recovered from $f=y_iy_j$ is $\int a_{ij}(X)ds$; since $(\sigma U)(\sigma U)^\top=\sigma\sigma^\top$, every square root of $a$ gives the same operator, hence the same laws. Uniform ellipticity makes $\sigma$ invertible (so $W$ can be read off on the same space), but it does not single out one square root. The law of the solution depends on $\sigma$ only through $a$; pathwise objects such as $W$ do depend on the choice.
> Ref: rules/11_markov-generators-martingale-problem.md, Common pitfalls (only $a=\sigma\sigma^\top$ is identified); Karatzas–Shreve (KS) 5.4.B (deck: "Pitfalls (3/4): $a$ versus $\sigma$, and the factor $\frac12$")

## formal-results

Q: Let $L$ be a linear operator on $C_0(E)$ with domain $D(L)$, $E$ locally compact and separable. Which statement of the Hille–Yosida theorem, as used for Feller semigroups, is correct?
- $L$ generates a Feller semigroup iff $D(L)$ is dense, $L$ obeys the positive maximum principle, and $\lambda-L$ has dense range for some $\lambda>0$
- $L$ generates a Feller semigroup iff $D(L)$ is dense, $L$ is dissipative in $L^2(E)$, and $\lambda-L$ is injective for every $\lambda>0$
- $L$ generates a Feller semigroup iff $D(L)=C_0(E)$, $L$ satisfies the positive maximum principle, and $\lambda-L$ is surjective for one $\lambda$
- $L$ generates a Feller semigroup iff $D(L)$ is dense and $L$ is a second-order differential operator with nonnegative-definite coefficients
<!-- YW5zOjA= -->
> The positive maximum principle (if $f$ has a nonnegative maximum at $x_0$, then $Lf(x_0)\le0$) encodes positivity and sub-Markovianity; dense domain plus dense range of $\lambda-L$ give, after closure, the resolvent $(\lambda-L)^{-1}$ and the semigroup. Generators are typically unbounded, so $D(L)=C_0$ is wrong (it would force $L$ bounded). $L^2$-dissipativity is the Hilbert-space version, not the Feller one; and generators need not be differential operators (Poisson, Lévy).
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (Hille–Yosida statement) and Self-check 7; Le Gall (LG) 6.2 (deck: "Hille--Yosida (statement)")

Q: Let $X$ be a Markov process with a Feller semigroup on $C_0(E)$ and $(\mathcal F_t)$ its natural filtration. Which statement of the regularity theorem is correct?
- $X$ has a continuous modification, and it is strong Markov with respect to the raw natural filtration $(\mathcal F_t)$ without augmentation
- $X$ has a càdlàg modification, which is Markov but in general not strong Markov, even with the augmented filtration $(\mathcal F_{t+})$
- $X$ has a continuous modification, which is strong Markov with respect to the augmented filtration, because the semigroup is strongly continuous
- $X$ has a càdlàg modification, and with the augmented filtration this modification is strong Markov at every stopping time $\tau$
<!-- YW5zOjM= -->
> Le Gall Thms. 6.15 and 6.17: the supermartingales $e^{-\lambda t}R_\lambda f(X_t)$ have regular versions, which yields a càdlàg (not continuous: Poisson is Feller) modification; with the usual augmentation, right-continuity of paths and continuity of $Q_tf$ give the strong Markov property via dyadic approximation of $\tau$. Strong continuity of the semigroup does not make paths continuous. The raw filtration is not enough for stopping-time arguments.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (Path regularity and strong Markov); Le Gall (LG) 6.3–6.4 (deck: "Strong Markov property (Le Gall Thm.~6.17)")

## empirics

Q: Let $X$ be the Ornstein–Uhlenbeck process with generator $\mathcal Af=-\kappa xf'+\tfrac12\sigma^2f''$, $f$ smooth, and $h$ a time step. Which numerical test of $(Q_hf-f)(x)/h\to\mathcal Af(x)$ is sound?
- Estimate $Q_hf(x)$ by Monte Carlo with $n$ exact OU steps and check that $(Q_hf-f)/h$ approaches $\mathcal Af$ as $h\to0$ with $n$ fixed
- Compute $Q_hf(x)$ by quadrature of the exact transition, and check that the error $|(Q_hf-f)/h-\mathcal Af|$ has log–log slope $1$ in $h$
- Compute $Q_hf(x)$ from one Euler step by quadrature, and check that the error $|(Q_hf-f)/h-\mathcal Af|$ has log–log slope $\tfrac12$ in $h$
- Estimate $Q_hf(x)$ by Monte Carlo with $n\propto h^{-1}$ exact OU steps, since the error $n^{-1/2}/h$ then shrinks like $h^{-1/2}$
<!-- YW5zOjE= -->
> The quantity is a difference quotient with an $O(h)$ bias; Monte Carlo adds noise of order $n^{-1/2}/h$, which *grows* as $h\to0$ at fixed $n$ and still diverges for $n\propto h^{-1}$. Quadrature against the exact transition (Gauss–Hermite) has no sampling noise, and the error's log–log slope should be $1$ (deck: $0.998$). One Euler step reproduces $\mathcal Af$ to first order as well, but it tests the scheme, not the semigroup, and the expected slope is not $\tfrac12$.
> Ref: rules/11_markov-generators-martingale-problem.md, Code patterns (deck: "Numerical verification: how and what can go wrong")

Q: Let $X$ be a CIR or OU process with a known stationary law $\pi$, simulated by its exact transition as one long chain $X_0,X_h,X_{2h},\dots$ from a fixed start. Which test that the chain's empirical law matches $\pi$ is sound?
- Apply a Kolmogorov–Smirnov test to all chain values at once, since the exact transition makes every sample an exact draw from $\pi$
- Compare only the sample mean with the mean of $\pi$ within 3 SE, using the i.i.d. formula $s/\sqrt n$ for the standard error
- Discard a burn-in, thin the chain (or use batch means) to remove autocorrelation, then apply a Kolmogorov–Smirnov test against $\pi$
- Run many short chains from the same fixed start and pool their final values, since short chains are nearly independent of the start
<!-- YW5zOjI= -->
> Consecutive values of one chain are autocorrelated, and the early ones carry the initial condition: a KS test on raw values uses the wrong effective sample size and rejects too often; the i.i.d. SE $s/\sqrt n$ understates the error for the same reason. Burn-in plus thinning (or batch means) restores approximate independence; the deck's checks pass with KS $p=0.086$ (OU) and $p=0.673$ (CIR). Short chains from a fixed start are far from stationarity, the opposite of independent of it.
> Ref: rules/11_markov-generators-martingale-problem.md, Key concepts (One-dimensional diffusions, stationary laws) (deck: "Numerical verification: results (seed 11)")
