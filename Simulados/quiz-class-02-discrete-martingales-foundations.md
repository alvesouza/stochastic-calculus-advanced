---
quiz: "Class 02 — Discrete-time martingales: foundations"
tags:
  foundations: "Foundations: martingales and stopping times"
  formal-setup: "Formal setup: filtrations and predictability"
  conditions: "Conditions: when stopping and closure work"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal statements of the results"
  empirics: "Numerical verification by simulation and testing"
---

## foundations

Q: On $(\Omega,\mathcal F,(\mathcal F_n)_{n\ge0},\mathbb P)$, which list of conditions defines "$M$ is an $(\mathcal F_n)$-martingale"?
- $M_n$ is integrable for every $n$ and $\mathbb E[M_{n+1}]=\mathbb E[M_n]$, so that the mean is constant in $n$
- $M$ is adapted, each $M_n\in L^1$, and $\mathbb E[M_{n+1}\mid\mathcal F_n]=M_n$ a.s. for every $n\ge0$
- $M$ is adapted, each $M_n\in L^1$, and $\mathbb E[M_{n+1}\mid M_n]=M_n$ a.s. for every $n\ge0$
- $M$ is adapted and $\mathbb E[M_{n+1}\mid\mathcal F_n]=M_n$ a.s., integrability following from the identity
<!-- YW5zOjE= -->
> All three parts matter: adaptedness, integrability (so the conditional expectation exists) and the one-step identity given the whole past $\mathcal F_n$. A constant mean is implied but much weaker. Conditioning only on $M_n$ is a different, weaker condition unless $M$ is Markov in its own filtration. Without $M_n\in L^1$ the conditional expectation may be undefined — the gap local martingales live in.
> Ref: rules/02_discrete-martingales.md, Key concepts (Setting); Resnick 10.4

Q: Let $\tau:\Omega\to\{0,1,\dots\}\cup\{\infty\}$. Which pair correctly defines "$\tau$ is a stopping time" and the σ-algebra $\mathcal F_\tau$?
- $\{\tau=n\}\in\mathcal F_{n+1}$ for all $n$; $\mathcal F_\tau=\sigma(\tau)$, the information carried by the value of $\tau$
- $\{\tau\le n\}\in\mathcal F_\infty$ for all $n$; $\mathcal F_\tau=\{A:\ A\cap\{\tau\le n\}\in\mathcal F_\infty\ \forall n\}$
- $\{\tau\ge n\}\in\mathcal F_n$ for all $n$; $\mathcal F_\tau=\{A:\ A\cap\{\tau\ge n\}\in\mathcal F_n\ \forall n\}$
- $\{\tau\le n\}\in\mathcal F_n$ for all $n$; $\mathcal F_\tau=\{A:\ A\cap\{\tau\le n\}\in\mathcal F_n\ \forall n\}$
<!-- YW5zOjM= -->
> A stopping time is decided by the information at hand: $\{\tau\le n\}\in\mathcal F_n$. $\mathcal F_\tau$ collects the events that, on $\{\tau\le n\}$, are known at time $n$ — "the past up to $\tau$". $\mathcal F_{n+1}$ lets the rule peek one step ahead, $\mathcal F_\infty$ removes all restriction, and $\{\tau\ge n\}\in\mathcal F_n$ is the weaker predictable-type condition $\{\tau\le n-1\}\in\mathcal F_n$ that fails to bound what $\tau$ may see. $\sigma(\tau)\subseteq\mathcal F_\tau$ is far smaller.
> Ref: rules/02_discrete-martingales.md, Key concepts (Setting); Resnick 10.7–10.8

## formal-setup

Q: In the martingale transform $(H\cdot M)_n=\sum_{k=1}^nH_k(M_k-M_{k-1})$, $H$ is required to be predictable. What does predictability mean, and why is it required?
- $H_k$ is $\mathcal F_{k-1}$-measurable: the stake is fixed before the outcome, so it factors out of the conditional mean
- $H_k$ is $\mathcal F_k$-measurable: the stake may use the outcome, so the martingale property is preserved by adaptedness
- $H_k$ is deterministic: random stakes would correlate with $\Delta M_k$ and destroy the martingale property
- $H_k$ is independent of $M$: then $\mathbb E[H_k\Delta M_k]=\mathbb EH_k\,\mathbb E\Delta M_k=0$ for every $k$
<!-- YW5zOjA= -->
> Predictable means $H_k\in\mathcal F_{k-1}$, which lets you pull $H_k$ out of $\mathbb E[\,\cdot\mid\mathcal F_{k-1}]$ (given integrability, e.g. bounded $H$). An adapted $H_k\in\mathcal F_k$ can peek: $H_k=\operatorname{sgn}(\Delta M_k)$ gives $\sum|\Delta M_k|$, a strict submartingale. Random predictable stakes are fine, and independence is neither needed nor the point — this is the discrete prototype of the stochastic integral.
> Ref: rules/02_discrete-martingales.md, Key concepts (Martingale transform) and Common pitfalls

