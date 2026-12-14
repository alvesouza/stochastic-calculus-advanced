---
quiz: "Class 09 — Martingale Representation and Girsanov's Theorem: foundations"
tags:
  foundations: "Foundations: what a change of measure is"
  formal-setup: "Formal setup: filtrations, densities, Bayes"
  conditions: "Conditions: martingale densities and Novikov"
  assumptions: "Assumptions and what breaks without them"
  formal-results: "Formal statements of the theorems"
  empirics: "Numerical verification and testing"
---

## foundations

Q: Let $T>0$, $L$ a continuous $\mathbb P$-local martingale with $L_0=0$, and $D=\mathcal E(L)=\exp(L-\tfrac12\langle L\rangle)$. For $\mathbb Q=D_T\cdot\mathbb P$ to be a probability measure equivalent to $\mathbb P$ on $\mathcal F_T$, what exactly is required of $D$?
- $D$ must be a true martingale on $[0,T]$, i.e. $\mathbb ED_T=1$; positivity $D_T>0$ then gives $\mathbb Q\sim\mathbb P$ on $\mathcal F_T$
- $D$ need only be a positive local martingale, since $D_T>0$ already makes $D_T\cdot\mathbb P$ a measure equivalent to $\mathbb P$
- $D$ must be uniformly integrable on $[0,\infty)$; otherwise no $\mathbb Q\sim\mathbb P$ exists on any $\mathcal F_T$ with $T<\infty$
- $D$ must satisfy $\mathbb ED_T^2<\infty$, because only square-integrable densities define probabilities on $\mathcal F_T$
<!-- YW5zOjA= -->
> $\mathcal E(L)$ is always a positive local martingale, hence a supermartingale with $\mathbb ED_T\le1$; it defines a probability exactly when $\mathbb ED_T=1$, i.e. when it is a martingale on $[0,T]$. Positivity alone is the tempting answer, but it only gives a measure of total mass $\mathbb ED_T$, possibly $<1$ (the inverse Bessel(3) density). Uniform integrability on $[0,\infty)$ is needed only for a measure on $\mathcal F_\infty$; square integrability matters for Monte Carlo variance, not for the definition.
> Ref: rules/09_representation-girsanov.md, Key concepts (When is $\mathcal E(L)$ a martingale?) and Common pitfalls; Le Gall (LG) 5.5 (deck: "Density processes")

Q: Let $(\mathcal F_t)$ be the completed filtration of a $d$-dimensional Brownian motion $B$, $T>0$, and $\mathbb Q\sim\mathbb P$ on $\mathcal F_T$ with density process $D_t=d\mathbb Q/d\mathbb P|_{\mathcal F_t}$. Which statement about the form of $D$ is correct, and why?
- $D=\mathcal E(\int\theta\cdot dB)$ with $\theta$ bounded, because Novikov's condition is necessary for $D$ to be a martingale
- $D=\mathcal E(\int\theta\cdot dB)$ with $\theta$ deterministic, as in Cameron–Martin, because $D$ is a function of $B$ alone
- $D=\mathcal E(\int\theta\cdot dB)$ with $\theta=H/D$, where $D=1+\int H\cdot dB$ by the representation theorem for $(\mathcal F_t)$
- $D=\mathcal E(\int\theta\cdot dB)$ in any filtration carrying $B$, because every positive martingale there is continuous
<!-- YW5zOjI= -->
> In the Brownian filtration every martingale is $D_0+\int H\cdot dB$, hence continuous; since $D>0$, $dD=D\,(D^{-1}H)\cdot dB$ and $D=\mathcal E(\int\theta\cdot dB)$ with progressive $\theta=H/D$, $\int_0^T|\theta|^2<\infty$ a.s. This is why Girsanov's drift form covers *every* equivalent change of measure here. Novikov is sufficient, not necessary, and $\theta$ need not be bounded or deterministic. In a larger filtration (e.g. with an independent Poisson process) martingales can jump, and the representation fails.
> Ref: rules/09_representation-girsanov.md, Key concepts (Martingale representation, corollaries; Girsanov); Le Gall (LG) 5.4–5.5 (deck: "Positive local martingales are exponentials (Le Gall Prop.~5.21)")

