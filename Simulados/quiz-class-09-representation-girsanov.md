---
quiz: "Class 09 — Martingale Representation and Girsanov's Theorem: derivations"
tags:
  representation: "Martingale representation and integrands"
  girsanov: "Girsanov's theorem"
  exponential-martingales: "When is a stochastic exponential a martingale?"
  applications: "Drifted BM, importance sampling, weak existence"
---

## representation

Q: Let $W$ be a standard Brownian motion on $[0,T]$ with completed natural filtration $(\mathcal F_t)$ and $F=W_T^3$. By the representation theorem $F=\mathbb EF+\int_0^TH_t\,dW_t$ for a unique progressive $H$. Computing $N_t=\mathbb E[F\mid\mathcal F_t]$ and applying Itô's formula to it, which pair $(N_t,H_t)$ is correct?
- $N_t=W_t^3+3W_t(T-t)$ and $H_t=3W_t^2$, keeping only the Itô derivative of $W_t^3$
- $N_t=W_t^3+3W_t(T-t)$ and $H_t=3W_t^2+3(T-t)$, as the $dt$ terms of $dN$ cancel
- $N_t=W_t^3+3W_tT$ and $H_t=3W_t^2+3T$, using $\mathrm{Var}(W_T)$ for the conditional variance
- $N_t=W_t^3$ and $H_t=3W_t^2$, treating $W^3$ itself as a martingale of the filtration
<!-- YW5zOjE= -->
> Write $W_T=W_t+Y$ with $Y\sim N(0,T-t)$ independent of $\mathcal F_t$: $\mathbb E[(W_t+Y)^3\mid\mathcal F_t]=W_t^3+3W_t(T-t)$. Itô gives $dN=(3W_t^2+3(T-t))dW_t+(3W_t-3W_t)dt$, so $H_t=3(W_t^2+T-t)$, which matches Clark–Ocone $\mathbb E[3W_T^2\mid\mathcal F_t]$. The tempting $H=3W^2$ forgets that $W^3$ is not a martingale: $\int_0^T3W^2dW=W_T^3-3\int_0^TW_t\,dt\ne F-\mathbb EF$. The conditional variance is $T-t$, not $T$.
> Ref: rules/09_representation-girsanov.md, Key concepts (Martingale representation; Clark–Ocone); Le Gall (LG) 5.4; Karatzas–Shreve (KS) 3.4.D (deck: "Clark--Ocone formula (statement; proof in Class 15)")

Q: Let $W$ be a standard Brownian motion on $[0,T]$ with completed natural filtration $(\mathcal F_t)$ and $F=e^{W_T}$. Which pair $(\mathbb EF,\ H_t)$ gives the representation $F=\mathbb EF+\int_0^TH_t\,dW_t$?
- $\mathbb EF=e^{T/2}$ and $H_t=e^{W_T}$, using the Malliavin derivative $D_tF$ itself as the integrand
- $\mathbb EF=1$ and $H_t=e^{W_t-t/2}$, using the Doléans exponential $\mathcal E(W)_t$ as the integrand
- $\mathbb EF=e^{T/2}$ and $H_t=e^{W_t}$, dropping the factor $e^{(T-t)/2}$ of the conditional mean
- $\mathbb EF=e^{T/2}$ and $H_t=e^{W_t+(T-t)/2}$, i.e. the conditional mean $N_t$ itself
<!-- YW5zOjM= -->
> $N_t=\mathbb E[e^{W_T}\mid\mathcal F_t]=e^{W_t+(T-t)/2}$; Itô gives $dN=N\,dW+(\tfrac12N-\tfrac12N)dt=N\,dW$, so $H_t=N_t$ and $\mathbb EF=N_0=e^{T/2}$. Clark–Ocone agrees: $D_tF=e^{W_T}$ and $\mathbb E[D_tF\mid\mathcal F_t]=N_t$. Using $D_tF=e^{W_T}$ directly gives an anticipating integrand (the conditional expectation is the whole point); dropping $e^{(T-t)/2}$ leaves a $dt$ term, and $\mathcal E(W)$ represents $e^{W_T-T/2}$, not $F$.
> Ref: rules/09_representation-girsanov.md, Key concepts (Clark–Ocone) and Self-check 2; Le Gall (LG) 5.4; Karatzas–Shreve (KS) 3.4.E

