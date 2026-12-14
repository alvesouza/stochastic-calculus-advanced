---
quiz: "Class 08 — Itô's Formula, Lévy, DDS and BDG: foundations"
tags:
  foundations: "Foundations: Itô's formula and why BDG is universal"
  formal-setup: "Formal setup: stochastic exponential and the DDS clock"
  conditions: "Conditions: Lévy's theorem and true martingales"
  assumptions: "Assumptions and what each one buys"
  formal-results: "Formal statements: BDG, Bessel classification"
  empirics: "Numerical verification by simulation"
---

## foundations

Q: Which statement of the multidimensional Itô formula is correct and complete, with its hypotheses?
- For continuous semimartingales $X^1,\dots,X^d$ and $F\in C^2(\mathbb R^d)$, a.s. for all $t$: $F(X_t)=F(X_0)+\sum_i\int\partial_iF\,dX^i+\tfrac12\sum_{i,j}\int\partial_{ij}F\,d\langle X^i,X^j\rangle$
- For continuous semimartingales $X^1,\dots,X^d$ and $F\in C^2(\mathbb R^d)$, for each $t$ a.s.: $F(X_t)=F(X_0)+\sum_i\int\partial_iF\,dX^i+\tfrac12\sum_i\int\partial_{ii}F\,d\langle X^i\rangle$
- For continuous local martingales $X^1,\dots,X^d$ and $F\in C^1(\mathbb R^d)$, a.s. for all $t$: $F(X_t)=F(X_0)+\sum_i\int\partial_iF\,dX^i+\tfrac12\sum_{i,j}\int\partial_{ij}F\,d\langle X^i,X^j\rangle$
- For continuous semimartingales $X^1,\dots,X^d$ and $F\in C^3(\mathbb R^d)$, a.s. for all $t$: $F(X_t)=F(X_0)+\sum_i\int\partial_iF\circ dX^i+\tfrac12\sum_{i,j}\int\partial_{ij}F\,d\langle X^i,X^j\rangle$
<!-- YW5zOjA= -->
> Hypotheses: continuous semimartingales (not only local martingales) and $F\in C^2$, which is exactly what the proof needs (polynomials approximate $F$ in $C^2$ on compacts, then stochastic DCT). Conclusion: indistinguishability, a.s. simultaneously for all $t$, with the full matrix of cross brackets. Dropping the off-diagonal terms is wrong for correlated components; $C^1$ leaves $\partial_{ij}F$ undefined; and with Stratonovich first-order terms the correction term must be removed, not kept.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Itô's formula); Le Gall (LG) 5.2

Q: Why can the BDG constants $c_p,C_p$ be chosen independently of the continuous local martingale $M$?
- Because $M$ and $\langle M\rangle$ are always independent, so moments of $\sup|M|$ factor through those of $\langle M\rangle$
- Because $\langle M\rangle$ is deterministic for continuous local martingales, so $M$ is Gaussian with variance $\langle M\rangle$
- Because by Dambis–Dubins–Schwarz $M_t=\beta_{\langle M\rangle_t}$, a statement about Brownian motion at a random time
- Because Doob's inequality holds with constant $(p/(p-1))^p$ for every $p>0$, uniformly over all local martingales
<!-- YW5zOjI= -->
> DDS writes every continuous local martingale as a Brownian motion $\beta$ run on the clock $\langle M\rangle$, so $\sup_{t\le T}|M_t|=\sup_{u\le\langle M\rangle_T}|\beta_u|$, and the inequality compares the running maximum of one Brownian motion with the square root of a stopping time: nothing specific to $M$ remains. $\langle M\rangle$ is random in general and need not be independent of $\beta$; Doob's inequality fails for $p\le1$, which is why $p<2$ needs Lenglart or a good-$\lambda$ argument.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Burkholder–Davis–Gundy, Dambis–Dubins–Schwarz); Karatzas–Shreve (KS) 3.3.D

## formal-setup

Q: For a continuous local martingale $M$, how does the course define the stochastic exponential $\mathcal E(M)$, and what kind of process is it?
- $\mathcal E(M)_t=\exp(M_t+\tfrac12\langle M\rangle_t)$, the unique solution of $Z=1+\int Z\,dM$, a positive martingale
- $\mathcal E(M)_t=\exp(M_t-\tfrac12\langle M\rangle_t)$, the unique solution of $Z=1+\int Z\,dM$, a positive local martingale
- $\mathcal E(M)_t=\exp(M_t-\tfrac12\langle M\rangle_t)$, one of many solutions of $Z=1+\int Z\,dM$, a positive submartingale
- $\mathcal E(M)_t=\exp(M_t)$, the unique solution of $Z=1+\int Z\circ dM$ (Stratonovich), a positive local martingale
<!-- YW5zOjE= -->
> Itô on $\exp(M-\tfrac12\langle M\rangle)$ cancels the drift, so $Z=1+\int Z\,dM$, and the solution of this linear equation is unique. It is a positive local martingale, hence a supermartingale, a true martingale only under extra conditions. With $+\tfrac12$ the drift doubles instead of cancelling. $\exp(M)$ does solve the Stratonovich equation, but that solution is not a local martingale in general and is not the course's $\mathcal E(M)$.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Stochastic exponential); Le Gall (LG) 5.3

