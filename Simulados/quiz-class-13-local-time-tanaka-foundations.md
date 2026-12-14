---
quiz: "Class 13 — Local Time and Tanaka's Formula: foundations"
tags:
  foundations: "Foundations: definition, condition and result together"
  formal-setup: "Formal setup: semimartingale, sign convention, Skorokhod problem"
  conditions: "Defining conditions: support of local time, occupation identity"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal statements: occupation formula and Lévy's theorem"
  empirics: "Numerical verification of local time"
---

## foundations

Q: Let $X$ be a continuous semimartingale, $a\in\mathbb R$, and $\mathrm{sgn}(x)=\mathbf 1_{x>0}-\mathbf 1_{x\le0}$. Which statement correctly gives the definition of the local time $L^a$, the condition that pins it down, and the identity that justifies the name?
- $L^a$ is the continuous increasing process with $|X_t-a|=|X_0-a|+\int_0^t\mathrm{sgn}(X_s-a)dX_s+L^a_t$; it is unique because $\int\mathrm{sgn}\,dX$ is a true martingale; $L^a_t=\mathrm{Leb}\{s\le t:X_s=a\}$
- $L^a$ is the continuous increasing process with $|X_t-a|=|X_0-a|+\int_0^t\mathrm{sgn}(X_s-a)dX_s+L^a_t$; $dL^a$ is carried by $\{X=a\}$; $L^a_t$ is a version of $\frac{d}{da}\int_0^t\mathbf 1_{\{X_s\le a\}}ds$ for any $X$
- $L^a$ is the continuous increasing process with $|X_t-a|=|X_0-a|+\int_0^t\mathrm{sgn}(X_s-a)dX_s+L^a_t$; $dL^a$ is carried by $\{X=a\}$; $a\mapsto L^a_t$ is the density of $\int_0^t\varphi(X_s)d\langle X\rangle_s$
- $L^a$ is the continuous increasing process with $|X_t-a|=|X_0-a|+\int_0^t\mathrm{sgn}(X_s-a)dX_s+\tfrac12L^a_t$; $dL^a$ is carried by $\{X=a\}$; $a\mapsto L^a_t$ is the density of $\int_0^t\varphi(X_s)ds$
<!-- YW5zOjI= -->
> Tanaka's formula defines $L^a$ as the increasing remainder after Itô's formula for $|x-a|$ fails at the kink; it grows only on $\{X=a\}$, and the occupation-times formula makes $a\mapsto L^a_t$ the density of the occupation measure against $d\langle X\rangle$. The time spent at $a$ is (typically) zero, not $L^a_t$; densities are against $d\langle X\rangle$, not $ds$, unless $\langle X\rangle_t=t$; the $\tfrac12$ belongs to the $(x-a)^+$ form, not the $|x-a|$ one.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Tanaka's formula; Occupation-times formula); Le Gall (LG) 9.1 "Tanaka's Formula and the Definition of Local Times", 9.2

Q: For a continuous semimartingale $X$ and a function $f:\mathbb R\to\mathbb R$, which statement correctly says when Itô's formula must be replaced, what replaces it, and how the two relate?
- When $f$ is a difference of convex functions, $f(X_t)=f(X_0)+\int_0^tf'_-(X_s)dX_s+\tfrac12\int L^a_t\,f''(da)$; Itô's formula is the case $f''(da)=f''(a)da$, via the occupation formula
- When $f$ is merely continuous on $\mathbb R$, $f(X_t)=f(X_0)+\int_0^tf'_-(X_s)dX_s+\tfrac12\int L^a_t\,f''(da)$; Itô's formula is the case $f''(da)=f''(a)da$, via the occupation formula
- When $f$ is a difference of convex functions, $f(X_t)=f(X_0)+\int_0^tf'_-(X_s)dX_s+\int L^a_t\,f''(da)$; Itô's formula is the case $f''(da)=f''(a)da$, via the occupation formula
- When $f$ is a difference of convex functions, $f(X_t)=f(X_0)+\int_0^tf'(X_s)dX_s+\tfrac12\int_0^tf''(X_s)d\langle X\rangle_s$ with $f''$ taken a.e.; no local-time term is ever needed
<!-- YW5zOjA= -->
> The Itô–Tanaka (Meyer) formula requires $f''$ to be a signed Radon measure, which is exactly the difference-of-convex class; the occupation formula turns $\tfrac12\int L^af''(a)da$ into $\tfrac12\int f''(X)d\langle X\rangle$ when $f''$ is a density. The "a.e. second derivative" option fails for $|x|$: $f''=0$ a.e. and the formula would lose $L^0$. A merely continuous $f$ has no measure $f''$; the missing $\tfrac12$ mixes conventions.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Itô–Tanaka / Meyer formula); Le Gall (LG) 9.2; Karatzas–Shreve (KS) 3.6.D "A generalized Ito rule for convex functions"