Q: Let $S_n=\sum_{k\le n}\xi_k$ be a simple random walk, a martingale in $\mathcal F_n=\sigma(\xi_1,\dots,\xi_n)$. With $\mathcal G_n=\sigma(\xi_1,\dots,\xi_{n+1})$, is $S$ a $(\mathcal G_n)$-martingale?
- Yes: $\mathcal G_n\supseteq\mathcal F_n$, and enlarging the filtration only adds information, which cannot break the identity
- Yes: $S$ is $(\mathcal G_n)$-adapted and integrable, and $\mathbb E[S_{n+1}]=\mathbb E[S_n]=0$ for every $n$
- No: $\mathbb E[S_{n+1}\mid\mathcal G_n]=S_{n+1}\ne S_n$, since $\mathcal G_n$ already reveals the next step
- No: $S$ is not $(\mathcal G_n)$-adapted, because $S_n$ needs $\xi_{n+1}$ to be measurable at time $n$
<!-- YW5zOjI= -->
> The filtration is part of the definition. $S_{n+1}\in\mathcal G_n$, so conditioning returns $S_{n+1}$ itself; $S$ is adapted to $\mathcal G$ but the martingale identity fails. Enlarging the filtration *can* destroy the martingale property (it is preserved only by shrinking to a filtration the process is still adapted to). A constant mean is not the martingale property.
> Ref: rules/02_discrete-martingales.md, Key concepts (Setting); deck class 02, Pitfall 4

## conditions

Q: Let $M$ be a martingale and $\tau$ a stopping time. Which set of hypotheses, any one of which suffices, gives $\mathbb EM_\tau=\mathbb EM_0$?
- $\tau\le N$ bounded; or $M$ uniformly integrable (with $M_\tau=M_\infty$ on $\{\tau=\infty\}$); or $\mathbb E\tau<\infty$ and bounded increments
- $\tau<\infty$ a.s.; or $M$ bounded in $L^1$ (with $M_\tau=M_\infty$ on $\{\tau=\infty\}$); or $\mathbb E\tau<\infty$ and integrable increments
- $\tau\le N$ bounded; or $M$ bounded in $L^1$ (with $M_\tau=M_\infty$ on $\{\tau=\infty\}$); or $\tau<\infty$ a.s. and $M\ge0$
- $\tau<\infty$ a.s.; or $M$ uniformly integrable (with $M_\tau=M_\infty$ on $\{\tau=\infty\}$); or $\mathbb E\tau<\infty$ alone
<!-- YW5zOjA= -->
> Bounded $\tau$: $M_\tau-M_0=(\mathbf 1_{\{\tau\ge\cdot\}}\cdot M)_N$. UI: optional stopping holds for all stopping times. $\mathbb E\tau<\infty$ with $|\Delta M|\le c$ dominates $|M_{\tau\wedge n}|$ by $|M_0|+c\tau$. "$\tau<\infty$ a.s." fails for SRW hitting $1$ ($\mathbb EM_\tau=1$); $L^1$-boundedness fails for doubling; nonnegativity gives only $\le$ (Fatou).
> Ref: rules/02_discrete-martingales.md, Key concepts (Optional stopping) and Common pitfalls

Q: For a martingale $M$ on $(\mathcal F_n)$ with $\mathcal F_\infty=\sigma(\bigcup_n\mathcal F_n)$, which three statements are equivalent?
- $M$ is bounded in $L^1$; $M$ converges a.s.; $M_n=\mathbb E[M_\infty\mid\mathcal F_n]$ for some $M_\infty\in L^1(\mathcal F_\infty)$
- $M$ is UI; $M$ converges in $L^1$; $M_n=\mathbb E[M_\infty\mid\mathcal F_n]$ for some $M_\infty\in L^1(\mathcal F_\infty)$
- $M$ is UI; $M$ converges a.s.; $M_n=\mathbb E[M_\infty\mid\mathcal F_n]$ for some $M_\infty\in L^2(\mathcal F_\infty)$
- $M$ is bounded in $L^1$; $M$ converges in $L^1$; $M_n=\mathbb E[M_\infty\mid\mathcal F_n]$ for some $M_\infty\in L^1(\mathcal F_\infty)$
<!-- YW5zOjE= -->
> UI ⇔ $L^1$ convergence ⇔ closed by an integrable $M_\infty$. $L^1$-boundedness gives only a.s. convergence: the product martingale with factors $\frac12,\frac32$ and the critical branching martingale converge a.s. to $0$ with $\mathbb EM_n=1$. Closure by an $L^2$ variable characterises $L^2$-bounded martingales, a strictly smaller class.
> Ref: rules/02_discrete-martingales.md, Key concepts ($L^p$ convergence and UI); Resnick 10.11–10.12