Q: Let $M$ be a continuous local martingale with $M_0=0$. Which is the correct setup of the Dambis–Dubins–Schwarz theorem?
- $\tau_s=\inf\{t:M_t>s\}$ and $\beta_s=\langle M\rangle_{\tau_s}$; $\beta$ is a Brownian motion whenever $M$ is unbounded above
- $\tau_s=\inf\{t:\langle M\rangle_t>s\}$ and $\beta_s=M_{\tau_s}$; $\beta$ is a Brownian motion w.r.t. $(\mathcal F_s)$ for every $M$
- $\tau_s=\langle M\rangle_s$ and $\beta_s=M_{\tau_s}$; $\beta$ is a Brownian motion w.r.t. $(\mathcal F_{\tau_s})$ if $\langle M\rangle_\infty=\infty$ a.s.
- $\tau_s=\inf\{t:\langle M\rangle_t>s\}$ and $\beta_s=M_{\tau_s}$; $\beta$ is a BM w.r.t. $(\mathcal F_{\tau_s})$ if $\langle M\rangle_\infty=\infty$ a.s.
<!-- YW5zOjM= -->
> The clock is the right-continuous inverse of the bracket, the time-changed process lives in the time-changed filtration $(\mathcal F_{\tau_s})$, and $\tau_s<\infty$ for all $s$ requires $\langle M\rangle_\infty=\infty$; otherwise the space must be enlarged with an independent Brownian motion. Using the bracket itself as the clock, or the original filtration, breaks the argument (Lévy's characterisation is applied to $\beta$ in $(\mathcal F_{\tau_s})$).
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Dambis–Dubins–Schwarz) and Common pitfalls; Karatzas–Shreve (KS) 3.4.B

## conditions

Q: Which set of conditions on a $d$-dimensional process $X$ with $X_0=0$ is sufficient for $X$ to be an $(\mathcal F_t)$-Brownian motion by Lévy's characterisation?
- each $X^i$ is a local martingale (continuity not needed) with $\langle X^i\rangle_t=t$, as for $N_t-t$, $N$ a rate-1 Poisson process
- each $X^i$ is a continuous local martingale with $\langle X^i\rangle_t=t$, and no condition is imposed on the cross brackets
- each $X^i$ is a continuous local martingale and $\langle X^i,X^j\rangle_t=\delta_{ij}t$ for all $i,j$
- each $X^i$ is a continuous adapted process with Gaussian marginals $X^i_t\sim N(0,t)$ and $X^i_0=0$
<!-- YW5zOjI= -->
> Continuity, the local martingale property and the full bracket matrix $\delta_{ij}t$ are all used: the bracket identity makes the complex exponential martingale drift-free, and continuity is what allows Itô's formula without jump terms. The compensated Poisson process $N_t-t$ has predictable bracket $t$ and is not Brownian. Without vanishing cross brackets the components can be perfectly correlated ($X^2=X^1$), and Gaussian marginals say nothing about the joint law of the path.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Lévy's characterisation); Le Gall (LG) 5.3

Q: Which statement about when $\mathcal E(M)=\exp(M-\tfrac12\langle M\rangle)$, for a continuous local martingale $M$ with $M_0=0$, is a true martingale matches the course?
- It is a true martingale iff $\mathbb E\,\mathcal E(M)_t=1$ for all $t$; Novikov-type criteria come later
- It is always a true martingale, because it is the unique solution of the linear equation $dZ=Z\,dM$
- It is a true martingale iff $\mathcal E(M)_t$ is integrable for each $t$, which always holds since it is positive
- It is a true martingale iff $\langle M\rangle$ is bounded; otherwise it is always a strict local martingale
<!-- YW5zOjA= -->
> A positive local martingale is a supermartingale, so $t\mapsto\mathbb E\,\mathcal E(M)_t$ is nonincreasing and bounded by $1$; it is a martingale exactly when that mean stays at $1$. Solving $dZ=Z\,dM$ gives only the local martingale property. Integrability is automatic (Fatou) and proves nothing; bounded $\langle M\rangle$ is sufficient (Novikov) but far from necessary ($\mathcal E(W)$ is a martingale on $[0,\infty)$ with unbounded bracket).
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Stochastic exponential) and Common pitfalls; Le Gall (LG) 5.3