Q: Let $W$ be a standard Brownian motion on $[0,T]$ with completed natural filtration $(\mathcal F_t)$ and $F=\int_0^TW_s\,ds$. Which integrand $H$ satisfies $F=\mathbb EF+\int_0^TH_t\,dW_t$, and by which computation?
- $H_t=T-t$, since $\mathbb E[F\mid\mathcal F_t]=\int_0^tW_s\,ds+(T-t)W_t$ and its $dt$ terms cancel
- $H_t=t$, since integration by parts gives $\int_0^TW_s\,ds=\int_0^Ts\,dW_s$ for the Itô integral
- $H_t=(T-t)W_t$, since $\mathbb E[F\mid\mathcal F_t]=\int_0^tW_s\,ds+(T-t)W_t$ is differentiated in $W_t$
- $H_t=T$, since $\mathbb E[F\mid\mathcal F_t]=TW_t$ by the martingale property of $W$ on $[t,T]$
<!-- YW5zOjA= -->
> For $s>t$, $\mathbb E[W_s\mid\mathcal F_t]=W_t$, so $N_t=\int_0^tW_s\,ds+(T-t)W_t$ and $dN_t=W_tdt-W_tdt+(T-t)dW_t$. Equivalently $\int_0^TW_s\,ds=TW_T-\int_0^Ts\,dW_s=\int_0^T(T-s)dW_s$: integration by parts produces $T-s$, not $s$ (the sign is the trap). The third option differentiates in $W_t$ but forgets the $W_t\,dt$ that the $\int_0^tW$ term contributes; $\mathbb E[F\mid\mathcal F_t]=TW_t$ ignores the path already observed.
> Ref: rules/09_representation-girsanov.md, Self-check 2; Le Gall (LG) 5.4; Karatzas–Shreve (KS) 3.4.D

## girsanov

Q: Let $B$ be a standard Brownian motion on $(\Omega,\mathcal F,(\mathcal F_t),\mathbb P)$, $T>0$, $\theta$ a bounded deterministic function on $[0,T]$, $L=\int_0^\cdot\theta_s\,dB_s$, and $d\mathbb Q/d\mathbb P=\exp(L_T-\tfrac12\int_0^T\theta_s^2ds)$ on $\mathcal F_T$. Which process is a $\mathbb Q$-Brownian motion on $[0,T]$, and by which bracket?
- $B_t+\int_0^t\theta_s\,ds$, since the density tilts paths against $\theta$ and $\langle B\rangle_t=t$
- $B_t-\int_0^t\theta_s^2\,ds$, since $\langle L\rangle_t=\int_0^t\theta_s^2\,ds$ is the drift removed
- $B_t-\int_0^t\theta_s\,ds$, since $\langle B,L\rangle_t=\int_0^t\theta_s\,ds$ is the drift removed
- $B_t-\tfrac12\int_0^t\theta_s\,ds$, matching the $\tfrac12$ of the density's exponent
<!-- YW5zOjI= -->
> $\theta$ bounded gives Novikov, so $\mathcal E(L)$ is a martingale and $\mathbb Q$ a probability. Girsanov: $\widetilde B=B-\langle B,L\rangle=B-\int\theta\,ds$ is a continuous $\mathbb Q$-local martingale with $\langle\widetilde B\rangle_t=t$, hence a $\mathbb Q$-BM by Lévy. So $B=\widetilde B+\int\theta\,ds$ *gains* drift $\theta$ under $\mathbb Q$; the first option has the sign backwards (the pitfall the rule file flags). The compensator is the covariation with $L$, not $\langle L\rangle$, and the $\tfrac12$ belongs to the exponential, not to the drift.
> Ref: rules/09_representation-girsanov.md, Key concepts (Girsanov) and Common pitfalls; Le Gall (LG) 5.5; Karatzas–Shreve (KS) 3.5 (deck: "The usual form: drift change for Brownian motion")