## formal-setup

Q: The Skorokhod problem for a continuous path $y$ with $y(0)\ge0$ asks for a pair $(z,k)$ of continuous functions. Which list of requirements is the correct formulation, the one whose solution is unique and equals $k(t)=\max_{s\le t}(-y(s))^+$?
- $z=y+k\ge0$; $k$ nondecreasing with $k(0)=0$; $\int_0^\infty\mathbf 1_{\{y(s)>0\}}dk(s)=0$, so $k$ grows only while $y\le0$
- $z=y+k\ge0$; $k$ of finite variation with $k(0)=0$; $\int_0^\infty\mathbf 1_{\{z(s)>0\}}dk(s)=0$, so $k$ moves only when $z=0$
- $z=y+k\ge0$; $k$ nondecreasing with $k(0)=0$; $k$ is the smallest such process, with no condition on where $dk$ lives
- $z=y+k\ge0$; $k$ nondecreasing with $k(0)=0$; $\int_0^\infty\mathbf 1_{\{z(s)>0\}}dk(s)=0$, so $k$ grows only when $z=0$
<!-- YW5zOjM= -->
> Positivity of $z$, monotonicity of $k$ from $0$, and the complementarity condition $\int\mathbf 1_{\{z>0\}}dk=0$ together give uniqueness. With finite variation instead of monotone, $k$ could push down as well as up and uniqueness breaks; the condition must be on $z$, not on $y$ ($k$ keeps growing while $y<0$ only when $z$ hits $0$). Minimality is a consequence, not the definition used in the course.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Skorokhod problem and reflected BM), Self-check question 3; Karatzas–Shreve (KS) 3.6.C "Reflected Brownian motion and the Skorohod equation"

Q: Le Gall's convention is $\mathrm{sgn}(x)=\mathbf 1_{x>0}-\mathbf 1_{x\le0}$, so $\mathrm{sgn}(0)=-1$; another convention takes $\mathrm{sgn}(0)=0$. For a continuous semimartingale $X$ with local time $L^a$ at a level $a$, when does the choice change the Tanaka integral $\int_0^t\mathrm{sgn}(X_s-a)dX_s$?
- Never: the two integrands differ only on $\{X_s=a\}$, which is a null set for $ds\otimes\mathbb P$ for every continuous semimartingale $X$
- Only for $X$ a Brownian motion: there the level set $\{s:W_s=a\}$ is uncountable, so the integral sees the value of $\mathrm{sgn}(0)$
- When $X$ has a finite-variation part $A$ with $\int\mathbf 1_{\{X_s=a\}}dA_s\ne0$; for BM, $\{s:W_s=a\}$ is Lebesgue-null and both agree
- When $X$ has a martingale part $M$ with $\int\mathbf 1_{\{X_s=a\}}d\langle M\rangle_s\ne0$; for BM, $\{s:W_s=a\}$ is Lebesgue-null and both agree
<!-- YW5zOjI= -->
> The integrands differ by $\mathbf 1_{\{X=a\}}$ times a constant. Against $dM$ the difference has bracket $\int\mathbf 1_{\{X=a\}}d\langle X\rangle=0$ by the occupation formula, so it vanishes; against $dA$ it is $\int\mathbf 1_{\{X=a\}}dA$, which can be nonzero (e.g. $|W|$ at $0$). For BM the zero set is Lebesgue-null, so the convention is irrelevant there. The option with $d\langle M\rangle$ names a quantity that is always zero.
> Ref: rules/13_local-time-tanaka.md, Common pitfalls (sign convention), Key concepts (Regularity in $a$); Le Gall (LG) 9.1–9.2

## conditions