## assumptions

Q: Itô's formula needs $F\in C^2$. How does the course handle $F(x)=\log|x|$ for a planar Brownian motion $B$ from $x\ne0$, which is $C^2$ only on $\mathbb R^2\setminus\{0\}$?
- Apply Itô directly on $\mathbb R^2$, since $\log|x|$ is integrable near $0$ and the singularity carries no mass
- Replace $\log|x|$ by $|x|^{2-d}$ with $d=2$, which is constant, so the formula holds trivially there
- Smooth $\log|x|$ near $0$ and pass to the limit, the error term being the local time of $B$ at $0$
- Stop before the exit from $\{r<|x|<\rho\}$, apply Itô there, then let $r\downarrow0$ and $\rho\uparrow\infty$
<!-- YW5zOjM= -->
> Itô's formula holds for $F$ that is $C^2$ on an open set as long as the process is stopped before it leaves that set. On the annulus $\log|B|$ is a bounded local martingale, so optional stopping gives exit probabilities; letting $r\downarrow0$ shows that $0$ is never hit (points are polar), and $\rho\uparrow\infty$ shows that every disc is hit (recurrence). Integrability of $F$ is not the issue; Itô needs second derivatives along the path.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Bessel processes) and Common pitfalls; Le Gall (LG) 5.3

Q: BDG compares $\mathbb E[\sup_{t\le T}|M_t|^p]$ with $\mathbb E[\langle M\rangle_T^{p/2}]$ for continuous local martingales $M$ with $M_0=0$. What breaks if the maximal function is replaced by the terminal value $|M_T|^p$?
- Nothing: by Doob's inequality $\mathbb E|M_T|^p$ and $\mathbb E\sup|M|^p$ are comparable for every $p>0$
- For $p<1$ the inequality with $|M_T|^p$ on the left fails: the maximal function is essential there
- For $p>2$ the lower bound fails, since $|M_T|$ can be small while $\langle M\rangle_T$ is large
- Continuity is lost, since $|M_T|^p$ is not a continuous functional of the whole path when $p<1$
<!-- YW5zOjE= -->
> For $p>1$ Doob's inequality makes $\mathbb E|M_T|^p$ and $\mathbb E\sup|M|^p$ comparable, so the terminal-value version is harmless there; Doob fails for $p\le1$, and the course flags the terminal-value version for $p<1$ as a pitfall. The maximal function is what makes the moment comparison distribution-free in that range, through Lenglart's domination inequality or a good-$\lambda$ argument.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Burkholder–Davis–Gundy) and Common pitfalls

## formal-results

Q: Which is the correct statement of the Burkholder–Davis–Gundy inequalities, with the quantifiers in the right order?
- For every continuous local martingale $M$ with $M_0=0$ and every $p>0$ there are $c_p,C_p$, depending on $M$, with $c_p\mathbb E\langle M\rangle_T^{p/2}\le\mathbb E\sup_{t\le T}|M_t|^p\le C_p\mathbb E\langle M\rangle_T^{p/2}$
- For every $p>0$ there are $0<c_p\le C_p<\infty$ such that for every continuous local martingale $M$, $M_0=0$, and every stopping time $T$: $c_p\mathbb E\langle M\rangle_T^{p/2}\le\mathbb E\sup_{t\le T}|M_t|^p\le C_p\mathbb E\langle M\rangle_T^{p/2}$
- For every $p\ge2$ there are $0<c_p\le C_p<\infty$ such that for every continuous local martingale $M$, $M_0=0$, and every bounded deterministic $T$: $c_p\mathbb E\langle M\rangle_T^{p}\le\mathbb E\sup_{t\le T}|M_t|^p\le C_p\mathbb E\langle M\rangle_T^{p}$
- For every $p>0$ there are $0<c_p\le C_p<\infty$ such that for every continuous local martingale $M$, $M_0=0$, and every stopping time $T$: $c_p\mathbb E\langle M\rangle_T^{p}\le\mathbb E|M_T|^p\le C_p\mathbb E\langle M\rangle_T^{p}$
<!-- YW5zOjE= -->
> The constants depend only on $p$ and are chosen before $M$ and $T$: that is the content of the theorem. It holds for all $p>0$ and all stopping times, with the maximal function on the left and the power $p/2$ of the bracket on the right (the bracket has the units of $M^2$). Allowing $M$-dependent constants makes the statement empty; the power $p$ on the bracket is dimensionally wrong.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Burkholder–Davis–Gundy); Karatzas–Shreve (KS) 3.3.D; Le Gall (LG) 5.3