## assumptions

Q: "You cannot beat a fair game": if $M$ is a martingale and $H$ is predictable, $H\cdot M$ is a martingale. What does the extra assumption "$H$ bounded" buy, and what breaks without it?
- It makes $H\cdot M$ uniformly integrable, so optional stopping holds at every stopping time, bounded or not
- It makes $H$ predictable automatically, so the stake cannot use the outcome of the current toss of the game
- It is needed only for $L^2$ martingales; for $M\in L^1$ the transform is a martingale for any predictable $H$
- It makes each $H_k\Delta M_k$ integrable, so the conditional mean exists and $H_k$ factors out of it
<!-- YW5zOjM= -->
> Bounded $H_k$ gives $H_k\Delta M_k\in L^1$, so $\mathbb E[H_k\Delta M_k\mid\mathcal F_{k-1}]=H_k\mathbb E[\Delta M_k\mid\mathcal F_{k-1}]=0$. Without integrability the transform may only be a local martingale. Boundedness does not give UI: the doubling strategy has $H_k=2^{k-1}$ bounded for each $k$ and the stopped transform is still not UI. Predictability is a separate hypothesis.
> Ref: rules/02_discrete-martingales.md, Key concepts (Martingale transform); deck class 02, "The martingale transform"

Q: Doob's inequality $\|\max_{k\le n}X_k\|_p\le\frac p{p-1}\|X_n\|_p$ holds for nonnegative submartingales and $p>1$. What does the assumption $p>1$ buy, and what replaces it at $p=1$?
- Nothing essential: at $p=1$ the same proof gives $\mathbb E\max_{k\le n}X_k\le\mathbb EX_n$ with constant one
- At $p=1$ only the weak-type bound $\lambda\mathbb P(\max X_k\ge\lambda)\le\mathbb EX_n$ survives; a strong bound needs $L\log L$
- Convexity of $x\mapsto x^p$, so $X^p$ is a submartingale; at $p=1$ the inequality holds after replacing $X_n$ by $|X_n|$
- A finite constant $\frac p{p-1}$ and Hölder with conjugate exponents; at $p=1$ one uses Hölder with exponents $(1,\infty)$
<!-- YW5zOjE= -->
> The constant $\frac p{p-1}$ blows up as $p\downarrow1$, and there is no bound $\mathbb E\max_{k\le n}X_k\le C\,\mathbb EX_n$ uniform in $n$; the correct substitute is $\mathbb E\max_{k\le n}X_k\le\frac e{e-1}(1+\mathbb EX_n\log^+X_n)$. The weak-type inequality holds at every $p$. Hölder with $(1,\infty)$ would require $X^*\in L^\infty$, which is the unknown.
> Ref: rules/02_discrete-martingales.md, Key concepts (Doob's maximal inequalities) and Self-check 3

## formal-results

Q: Which is the correct statement of Doob's martingale convergence theorem in discrete time?
- Every martingale converges a.s. to an integrable limit, because its expectation $\mathbb EM_n$ is constant in $n$
- Every submartingale with $\sup_n\mathbb EX_n^+<\infty$ converges in $L^1$ to an integrable limit $X_\infty$
- Every UI submartingale converges a.s., and conversely every a.s. convergent submartingale is uniformly integrable
- Every submartingale with $\sup_n\mathbb EX_n^+<\infty$ converges a.s. to an integrable limit $X_\infty$
<!-- YW5zOjM= -->
> $\sup_n\mathbb EX_n^+<\infty$ (equivalent to $L^1$-boundedness for submartingales) bounds the expected upcrossings of every rational $[a,b]$, so a.s. convergence follows and Fatou gives an integrable limit. Simple random walk is a martingale that does not converge. The conclusion is a.s., not $L^1$ (that needs UI), and a.s. convergence does not imply UI.
> Ref: rules/02_discrete-martingales.md, Key concepts (Upcrossing inequality); Resnick 10.10

Q: Let $X\ge0$ be a submartingale and $\lambda>0$. Which statement is Doob's maximal inequality as the course states it?
- $\lambda\,\mathbb P\bigl(\max_{k\le n}X_k\ge\lambda\bigr)\le\mathbb E\bigl[X_n\mathbf 1_{\{\max_{k\le n}X_k\ge\lambda\}}\bigr]$, for every $n$
- $\lambda\,\mathbb P\bigl(\max_{k\le n}X_k\ge\lambda\bigr)\le\mathbb E\bigl[X_0\mathbf 1_{\{\max_{k\le n}X_k\ge\lambda\}}\bigr]$, for every $n$
- $\lambda^2\,\mathbb P\bigl(\max_{k\le n}X_k\ge\lambda\bigr)\le\mathbb E\bigl[X_n\mathbf 1_{\{\max_{k\le n}X_k\ge\lambda\}}\bigr]$, for every $n$
- $\lambda\,\mathbb P\bigl(\max_{k\le n}X_k\ge\lambda\bigr)\le\mathbb E\bigl[\max_{k\le n}X_k\mathbf 1_{\{X_n\ge\lambda\}}\bigr]$, for every $n$
<!-- YW5zOjA= -->
> Stop at the first $k$ with $X_k\ge\lambda$ (capped at $n$); on that event $\lambda\le X_\tau$ and the submartingale property gives $\mathbb E[X_\tau\mathbf 1_{\{\tau\le n\}}]\le\mathbb E[X_n\mathbf 1_{\{\tau\le n\}}]$. The bound uses the terminal value $X_n$, not $X_0$ (a submartingale grows); the $\lambda^2$ form garbles Kolmogorov's inequality $\mathbb P(\max_{k\le n}|M_k|\ge\lambda)\le\mathbb EM_n^2/\lambda^2$; the last option swaps the event and the variable.
> Ref: rules/02_discrete-martingales.md, Key concepts (Doob's maximal inequalities); deck class 02, "Doob's maximal inequality"

## empirics

Q: A simulation estimates both sides of Doob's maximal inequality for a simple random walk and finds, at one threshold $\lambda$, the estimated left side slightly above the estimated right side. What is the correct procedure and reading?
- Count the exceedances over all thresholds: any exceedance refutes the inequality, so the simulation code must be wrong
- Increase the number of thresholds until the exceedance disappears, since the bound holds on average over $\lambda$
- Estimate the margin with its SE: the bound is nearly tight for skip-free walks, so a small deficit is noise
- Report the ratio left/right without a standard error, since the inequality is deterministic and has no sampling noise
<!-- YW5zOjI= -->
> An inequality is tested through its margin, estimated with an SE from the same paths. For skip-free walks the maximal inequality is almost an equality (the walk hits $\lambda$ exactly), so the deck's margin of $0.0036$ with SE $0.0105$ is noise. Raw exceedance counts ignore the noise; both sides are Monte Carlo estimates, so a verdict without SE is meaningless.
> Ref: rules/02_discrete-martingales.md, Code patterns; deck class 02, "Numerical verification: results (1)" and "threats"

Q: For the product martingale $X_n=\prod_{i\le n}Y_i$ with $Y_i\in\{\frac12,\frac32\}$ equally likely, $10^6$ simulated paths at $n=100$ give $\overline{X_n}=0.29$ with SE $0.06$, so the 3-SE test rejects $\mathbb EX_{100}=1$. What is the correct conclusion?
- The identity $\mathbb EX_n=1$ fails at large $n$, because $X_n\to0$ a.s. drags the mean down with it
- The identity holds; $\mathbb EX_n$ sits on paths too rare to sample, and the SE from the same sample is too small
- The identity holds; the rejection is a multiple-testing artefact that a Bonferroni correction over $n$ would remove
- The pseudo-random generator is biased; a higher-quality generator would bring $\overline{X_n}$ back within 3 SE
<!-- YW5zOjE= -->
> $\mathbb EX_n=1$ for every $n$ exactly, yet $X_n\to0$ a.s.: the mean is carried by exponentially rare paths (the non-UI signature). A typical sample misses them, so both $\overline{X_n}$ and its estimated SE are too small and the test is confidently wrong. It is one test, not a multiple-testing issue, and no generator fixes a rare-event problem — that needs importance sampling or more paths than exist.
> Ref: rules/02_discrete-martingales.md, Common pitfalls; deck class 02, Worked example 4 and "Numerical verification: threats"