Q: Let $X$ be a continuous semimartingale and $L^a$ its local time at a level $a$. Which property is the support condition that local time satisfies, and what does it say?
- $\int_0^\infty\mathbf 1_{\{X_s\ne a\}}\,dL^a_s=0$ a.s.: the measure $dL^a$ charges only times at which $X$ sits at $a$, although $\mathrm{Leb}\{s:X_s=a\}$ may be $0$
- $\int_0^\infty\mathbf 1_{\{X_s=a\}}\,dL^a_s=0$ a.s.: the measure $dL^a$ charges only times at which $X$ is away from $a$, as $X$ spends no time there
- $\int_0^\infty\mathbf 1_{\{X_s\ne a\}}\,d\langle X\rangle_s=0$ a.s.: the measure $d\langle X\rangle$ charges only times at which $X$ sits at the level $a$
- $L^a_t=\int_0^t\mathbf 1_{\{X_s=a\}}\,d\langle X\rangle_s$ a.s.: the local time is the $\langle X\rangle$-measure of the time that $X$ spends at the level $a$
<!-- YW5zOjA= -->
> $dL^a$ is singular: it lives on the level set $\{X=a\}$, a Lebesgue-null set for BM, which is why $L^a$ is continuous, increasing and yet flat almost everywhere. The last option is zero by the occupation formula, so it cannot define a nontrivial $L^a$; the second option inverts the support; $d\langle X\rangle$ does not live on a level set.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Tanaka's formula: Support); Le Gall (LG) 9.1

Q: The occupation-times formula reads $\int_0^t\varphi(X_s)\,d\langle X\rangle_s=\int_{\mathbb R}\varphi(a)L^a_t\,da$ for a continuous semimartingale $X$. Which reading of its quantifiers is the one the course proves, and why does it matter?
- For each fixed $\varphi\ge0$ Borel and $t\ge0$ it holds a.s.; the null set depends on $(\varphi,t)$, which suffices to define $L^a_t$ for each $a$ separately
- A.s., simultaneously for all nonnegative Borel $\varphi$ and all $t\ge0$; one null set then serves every window $\mathbf 1_{(a-\epsilon,a+\epsilon)}$ at once
- A.s., simultaneously for all continuous $\varphi$ with compact support only; Borel $\varphi$ such as indicators need a separate limit argument for each level $a$
- A.s., simultaneously for all nonnegative Borel $\varphi$ and all $t\ge0$, with $ds$ in place of $d\langle X\rangle_s$ whenever $X$ is a continuous local martingale
<!-- YW5zOjE= -->
> The statement is "a.s., for every nonnegative Borel $\varphi$ and $t$": a single exceptional set, obtained from a countable determining class plus a monotone-class argument. This is what allows uncountably many test functions at once (all windows, all levels) in the approximation results. Continuous compactly supported $\varphi$ is the step of the proof, not the statement; $ds$ replaces $d\langle X\rangle$ only when $\langle X\rangle_t=t$.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Occupation-times formula), Self-check question 2; Le Gall (LG) 9.2

## assumptions

Q: Local time $L^a_t$ of a continuous semimartingale $X=X_0+M+A$ ($M$ continuous local martingale, $A$ finite variation) is jointly continuous in $t$ and càdlàg in $a$. What does the extra assumption $A\equiv0$ (a continuous local martingale) buy, and what breaks without it?
- It buys joint continuity in $(a,t)$; without it $a\mapsto L^a_t$ can jump by $2\int_0^t\mathbf 1_{\{X_s=a\}}dM_s$, as for $X=|W|$ at $a=0$
- It buys a version of $L^a_t$ that is differentiable in $a$; without it $a\mapsto L^a_t$ is only Hölder of order below $\tfrac12$, as for BM
- It buys $L^a_t=0$ for every $a$; without it $L^a_t$ is positive at every level the path visits, as $|W|$ does at $a=0$
- It buys joint continuity in $(a,t)$; without it $a\mapsto L^a_t$ can jump by $2\int_0^t\mathbf 1_{\{X_s=a\}}dA_s$, as for $X=|W|$ at $a=0$
<!-- YW5zOjM= -->
> The jump formula $L^a_t-L^{a-}_t=2\int\mathbf 1_{\{X=a\}}dA$ shows the discontinuity comes from the finite-variation part charging a level set; with $A=0$ (e.g. BM) Trotter's theorem gives bicontinuity (Hölder $<\tfrac12$ in $a$, which is a property of BM, not what breaks). The $dM$ version is wrong: the martingale part never charges a level set in this way. Local martingales have nonzero local time.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Regularity in $a$), Common pitfalls; Le Gall (LG) 9.2; Karatzas–Shreve (KS) 3.6.B "The Trotter existence theorem"