Q: For a $d$-dimensional Brownian motion $B$, which recurrence and transience classification does the course state?
- $d=1$ recurrent; $d\ge2$ transient, with $|B_t|\to\infty$ a.s.; points are polar for every dimension $d\ge2$
- $d=1,2$ recurrent, and fixed points are hit in both; $d\ge3$ transient, with $|B_t|\to\infty$ a.s.
- $d=1,2,3$ recurrent; $d\ge4$ transient, since $|B|^{2-d}$ is a local martingale only for $d\ge4$
- $d=1,2$ recurrent, points polar in $d=2$; $d\ge3$ transient, with $|B_t|\to\infty$ a.s.
<!-- YW5zOjM= -->
> From the exit probabilities of annuli computed with the harmonic functions $\log|y|$ ($d=2$) and $|y|^{2-d}$ ($d\ge3$): in $d=2$ every disc is hit but a fixed point is not (neighbourhood-recurrent, points polar); in $d\ge3$ the probability of ever reaching a small ball is $(r/|x|)^{d-2}<1$ and $|B_t|\to\infty$. $|y|^{2-d}$ is harmonic away from $0$ for every $d\ge3$, so $d=3$ is already transient.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Bessel processes) and Self-check question 6; Le Gall (LG) 5.3

## empirics

Q: Lab 08 estimates $R_p=\mathbb E[\sup_{t\le1}|M_t|^p]/\mathbb E[\langle M\rangle_1^{p/2}]$ by simulation for several continuous local martingales $M$. Which pass criterion for $p=2$ is justified, and why?
- $R_2=1$ within 3 SE for each $M$, since $\mathbb E\sup M^2=\mathbb E\langle M\rangle$ by the isometry
- $R_2\le359.6$ for each $M$, the explicit constant $(6(4/3)^4)^2$ from the Itô–Doob proof for $p\ge2$
- $1-3\,\mathrm{SE}\le R_2\le4+3\,\mathrm{SE}$: the isometry gives the lower bound, Doob's $L^2$ the upper
- $R_2$ equal across the four $M$ within 3 SE, since the BDG constants $c_p,C_p$ do not depend on $M$
<!-- YW5zOjI= -->
> For $p=2$: $\sup M^2\ge M_1^2$ and $\mathbb E M_1^2=\mathbb E\langle M\rangle_1$ give $R_2\ge1$, and Doob's $L^2$ inequality gives $R_2\le4$; the tolerance of 3 SE (delta-method) absorbs Monte Carlo error. The isometry concerns $M_1^2$, not the supremum, so $R_2=1$ is false; $359.6$ is the $p=4$ constant; and universal constants bound the ratio, they do not make it equal across martingales.
> Ref: rules/08_ito-formula-levy-bdg.md, Key concepts (Burkholder–Davis–Gundy); Labs/lab-08-ito-formula-levy-bdg, task 1 and measurable target (a)

Q: Lab 08 checks Itô's formula pathwise with $E_n=f(X_T)-f(X_0)-\sum_jf'(X_{t_j})\Delta X_j-\tfrac12\sum_jf''(X_{t_j})\Delta\langle X\rangle_j$ on grids of $n$ steps. Which result confirms the theorem, and what is a sound design choice?
- $\|E_n\|_{L^2}\to0$ with fitted slope near $-\tfrac12$ in $\log n$; build every grid from the same fine paths
- $\|E_n\|_{L^2}\to0$ with fitted slope near $-1$ in $\log n$; draw fresh independent paths at each $n$
- $\mathbb E E_n=0$ at each $n$ within 3 SE; the $L^2$ size of $E_n$ is irrelevant to the theorem
- $\|E_n\|_{L^2}$ stays constant in $n$, equal to $\tfrac12\|\langle X\rangle_T\|$, the Itô correction left over
<!-- YW5zOjA= -->
> Itô's formula is a pathwise identity, so the residual of its Riemann-sum version must vanish on each path as the grid is refined; the left-point sums converge at rate $n^{-1/2}$ in $L^2$. Subsampling one fine path per replicate keeps the comparison across $n$ on the same randomness. A zero mean is compatible with a wrong formula (e.g. a dropped martingale term), and a constant residual would mean the $\tfrac12f''$ term was dropped.
> Ref: rules/08_ito-formula-levy-bdg.md, Code patterns (pathwise Itô check); Labs/lab-08-ito-formula-levy-bdg, task 3