## formal-setup

Q: Let $B$ be a $d$-dimensional Brownian motion and $Z$ a random variable. Which statement of the martingale representation theorem has the right space for $Z$, the right filtration and the right uniqueness claim?
- For $Z\in L^2(\mathcal F_\infty)$, $(\mathcal F_t)$ any filtration in which $B$ is a BM: a unique progressive $H$, $\mathbb E\int_0^\infty|H|^2ds<\infty$, gives $Z=\mathbb EZ+\int_0^\infty H\cdot dB$
- For $Z\in L^2(\mathcal F_\infty)$, $(\mathcal F_t)$ the completed filtration of $B$: a unique progressive $H$, $\mathbb E\int_0^\infty|H|^2ds<\infty$, gives $Z=\mathbb EZ+\int_0^\infty H\cdot dB$
- For $Z\in L^1(\mathcal F_\infty)$, $(\mathcal F_t)$ the completed filtration of $B$: a unique progressive $H$, $\mathbb E\int_0^\infty|H|^2ds<\infty$, gives $Z=\mathbb EZ+\int_0^\infty H\cdot dB$
- For $Z\in L^2(\mathcal F_\infty)$, $(\mathcal F_t)$ the completed filtration of $B$: a progressive $H$, unique up to a finite-variation term, gives $Z=\mathbb EZ+\int_0^\infty H\cdot dB$
<!-- YW5zOjE= -->
> The theorem is an $L^2$ statement in the filtration *generated* by $B$: the representable set is closed in $L^2$ by the isometry and contains the total family of exponentials. In a larger filtration (any filtration where $B$ is merely a BM) there are martingales orthogonal to $B$. $L^1$ variables have no $L^2$ integrand in general (the local-martingale corollary handles them with $H\in L^2_{\rm loc}$). Uniqueness of $H$ is $d\mathbb P\otimes ds$-a.e., by the isometry; there is no finite-variation ambiguity.
> Ref: rules/09_representation-girsanov.md, Key concepts (Martingale representation); Le Gall (LG) 5.4; Karatzas–Shreve (KS) 3.4.D (deck: "Theorem (martingale representation; Le Gall Thm.~5.18)")

Q: Let $\mathbb Q\sim\mathbb P$ on $\mathcal F_t$ with density process $D_s=d\mathbb Q/d\mathbb P|_{\mathcal F_s}$, $s\le t$, and $X$ a bounded $\mathcal F_t$-measurable variable. Which Bayes formula for $\mathbb E_{\mathbb Q}[X\mid\mathcal F_s]$, $s\le t$, is correct?
- $\mathbb E_{\mathbb Q}[X\mid\mathcal F_s]=\mathbb E_{\mathbb P}[XD_t\mid\mathcal F_s]/D_t$, normalising by the density at the later time $t$
- $\mathbb E_{\mathbb Q}[X\mid\mathcal F_s]=\mathbb E_{\mathbb P}[XD_t\mid\mathcal F_s]\,D_s$, weighting by the density at the earlier time $s$
- $\mathbb E_{\mathbb Q}[X\mid\mathcal F_s]=\mathbb E_{\mathbb P}[XD_t\mid\mathcal F_s]$, the density already making the expectation a $\mathbb Q$ one
- $\mathbb E_{\mathbb Q}[X\mid\mathcal F_s]=\mathbb E_{\mathbb P}[XD_t\mid\mathcal F_s]/D_s$, normalising by the density at the earlier time $s$
<!-- YW5zOjM= -->
> For $A\in\mathcal F_s$: $\mathbb E_{\mathbb Q}[X\mathbf 1_A]=\mathbb E_{\mathbb P}[XD_t\mathbf 1_A]=\mathbb E_{\mathbb P}[\mathbb E_{\mathbb P}[XD_t\mid\mathcal F_s]\mathbf 1_A]$, and writing the right side as $\mathbb E_{\mathbb Q}[Y\mathbf 1_A]=\mathbb E_{\mathbb P}[YD_s\mathbf 1_A]$ for $\mathcal F_s$-measurable $Y$ forces $Y=\mathbb E_{\mathbb P}[XD_t\mid\mathcal F_s]/D_s$. Dividing by $D_t$ gives a non-$\mathcal F_s$-measurable answer; omitting the normalisation fails already for $X=1$. This formula is what turns "$\mathbb Q$-martingale" into "$XD$ is a $\mathbb P$-martingale".
> Ref: rules/09_representation-girsanov.md, Key concepts (Girsanov, proof via Bayes) and Self-check 3; Le Gall (LG) 5.5 (deck: "Proof of Girsanov (1/3): a transfer lemma")