Q: The Itô–Tanaka formula $f(X_t)=f(X_0)+\int_0^tf'_-(X_s)dX_s+\tfrac12\int L^a_tf''(da)$ assumes that $f$ is a difference of two convex functions. What does this assumption buy, and which function shows what breaks without it?
- It makes $f$ globally Lipschitz so $\int f'_-(X)dX$ is a true martingale; $f(x)=x^2$ is the counterexample, as its derivative is unbounded
- It makes $f''$ a signed Radon measure and $f'_-$ locally bounded; $f(x)=|x|^{1/2}$ fails it, as $f''$ is not locally finite at $0$
- It makes $f$ twice differentiable off a finite set; $f(x)=|x|$ fails it, as $f''$ is a point mass at $0$ that the formula cannot use
- It makes $f''$ a signed Radon measure and $f'_-$ locally bounded; $f(x)=|x|^{3/2}$ fails it, as $f'$ is not of bounded variation at $0$
<!-- YW5zOjE= -->
> The formula needs $f'_-$ locally bounded (to integrate against $dX$) and $f''(da)$ a Radon measure (to integrate $L^a_t$ against). $|x|^{1/2}$ has $f'\sim\tfrac12|x|^{-1/2}$, unbounded near $0$, and $f''$ not locally finite. $|x|$ is the model DC function, with $f''=2\delta_0$; $|x|^{3/2}$ is $C^1$ with integrable $f''$, so it is DC; $x^2$ is convex, and the formula is local, needing no global Lipschitz bound.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Itô–Tanaka / Meyer formula); Le Gall (LG) 9.2; Karatzas–Shreve (KS) 3.6.D

## formal-results

Q: Let $W$ be a standard Brownian motion from $0$, $L^0$ its local time at $0$ in the convention $|W|=\int\mathrm{sgn}(W)dW+L^0$, and $M_t=\max_{s\le t}W_s$. Which is the complete statement of Lévy's theorem as the course gives it?
- $(|W_t|,L^0_t)=(M_t-W_t,M_t)$ for all $t\ge0$ almost surely, as an identity between processes on one probability space
- $|W_t|\overset d=M_t-W_t$ and $L^0_t\overset d=M_t$ for each fixed $t\ge0$, separately, with no claim about the joint law of the pairs
- $(|W_t|,L^0_t)_{t\ge0}\overset d=(M_t-W_t,M_t)_{t\ge0}$ as processes, so in particular $L^0_t\overset d=M_t\overset d=|W_t|$
- $(|W_t|,\tfrac12L^0_t)_{t\ge0}\overset d=(M_t-W_t,M_t)_{t\ge0}$ as processes, so in particular $L^0_t\overset d=2M_t\overset d=2|W_t|$
<!-- YW5zOjI= -->
> The theorem is an equality in law of two-dimensional processes; the proof gets a pathwise identity with the auxiliary BM $-\beta$ (not with $W$ itself), so it is not an a.s. identity in terms of $W$. Marginal statements are consequences, strictly weaker. In the stated convention $\mathbb EL^0_t=\sqrt{2t/\pi}=\mathbb EM_t$, which rules out the factor $\tfrac12$.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Lévy's theorem), Learning goals; Karatzas–Shreve (KS) 3.6.C; Le Gall (LG) 9.4 "The Local Time of Linear Brownian Motion"