Q: Let $\mathbb Q\sim\mathbb P$ on each $\mathcal F_t$ with continuous density process $D_t=d\mathbb Q/d\mathbb P|_{\mathcal F_t}$, $D=\mathcal E(L)$ with $L=\int_0^\cdot D_s^{-1}dD_s$, and $M$ a continuous $\mathbb P$-local martingale. Using Bayes' rule ($X$ is a $\mathbb Q$-local martingale iff $XD$ is a $\mathbb P$-local martingale) and Itô's product rule, which process is a $\mathbb Q$-local martingale, with which bracket?
- $M-\int_0^\cdot D_s^{-1}\,d\langle M,D\rangle_s$, with bracket $\langle M\rangle$ unchanged under $\mathbb Q$
- $M-\langle M,D\rangle$, with bracket $\langle M\rangle$ unchanged under $\mathbb Q$
- $M+\int_0^\cdot D_s^{-1}\,d\langle M,D\rangle_s$, with bracket $\langle M\rangle$ unchanged under $\mathbb Q$
- $M-\int_0^\cdot D_s^{-1}\,d\langle M,D\rangle_s$, with bracket $\langle M\rangle-\langle M,L\rangle$ under $\mathbb Q$
<!-- YW5zOjA= -->
> With $\widetilde M=M-\int D^{-1}d\langle M,D\rangle$: $d(\widetilde MD)=\widetilde M\,dD+D\,dM-d\langle M,D\rangle+d\langle M,D\rangle$, a $\mathbb P$-local martingale, so $\widetilde M$ is a $\mathbb Q$-local martingale; and $\int D^{-1}d\langle M,D\rangle=\langle M,L\rangle$. Without the $D^{-1}$ the covariation term in the product rule does not cancel; the $+$ sign doubles it. The bracket does not change: $\langle\widetilde M\rangle$ is a pathwise limit of sums of squares, and limits in probability are the same under equivalent measures.
> Ref: rules/09_representation-girsanov.md, Key concepts (Girsanov) and Proofs to write out; Le Gall (LG) 5.5 (deck: "Proof of Girsanov (2/3): the product $\widetilde MD$")

## exponential-martingales

Q: Let $W$ be a standard Brownian motion, $T>0$, and $\mathcal E_T=\mathcal E(\int_0^\cdot W_s\,dW_s)_T=\exp(\int_0^TW_s\,dW_s-\tfrac12\int_0^TW_s^2ds)$. Using Itô's formula for $W_T^2$, which closed form of $\mathcal E_T$ is correct, and what is $\mathbb E\,\mathcal E_T$?
- $\exp(\tfrac12W_T^2-\tfrac12\int_0^TW_s^2ds)$, and $\mathbb E\,\mathcal E_T=1$ by Beneš's linear-growth criterion
- $\exp(\tfrac12(W_T^2+T)-\tfrac12\int_0^TW_s^2ds)$, and $\mathbb E\,\mathcal E_T=1$ by Beneš's linear-growth criterion
- $\exp(\tfrac12(W_T^2-T)-\tfrac12\int_0^TW_s^2ds)$, and $\mathbb E\,\mathcal E_T<1$ since the integrand $W_s$ is unbounded
- $\exp(\tfrac12(W_T^2-T)-\tfrac12\int_0^TW_s^2ds)$, and $\mathbb E\,\mathcal E_T=1$ by Beneš's linear-growth criterion
<!-- YW5zOjM= -->
> Itô: $W_T^2=2\int_0^TW\,dW+T$, so $\int_0^TW\,dW=\tfrac12(W_T^2-T)$; omitting $-T$ is the classical first-order-calculus slip, and $+T$ has the correction's sign wrong. The integrand $\theta(s,\omega)=W_s$ satisfies $|\theta|\le K(1+\sup_{u\le s}|W_u|)$, so Beneš gives a true martingale on every $[0,T]$: unboundedness alone does not make the mean drop below $1$. The trap is elsewhere: $\mathbb E\,\mathcal E_T^2=\infty$ once $T\approx0.623$, so a Monte Carlo check of $\mathbb E\,\mathcal E_T=1$ has infinite variance.
> Ref: rules/09_representation-girsanov.md, Key concepts (When is $\mathcal E(L)$ a martingale?; A moment trap); Karatzas–Shreve (KS) 3.5.D, Cor. 3.5.16 (deck: "Bene\v{s}")