## conditions

Q: Let $\mathbb Q\sim\mathbb P$ on every $\mathcal F_t$ with continuous density process $D$, and $X$ an adapted continuous process. Which criterion characterises $X$ being a $\mathbb Q$-local martingale?
- $X$ is a $\mathbb Q$-local martingale iff $X$ is a $\mathbb P$-local martingale, since $\mathbb Q$ and $\mathbb P$ share null sets
- $X$ is a $\mathbb Q$-local martingale iff $X/D$ is a $\mathbb P$-local martingale, dividing out the change of weights
- $X$ is a $\mathbb Q$-local martingale iff $XD$ is a $\mathbb P$-local martingale, by Bayes along localising times
- $X$ is a $\mathbb Q$-local martingale iff $X-\langle X,D\rangle$ is a $\mathbb P$-local martingale, by the product rule
<!-- YW5zOjI= -->
> By Bayes, $\mathbb E_{\mathbb Q}[X_t\mid\mathcal F_s]=\mathbb E_{\mathbb P}[X_tD_t\mid\mathcal F_s]/D_s$, so the $\mathbb Q$-martingale property of $X$ is the $\mathbb P$-martingale property of $XD$; localising gives the local version. Equivalence preserves null sets but not the martingale property: BM under $\mathbb P$ acquires a drift under $\mathbb Q$. Dividing by $D$ is the criterion for the reverse direction ($\mathbb P$ from $\mathbb Q$). Girsanov's compensator is $\int D^{-1}d\langle X,D\rangle$, and it is subtracted to get a $\mathbb Q$-local martingale, not a $\mathbb P$ one.
> Ref: rules/09_representation-girsanov.md, Key concepts (Girsanov); Le Gall (LG) 5.5 (deck: "Proof of Girsanov (1/3): a transfer lemma")

Q: Let $L$ be a continuous local martingale with $L_0=0$ and $\mathcal E(L)=\exp(L-\tfrac12\langle L\rangle)$. Which statement of Novikov's criterion is correct?
- $\mathbb E\exp(\tfrac12\langle L\rangle_\infty)<\infty$ implies $\mathcal E(L)$ is a uniformly integrable martingale, so its mean is $1$
- $\mathbb E\langle L\rangle_\infty<\infty$ implies $\mathcal E(L)$ is a uniformly integrable martingale, so $\mathbb E\,\mathcal E(L)_\infty=1$
- $\mathbb E\exp(\tfrac12\langle L\rangle_\infty)<\infty$ implies only $\mathbb E\,\mathcal E(L)_\infty\le1$, the supermartingale bound from Fatou
- $\mathbb E\exp(\tfrac12L_\infty)<\infty$ implies $\mathcal E(L)$ is a uniformly integrable martingale, so $\mathbb E\,\mathcal E(L)_\infty=1$
<!-- YW5zOjA= -->
> Novikov needs an exponential moment of the *bracket* with the constant $\tfrac12$; it yields the UI martingale property and $\mathbb E\,\mathcal E(L)_\infty=1$. The bound $\mathbb E\,\mathcal E\le1$ holds for every positive local martingale and needs no hypothesis. $\mathbb E\langle L\rangle_\infty<\infty$ only makes $L$ an $L^2$-bounded martingale, which does not control the exponential. The condition on $\exp(\tfrac12L)$ is Kazamaki's, and it requires $\exp(\tfrac12L)$ to be a UI submartingale, not just integrable at $\infty$.
> Ref: rules/09_representation-girsanov.md, Key concepts (When is $\mathcal E(L)$ a martingale?); Le Gall (LG) 5.5; Karatzas–Shreve (KS) 3.5.D (deck: "Theorem (Novikov, Kazamaki; Le Gall Thm.~5.23)")