Q: Which is the correct statement of Tanaka's formula as a theorem, with its hypotheses, for a level $a\in\mathbb R$ and $\mathrm{sgn}(x)=\mathbf 1_{x>0}-\mathbf 1_{x\le0}$?
- If $X$ is a continuous semimartingale, there is a continuous increasing $L^a$ with $|X_t-a|=|X_0-a|+\int_0^t\mathrm{sgn}(X_s-a)dX_s+L^a_t$
- If $X$ is a continuous local martingale, there is a continuous increasing $L^a$ with $|X_t-a|=|X_0-a|+\int_0^t\mathrm{sgn}(X_s-a)dX_s+L^a_t$
- If $X$ is a continuous semimartingale, there is a continuous martingale $L^a$ with $|X_t-a|=|X_0-a|+\int_0^t\mathrm{sgn}(X_s-a)dX_s+L^a_t$
- If $X$ is a càdlàg semimartingale, there is a continuous increasing $L^a$ with $|X_t-a|=|X_0-a|+\int_0^t\mathrm{sgn}(X_s-a)dX_s+L^a_t$
<!-- YW5zOjA= -->
> The course states Tanaka for every continuous semimartingale; the local-martingale case is a special case (the extra hypothesis buys continuity in $a$, not existence). $L^a$ is increasing, which makes $|X-a|$ a submartingale when $X$ is a martingale; with jumps, extra jump terms appear and $L^a$ is no longer the whole remainder.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Tanaka's formula); Le Gall (LG) 9.1

## empirics

Q: On a simulated Brownian path with time step $\Delta t$ on $[0,t]$, local time at $0$ is estimated by $\hat L=\frac{\Delta t}{2\epsilon}\#\{k:|W_{t_k}|<\epsilon\}$, in the convention with $\mathbb EL^0_t=\sqrt{2t/\pi}$. Which design gives a valid test of the estimator?
- Take $\epsilon\approx\Delta t$, as small as the grid allows, since the limit needs $\epsilon\to0$; then test one path's $\hat L$ against $\sqrt{2t/\pi}$
- Keep $\Delta t\ll\epsilon^2$, average $\hat L$ over many paths, and check that $(\bar L-\sqrt{2t/\pi})/\mathrm{SE}$ is within $3$; a coarse grid biases $\hat L$ low
- Keep $\Delta t\ll\epsilon^2$, average $\hat L$ over many paths, and check that $(\bar L-\sqrt{t/(2\pi)})/\mathrm{SE}$ is within $3$; a coarse grid biases $\hat L$ high
- Keep $\Delta t\ll\epsilon$, average $\hat L$ over many paths, and check that $\bar L$ lies within $3$ SE of $\sqrt{2t/\pi}$; the grid size has no effect on the bias
<!-- YW5zOjE= -->
> The window $(-\epsilon,\epsilon)$ is crossed in time of order $\epsilon^2$; unless $\Delta t\ll\epsilon^2$ the grid skips through it and undercounts. A z-score against the exact mean $\sqrt{2t/\pi}$ (in this convention) over many paths tests the estimator; a single path tests nothing statistically, and $\sqrt{t/(2\pi)}$ is the half-local-time target. "$\Delta t\ll\epsilon$" is not enough on the diffusive scale.
> Ref: rules/13_local-time-tanaka.md, Common pitfalls ($\epsilon$-occupation on a coarse grid; conventions), Code patterns; Le Gall (LG) 9.3 "Approximations of Local Times"

Q: Three estimators of $L^0_1$ are computed on one fine Brownian path: $\epsilon$-occupation $\frac1{2\epsilon}\int_0^1\mathbf 1_{\{|W_s|<\epsilon\}}ds$, Tanaka $|W_1|-\int_0^1\mathrm{sgn}(W_s)dW_s$ (left-point sums), and $2\epsilon D^\epsilon_1$ with $D^\epsilon_1$ the down-crossings of $[0,\epsilon]$. What is the right way to read their agreement?
- They must agree to machine precision on any grid, since all three are exact identities for the same $L^0_1$; any gap signals a coding bug rather than an approximation error
- They converge to the same $L^0_1$ as the grid and $\epsilon$ shrink; agreement up to discretisation error checks constants such as the down-crossing factor
- They converge to the same $L^0_1$ only after averaging over many paths, since each is unbiased but none converges on a single path; agreement on one path is coincidental
- They estimate different objects: Tanaka gives $L^0_1$, occupation gives $\tfrac12L^0_1$, and down-crossings give $2L^0_1$; agreement on one path would indicate a coding error
<!-- YW5zOjE= -->
> Each estimator converges a.s. (uniformly on compacts) to $L^0_1$ on the same path, so pathwise agreement up to discretisation error is the check, and it is how the down-crossing normalisation is verified against the convention $|W|=\beta+L$, as the rule file recommends. They are limits, not exact identities on a grid; nor do they estimate different multiples of $L^0$ once the constants are right.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Approximations), Code patterns; Le Gall (LG) 9.3