Q: Let $B$ be a 3-dimensional Brownian motion from $x\ne0$, $\Phi$ the standard normal CDF, $T>0$ and $Z_t=|x|/|B_t|$, with $\mathbb EZ_T=2\Phi(|x|/\sqrt T)-1$. Since $y\mapsto1/|y|$ is harmonic on $\mathbb R^3\setminus\{0\}$ and $B$ never hits $0$, Itô writes $Z$ as a stochastic exponential. Which representation and conclusion are correct?
- $Z=\mathcal E(-\int|B_s|^{-3}B_s\cdot dB_s)$; $Z$ is a true martingale and $Z_T\cdot\mathbb P$ defines a probability measure
- $Z=\mathcal E(-\int|B_s|^{-2}B_s\cdot dB_s)$; $Z$ is a strict local martingale and $Z_T\cdot\mathbb P$ has mass below $1$
- $Z=\mathcal E(+\int|B_s|^{-2}B_s\cdot dB_s)$; $Z$ is a strict local martingale and $Z_T\cdot\mathbb P$ has mass below $1$
- $Z=\mathcal E(-\int|B_s|^{-2}B_s\cdot dB_s)$; $Z$ is a true martingale since it is positive and starts from $Z_0=1$
<!-- YW5zOjE= -->
> $\nabla(1/|y|)=-y/|y|^3$ and $\Delta(1/|y|)=0$, so $dZ=|x|\,(-|B|^{-3}B\cdot dB)=Z\,(-|B|^{-2}B\cdot dB)$: the integrand of the exponent is $-|B|^{-2}B$, one power of $|B|$ being absorbed into $Z$. A positive local martingale is a supermartingale (Fatou), and here $\mathbb EZ_T=2\Phi(|x|/\sqrt T)-1<1$, so it is strict: positivity plus $Z_0=1$ does not give the martingale property. $Z_T\cdot\mathbb P$ then has total mass below $1$; this is exactly where Girsanov breaks.
> Ref: rules/09_representation-girsanov.md, Key concepts (When is $\mathcal E(L)$ a martingale?) and Self-check 6; Le Gall (LG) 5.5 (deck: "Example 5: the inverse Bessel(3) density --- setup")

## applications

Q: Let $X_t=W_t+\mu t$ with $W$ a standard Brownian motion, drift $\mu<0$, level $a>0$, and $\tau_a=\inf\{t:X_t=a\}$. Which value of $\mathbb P(\tau_a<\infty)$ is correct, with the right argument ($\tau_{-b}$ is the hitting time of $-b<0$)?
- $e^{\mu a}$, by optional stopping of the martingale $e^{-\mu X_t}$ at $\tau_a\wedge\tau_{-b}$, then $b\to\infty$
- $1$, since $X$ is a Brownian motion under a measure equivalent to $\mathbb P$ on $\mathcal F_\infty$
- $e^{2\mu a}$, by optional stopping of the martingale $e^{-2\mu X_t}$ at $\tau_a\wedge\tau_{-b}$, then $b\to\infty$
- $1-e^{2\mu a}$, by optional stopping of the martingale $e^{-2\mu X_t}$ at $\tau_a\wedge\tau_{-b}$, then $b\to\infty$
<!-- YW5zOjI= -->
> $e^{\lambda X_t}=e^{\lambda W_t+\lambda\mu t}$ is a martingale iff $\lambda\mu+\tfrac12\lambda^2=0$, i.e. $\lambda=-2\mu$ (so $e^{-\mu X}$ is not one). The stopped martingale is bounded, so $p\,e^{-2\mu a}+(1-p)e^{2\mu b}=1$ with $p=\mathbb P(\tau_a<\tau_{-b})$; as $b\to\infty$, $e^{2\mu b}\to0$ and $p\to e^{2\mu a}<1$. The answer $1$ uses equivalence on $\mathcal F_\infty$, which fails: the drifted and driftless laws are singular there ($X_t/t\to\mu$ vs $0$). $1-e^{2\mu a}$ is the probability of never hitting $a$.
> Ref: rules/09_representation-girsanov.md, Key concepts (BM with drift) and Common pitfalls; Karatzas–Shreve (KS) 3.5.C (deck: "Example 3 (KS \S3.5.C; Le Gall \S5.6): passage times with drift --- problem")