## assumptions

Q: Let $B$ be a 3-dimensional Brownian motion from $x\ne0$, $T>0$, and $Z_t=|x|/|B_t|$, a positive continuous local martingale with $Z_0=1$ and $\mathbb EZ_T<1$. What goes wrong if one sets $\mathbb Q=Z_T\cdot\mathbb P$ and applies Girsanov anyway?
- Nothing: a positive local martingale with $Z_0=1$ is a martingale, so $Z_T\cdot\mathbb P$ is still a probability measure on $\mathcal F_T$
- $Z_T\cdot\mathbb P$ is a probability, but only absolutely continuous with respect to $\mathbb P$, not equivalent to it on $\mathcal F_T$
- $Z_T\cdot\mathbb P$ is a probability, but $M-\langle M,L\rangle$ is then only a $\mathbb Q$-supermartingale for $\mathbb P$-local martingales $M$
- $Z_T\cdot\mathbb P$ has total mass $\mathbb EZ_T<1$, so it is not a probability measure and Girsanov's conclusion has no content
<!-- YW5zOjM= -->
> The hypothesis Girsanov needs is that the density is a true martingale ($\mathbb ED_T=1$). A positive local martingale is only a supermartingale; here $\mathbb EZ_T=2\Phi(|x|/\sqrt T)-1<1$, so $Z_T\cdot\mathbb P$ is a sub-probability, not a probability. Equivalence is not the issue ($Z_T>0$ a.s.), and no weakened "supermartingale Girsanov" is being claimed. This is the same object that produces bubbles in Unit 16.
> Ref: rules/09_representation-girsanov.md, Key concepts (When is $\mathcal E(L)$ a martingale?) and Common pitfalls; Le Gall (LG) 5.5 (deck: "Strict local martingale densities")

Q: Let $W$ be a standard Brownian motion under $\mathbb P$, $\mu\ne0$ a constant, and $\mathbb Q^\mu$ the measure with $d\mathbb Q^\mu/d\mathbb P|_{\mathcal F_T}=e^{\mu W_T-\mu^2T/2}$ for every $T$, under which $W$ has drift $\mu$. How are $\mathbb Q^\mu$ and $\mathbb P$ related?
- Equivalent on $\mathcal F_\infty$ as well, since equivalence on every $\mathcal F_T$ passes to the limit $T\to\infty$
- Equivalent on each $\mathcal F_T$ but mutually singular on $\mathcal F_\infty$, since $W_t/t\to\mu$ under one and $\to0$ under the other
- Singular already on each $\mathcal F_T$, since the drift changes the quadratic variation $\langle W\rangle_T$ of the paths
- Equivalent on $\mathcal F_\infty$ if and only if Novikov holds for $\theta\equiv\mu$ on $[0,\infty)$, which it does since $\theta$ is bounded
<!-- YW5zOjE= -->
> On each $\mathcal F_T$ the density is positive with mean $1$. But $\{W_t/t\to\mu\}$ is an $\mathcal F_\infty$-event of $\mathbb Q^\mu$-probability $1$ and $\mathbb P$-probability $0$, so the laws are singular on $\mathcal F_\infty$; the density process $e^{\mu W_t-\mu^2t/2}\to0$ $\mathbb P$-a.s. and is not UI. Novikov on $[0,\infty)$ fails: $\langle L\rangle_\infty=\mu^2\cdot\infty$. A drift never changes the quadratic variation, which is why equivalence on each $\mathcal F_T$ is possible at all.
> Ref: rules/09_representation-girsanov.md, Common pitfalls (Girsanov on $[0,\infty)$); Le Gall (LG) 5.5 (deck: "Finite horizon versus infinite horizon")

## formal-results

Q: Let $B$ be a $d$-dimensional Brownian motion on $(\Omega,\mathcal F,(\mathcal F_t),\mathbb P)$, $T>0$ and $\theta$ progressive with $\int_0^T|\theta_s|^2ds<\infty$ a.s. Which statement of Girsanov's theorem for Brownian motion is correct and complete?
- If $\mathcal E(\int\theta\cdot dB)$ is a martingale on $[0,T]$ and $d\mathbb Q=\mathcal E(\int\theta\cdot dB)_Td\mathbb P$, then $B-\int_0^\cdot\theta_sds$ is a $\mathbb Q$-BM on $[0,T]$
- If $d\mathbb Q=\mathcal E(\int\theta\cdot dB)_Td\mathbb P$, with no further condition on $\theta$, then $B-\int_0^\cdot\theta_sds$ is a $\mathbb Q$-BM on $[0,T]$
- If $\mathcal E(\int\theta\cdot dB)$ is a martingale on $[0,T]$ and $d\mathbb Q=\mathcal E(\int\theta\cdot dB)_Td\mathbb P$, then $B+\int_0^\cdot\theta_sds$ is a $\mathbb Q$-BM on $[0,T]$
- If $\mathcal E(\int\theta\cdot dB)$ is a martingale on $[0,T]$ and $d\mathbb Q=\mathcal E(\int\theta\cdot dB)_Td\mathbb P$, then $B-\int_0^\cdot\theta_sds$ is a $\mathbb Q$-BM on $[0,\infty)$
<!-- YW5zOjA= -->
> The hypothesis that $\mathcal E$ is a martingale on $[0,T]$ (checked by Novikov, Kazamaki or Beneš) is what makes $\mathbb Q$ a probability; without it the statement is false (inverse Bessel(3)). The conclusion: $\widetilde B=B-\langle B,L\rangle=B-\int\theta\,ds$ is a $\mathbb Q$-BM by Lévy, so $B$ gains drift $\theta$ (the $+$ sign is the classic slip). $\mathbb Q$ is only defined on $\mathcal F_T$, so the claim is on $[0,T]$; extending to $[0,\infty)$ would need a UI density and typically fails.
> Ref: rules/09_representation-girsanov.md, Key concepts (Girsanov) and Common pitfalls; Le Gall (LG) 5.5; Karatzas–Shreve (KS) 3.5 (deck: "Girsanov's theorem (Le Gall Thm.~5.22)")

Q: Let $B$ be a standard Brownian motion on $[0,T]$, $\mathbb W$ its law (Wiener measure) and $h$ a deterministic continuous path with $h(0)=0$. Which statement of the Cameron–Martin theorem is correct?
- For every continuous $h$ with $h(0)=0$, the law of $B+h$ is equivalent to $\mathbb W$, with density $\exp(\int\dot h\,dB-\tfrac12\int\dot h^2)$ where defined
- If $h=\int_0^\cdot\dot h$ with $\dot h\in L^2$, the law of $B+h$ is equivalent to $\mathbb W$, with density $\exp(\int\dot h\,dB+\tfrac12\int\dot h^2)$
- If $h$ is Hölder of order $\tfrac12$, the law of $B+h$ is equivalent to $\mathbb W$, with density $\exp(\int\dot h\,dB-\tfrac12\int\dot h^2)$
- If $h=\int_0^\cdot\dot h$ with $\dot h\in L^2$, the law of $B+h$ is equivalent to $\mathbb W$, with density $\exp(\int\dot h\,dB-\tfrac12\int\dot h^2)$
<!-- YW5zOjM= -->
> Cameron–Martin: shifts in $H^1=\{\int\dot h:\dot h\in L^2\}$ are exactly the quasi-invariant directions, with density $\exp(\int\dot h\,dB-\tfrac12\int\dot h^2)$ (the $-\tfrac12$ makes the mean $1$); for $h\notin H^1$ the two laws are mutually singular. Hölder-$\tfrac12$ paths (like $B$ itself) are not in $H^1$; "every continuous $h$" is the most tempting overreach, and the $+\tfrac12$ density has mean $e^{\int\dot h^2}\ne1$.
> Ref: rules/09_representation-girsanov.md, Key concepts (Cameron–Martin); Le Gall (LG) 5.6 (deck: "The Cameron--Martin formula (Le Gall Prop.~5.24)")