Q: Let $W$ be a standard Brownian motion under $\mathbb P$, $a>0$, $\tau_a=\inf\{t:W_t=a\}$, and $\mathbb Q$ the measure with $d\mathbb Q/d\mathbb P|_{\mathcal F_t}=e^{aW_t-a^2t/2}$, under which $W$ has drift $a$. Stopping the likelihood ratio at $\tau_a\wedge1$, which identity gives an importance-sampling estimator of $\mathbb P(\max_{t\le1}W_t\ge a)$?
- $\mathbb E_{\mathbb Q}[\mathbf 1_{\{\tau_a\le1\}}e^{-a^2+a^2\tau_a/2}]$, inserting $W_{\tau_a}=a$ into $d\mathbb P/d\mathbb Q$
- $\mathbb E_{\mathbb Q}[\mathbf 1_{\{\tau_a\le1\}}e^{-a^2-a^2\tau_a/2}]$, inserting $W_{\tau_a}=a$ into $d\mathbb P/d\mathbb Q$
- $\mathbb E_{\mathbb Q}[\mathbf 1_{\{\tau_a\le1\}}e^{a^2-a^2\tau_a/2}]$, inserting $W_{\tau_a}=a$ into $d\mathbb Q/d\mathbb P$
- $\mathbb E_{\mathbb Q}[\mathbf 1_{\{\tau_a\le1\}}e^{-a^2+a^2/2}]$, inserting the horizon $1$ for $\tau_a$ into $d\mathbb P/d\mathbb Q$
<!-- YW5zOjA= -->
> $d\mathbb P/d\mathbb Q|_{\mathcal F_t}=e^{-aW_t+a^2t/2}$; by optional stopping of the density at $\tau_a\wedge1$, $\mathbb P(\tau_a\le1)=\mathbb E_{\mathbb Q}[\mathbf 1_{\{\tau_a\le1\}}e^{-aW_{\tau_a}+a^2\tau_a/2}]$ and $W_{\tau_a}=a$. Using $d\mathbb Q/d\mathbb P$ inverts the weight (and makes the estimator blow up); a sign slip on the quadratic term gives the second option; replacing $\tau_a$ by $1$ ignores that the ratio is evaluated at the stopping time. Under $\mathbb Q$, $\tau_a$ is inverse Gaussian, so the estimator samples it exactly.
> Ref: rules/09_representation-girsanov.md, Key concepts (BM with drift, importance sampling) and Code patterns; Karatzas–Shreve (KS) 3.5.C (deck: "Code 1: importance sampling")

Q: Let $b$ be measurable on $[0,T]\times\mathbb R$ with $|b|\le K$, and $X$ a standard Brownian motion under $\mathbb P$. Which density $d\mathbb Q/d\mathbb P$ on $\mathcal F_T$, and which argument, make $X$ a weak solution of $dX_t=b(t,X_t)dt+d\widetilde W_t$ on $[0,T]$ under $\mathbb Q$?
- $\mathcal E(-\int_0^\cdot b(s,X_s)dX_s)_T$; Novikov holds by $|b|\le K$, and $\widetilde W=X+\int_0^\cdot b(s,X_s)ds$ is a $\mathbb Q$-BM
- $\mathcal E(\int_0^\cdot b(s,X_s)dX_s)_T$; Novikov needs $b$ Lipschitz, and $\widetilde W=X-\int_0^\cdot b(s,X_s)ds$ is a $\mathbb Q$-BM
- $\mathcal E(\int_0^\cdot b(s,X_s)dX_s)_T$; Novikov holds by $|b|\le K$, so $X$ is a strong solution adapted to $\mathcal F^{\widetilde W}$
- $\mathcal E(\int_0^\cdot b(s,X_s)dX_s)_T$; Novikov holds by $|b|\le K$, and $\widetilde W=X-\int_0^\cdot b(s,X_s)ds$ is a $\mathbb Q$-BM
<!-- YW5zOjM= -->
> $\mathbb E\exp(\tfrac12\int_0^Tb(s,X_s)^2ds)\le e^{K^2T/2}$, so Novikov holds with no regularity of $b$; Girsanov makes $\widetilde W=X-\langle X,L\rangle=X-\int b(s,X_s)ds$ a $\mathbb Q$-BM, i.e. $X=\widetilde W+\int b\,ds$. The minus-sign density produces drift $-b$. The construction chooses the space and the BM together, so it gives a *weak* solution; nothing says $X$ is a functional of $\widetilde W$ (strong existence needs pathwise uniqueness, Yamada–Watanabe, Unit 10).
> Ref: rules/09_representation-girsanov.md, Key concepts (Weak existence by Girsanov) and Self-check 4; Karatzas–Shreve (KS) 5.3.B (deck: "Weak solutions by Girsanov (Le Gall \S5.6)")