## empirics

Q: Let $Z_T$ be a candidate density, simulated exactly on $n$ independent paths, and suppose one wants to test numerically whether $\mathbb EZ_T=1$ (true martingale) or $\mathbb EZ_T<1$ (strict local martingale). Which testing procedure is sound?
- Average $Z_T$ over the $n$ paths and accept if within 3 SE of $1$; the CLT makes this valid for any density with $\mathbb EZ_T=1$
- Average $Z_T$ over the $n$ paths, compare with $1$ within 3 SE, but first check $\mathbb EZ_T^2<\infty$, else the SE misleads
- Average $\log Z_T$ over the $n$ paths and accept if within 3 SE of $0$, since $\mathbb E\log Z_T=0$ for a true martingale density
- Average $Z_T$ over the $n$ paths and accept if the sample variance falls like $1/n$; a strict local martingale shows a growing variance
<!-- YW5zOjE= -->
> A $z$-test of the sample mean needs a finite variance. For $\mathcal E(\int W\,dW)_T$, $\mathbb E\,\mathcal E_T^2=\infty$ once $T\gtrsim0.623$, so the sample SE is meaningless and typically underestimates the error, even though $\mathbb E\,\mathcal E_T=1$; heavy-tailed weights can also fake a failure. The CLT claim drops exactly that hypothesis. $\mathbb E\log Z_T=-\tfrac12\mathbb E\langle L\rangle_T<0$ for any nondegenerate density. Exact references (closed forms such as $2\Phi(|x|/\sqrt T)-1$) are the safest benchmark.
> Ref: rules/09_representation-girsanov.md, Key concepts (A moment trap) and Common pitfalls; Le Gall (LG) 5.5 (deck: "Numerical verification: how to test Girsanov in practice")

Q: Let $W$ be a standard Brownian motion, $a=4$ and $\Phi$ the standard normal CDF. An importance-sampling estimator of $p=\mathbb P(\max_{t\le1}W_t\ge a)$ samples $\tau_a$ exactly under the drift-$a$ measure. Which validation of the estimator is sound?
- Compare it with crude Monte Carlo on the same number of paths, accepting when the two agree within 3 crude-Monte-Carlo SEs
- Check that the likelihood-ratio weights average to $1$ over all paths, which certifies both the weights and the estimator's bias
- Compare it with the exact $p=2(1-\Phi(a))$ through $|\text{est}-p|/\text{SE}\le3$, and report the variance-reduction factor
- Discretise $W$ on a grid and use the discrete maximum, since grid bias vanishes at the same rate as the Monte Carlo SE
<!-- YW5zOjI= -->
> The reflection principle gives an exact reference $p=2(1-\Phi(a))\approx6.33\times10^{-5}$, so a $z$-score against it is a real test; the variance-reduction factor ($p(1-p)/\mathrm{Var}(w)$, about $10^3$–$10^4$ here) shows the estimator is worth having. Crude Monte Carlo sees almost no hits at $a=4$, so agreement within its huge SE tests nothing. Weights averaging to $1$ checks the density, not the indicator or the stopping. A discrete maximum misses crossings and biases the estimate down before any variance question arises.
> Ref: rules/09_representation-girsanov.md, Code patterns; Karatzas–Shreve (KS) 3.5.C (deck: "Numerical verification: results")
