---
quiz: "Class 16 — Arbitrage and the FTAP: derivations"
tags:
  finite-ftap: "Finite-Ω FTAP (Harrison–Pliska) and superhedging"
  continuous-time: "Admissibility, doubling strategies and ELMMs"
  completeness: "Second FTAP and completeness"
  bubbles: "Strict local martingales and bubbles"
---

## finite-ftap

Q: One period, zero interest rate, one risky asset with price $S_0>0$ and $S_1\in\{S_0u,\,S_0d\}$, both states with positive $\mathbb P$-probability, $0<d<u$. Solving $\mathbb E_{\mathbb Q}[S_1-S_0]=0$ for $\mathbb Q=(q_u,1-q_u)$, which statement is correct?
- No arbitrage iff $d<1<u$, and the unique EMM is $q_u=\dfrac{u-1}{u-d}$, the weight on the up state
- No arbitrage iff $d\le1\le u$, and the unique EMM is $q_u=\dfrac{1-d}{u-d}$, the weight on the up state
- No arbitrage iff $d<u$, and the unique EMM is $q_u=\dfrac{1-d}{u-d}$, rescaled to lie in $(0,1)$
- No arbitrage iff $d<1<u$, and the unique EMM is $q_u=\dfrac{1-d}{u-d}$, the weight on the up state
<!-- YW5zOjM= -->
> $q_uS_0(u-1)+(1-q_u)S_0(d-1)=0$ gives $q_u=(1-d)/(u-d)$, which lies strictly in $(0,1)$ iff $d<1<u$: the EMM is equivalent to $\mathbb P$ exactly then. With $d=1$ the solution is $q_u=0$, not equivalent, and buying the stock is an arbitrage ($\Delta S\ge0$, positive with positive probability). The swapped formula weights the wrong state.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (One-period / finite $\Omega$); Resnick (RE) 10.16 (deck: "Theorem (first FTAP, finite $\Omega$)")

Q: One period, zero rate, $S_0=1$, $S_1\in\{u,1,d\}$ with $0<d<1<u$, each state with positive $\mathbb P$-probability, and the claim $X=(S_1-1)^+$. Parametrising the EMMs by $q_u$ from $q_u(u-1)+q_d(d-1)=0$, $q_u+q_m+q_d=1$, all $q>0$, what is $\sup_{\mathbb Q\in\mathcal M_e}\mathbb E_{\mathbb Q}X$?
- $\dfrac{(u-1)(1-d)}{u-d}$, approached as $q_m\downarrow0$ and not attained by any equivalent martingale measure
- $\dfrac{(u-1)(1-d)}{u-d}$, attained by the equivalent martingale measure with $q_m=0$ and $q_u=\frac{1-d}{u-d}$
- $\dfrac{u-1}{3}$, attained by the uniform measure $q_u=q_m=q_d=\frac13$, the most diffuse martingale measure
- $u-1$, the largest payoff, approached as $q_u\uparrow1$ and not attained by any equivalent martingale measure
<!-- YW5zOjA= -->
> $q_d=q_u\frac{u-1}{1-d}$ and $q_m=1-q_u\frac{u-d}{1-d}>0$ force $q_u\in(0,\frac{1-d}{u-d})$, so $\mathbb E_{\mathbb Q}X=(u-1)q_u$ has supremum $(u-1)(1-d)/(u-d)$ at the boundary $q_m=0$, a measure that is not equivalent (it is the cheapest superhedge cost, the binomial price). The uniform measure is a martingale measure only if $u+d=2$; $q_u$ cannot approach $1$.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (Superreplication), Self-check question 2 (deck: "Worked Example 1 (problem): trinomial EMMs and superhedging")

Q: Finite $\Omega=\{\omega_1,\dots,\omega_m\}$, $\mathbb P(\omega_i)>0$, discounted price changes $\Delta S(\omega)\in\mathbb R^d$, $K=\{(\vartheta\cdot\Delta S(\omega))_\omega:\vartheta\in\mathbb R^d\}\subset\mathbb R^m$ (a linear subspace), and $\Delta=\{x\ge0,\sum x_i=1\}$. Under no arbitrage $K\cap\Delta=\emptyset$, and separation yields $q\in\mathbb R^m$ with $q\cdot k=0$ on $K$ and $q\cdot x>0$ on $\Delta$. Which step produces an EMM?
- $q\cdot k\le0$ on $K$ only, and $q\ge0$; normalise $\mathbb Q(\omega)=q_\omega/\sum q$, which gives $\mathbb Q\ll\mathbb P$ and $\mathbb E_{\mathbb Q}\Delta S\le0$
- $x=e_\omega$ gives $q_\omega\ge0$ only, since separation is weak; normalise $\mathbb Q(\omega)=q_\omega/\sum q$ to get $\mathbb Q\ll\mathbb P$ with $\mathbb E_{\mathbb Q}\Delta S=0$
- $x=e_\omega$ gives $q_\omega>0$ for each $\omega$; normalising gives $\mathbb Q\sim\mathbb P$, and $q\cdot k=0$ gives $\mathbb E_{\mathbb Q}\Delta S=0$
- $q\cdot k=0$ on $K$ gives $\mathbb E_{\mathbb Q}\Delta S=0$, and $q_\omega>0$ follows from $\mathbb P(\omega)>0$ via $q_\omega=\mathbb P(\omega)$
<!-- YW5zOjI= -->
> Strict positivity of the functional on the compact simplex, evaluated at the vertices $e_\omega$, gives $q_\omega>0$ for every state: this is what makes $\mathbb Q$ equivalent, the point the rule file flags. Since $K$ is a subspace, $q\cdot k\le0$ on $K$ forces $q\cdot k=0$; weak separation would give only $\mathbb Q\ll\mathbb P$; $q$ is not $\mathbb P$.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (FTAP, proof $\Rightarrow$), Common pitfalls (strict positivity), Self-check question 1; Resnick (RE) 10.16 (deck: "Proof of ($\Rightarrow$), step 2: the measure")

## continuous-time

Q: Bachelier market with zero rate, discounted price $S=W$ a standard Brownian motion on $[0,T]$, and the strategy $\vartheta_t=(T-t)^{-1/2}$ with gains $G_t=\int_0^t\vartheta_s\,dW_s=\beta_{A(t)}$ ($\beta$ a Brownian motion, $A$ the clock). Which computation shows the doubling strategy reaches $1$ before $T$?
- $A(t)=\int_0^t(T-s)^{-1/2}ds=2(\sqrt T-\sqrt{T-t})$, a bounded clock, so $\tau=\inf\{t:G_t=1\}<T$ holds with probability below $1$
- $A(t)=\int_0^t(T-s)^{-1}ds=\log\frac{T}{T-t}\to\infty$ as $t\uparrow T$, so $\beta$ hits $1$ on the clock and $\tau=\inf\{t:G_t=1\}<T$ a.s.
- $A(t)=\int_0^t(T-s)^{-1}ds=\log\frac{T}{T-t}\to\infty$ as $t\uparrow T$, so $G_t\to+\infty$ a.s. and holding to $T$ needs no stopping time
- $A(t)=\int_0^t(T-s)^{-2}ds=\frac1{T-t}-\frac1T\to\infty$ as $t\uparrow T$, so $\beta$ hits $1$ on the clock and $\tau=\inf\{t:G_t=1\}<T$ a.s.
<!-- YW5zOjE= -->
> By Dambis–Dubins–Schwarz the clock is $\langle G\rangle_t=\int_0^t\vartheta_s^2ds=\log(T/(T-t))$, which explodes; a Brownian motion on an infinite clock hits every level, so $\tau<T$ a.s. and stopping there gives terminal gain $1$ from zero capital. The bounded clock integrates $\vartheta$ instead of $\vartheta^2$; $G$ oscillates rather than diverging, so the stopping time is essential.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (Continuous time: doubling strategy), Self-check question 3; Steele (ST) Ch. 14 (deck: "Doubling, proof step 1: a Brownian motion on a clock that explodes")

Q: In the doubling strategy the gains are a Brownian motion $\beta$ (on a new clock) run from $0$ until $\tau_1=\inf\{s:\beta_s=1\}$. Let the debt be $D=-\min_{s\le\tau_1}\beta_s$. Using the exit probability of Brownian motion from an interval $(-a,1)$, what is $\mathbb P(D>a)$ for $a>0$, and what follows?
- $\mathbb P(D>a)=\frac{a}{1+a}$, so $D$ is large with high probability and the debt is unbounded, with $\mathbb ED=\infty$ at every level
- $\mathbb P(D>a)=e^{-2a}$, so $D$ has exponential tails, $\mathbb ED=\tfrac12$, and a credit line of a few units suffices
- $\mathbb P(D>a)=\frac{1}{(1+a)^2}$, so $\mathbb ED=1$ is finite, but the debt is still unbounded and the strategy inadmissible
- $\mathbb P(D>a)=\frac{1}{1+a}$, so $\mathbb ED=\int_0^\infty\frac{da}{1+a}=\infty$ and no finite credit line $a$ makes it admissible
<!-- YW5zOjM= -->
> $D>a$ iff $\beta$ hits $-a$ before $1$, which has probability $\frac{1-0}{1-(-a)}=\frac1{1+a}$ (the martingale $\beta$ stopped at the exit time). The tail $1/(1+a)$ is not integrable, so the debt has infinite mean, matching the simulated quantiles ($0.99,8.87,111.84$ vs $1,9,99$). $\frac a{1+a}$ is the complementary probability; the exponential tail belongs to BM with drift.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (Continuous time: doubling, unbounded running minimum) (deck: "Doubling, proof step 3: the credit line is unbounded", "Numerical verification 2: doubling and the bubble")

Q: Let $S$ be a continuous discounted price process, $\mathbb Q\sim\mathbb P$ an equivalent local martingale measure (ELMM) on $[0,T]$, and $\vartheta$ admissible: $G_t=(\vartheta\cdot S)_t\ge-a$ for all $t$, some $a\ge0$. Suppose $G_T\ge0$ $\mathbb P$-a.s. Which argument shows $G_T=0$ $\mathbb P$-a.s.?
- $G$ is a $\mathbb Q$-local martingale bounded below, hence a $\mathbb Q$-supermartingale by Fatou; $\mathbb E_{\mathbb Q}G_T\le0$ with $G_T\ge0$ gives $G_T=0$ $\mathbb Q$-a.s., hence $\mathbb P$-a.s.
- $G$ is a $\mathbb Q$-local martingale bounded below, hence a true $\mathbb Q$-martingale; $\mathbb E_{\mathbb Q}G_T=0$ with $G_T\ge0$ gives $G_T=0$ $\mathbb Q$-a.s., hence $\mathbb P$-a.s.
- $G$ is a $\mathbb Q$-local martingale bounded below, hence a $\mathbb Q$-submartingale by Fatou; $\mathbb E_{\mathbb Q}G_T\ge0$, and with $G_T\ge0$ we get $G_T=0$ $\mathbb Q$-a.s., hence $\mathbb P$-a.s.
- $G$ is a $\mathbb Q$-local martingale bounded below, hence a $\mathbb Q$-supermartingale by Fatou; $\mathbb E_{\mathbb Q}G_T\le0$ gives $G_T=0$ $\mathbb Q$-a.s., which need not transfer to $\mathbb P$
<!-- YW5zOjA= -->
> Fatou along a localising sequence gives the supermartingale property for local martingales bounded below, so $\mathbb E_{\mathbb Q}G_T\le G_0=0$; a nonnegative variable with nonpositive mean vanishes $\mathbb Q$-a.s., and equivalence transfers this to $\mathbb P$. A local martingale bounded below need not be a martingale (the bubble example); the submartingale inequality gives no contradiction; under $\mathbb Q\sim\mathbb P$ null sets coincide.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (Continuous time: admissible), Self-check question 4, Common pitfalls (ELMM vs EMM); Steele (ST) Ch. 14 (deck: "Proposition: an ELMM excludes admissible arbitrage")

## completeness

Q: Finite $\Omega$, $\mathbb P(\omega)>0$ for all $\omega$, an EMM $\mathbb Q$ for discounted changes $\Delta S$, and the space of attainable claims $\mathcal A=\{c+\vartheta\cdot\Delta S\}\subsetneq\mathbb R^\Omega$ (incomplete). To build a second EMM, take $z\ne0$ and set $\mathbb Q'(\omega)=\mathbb Q(\omega)(1+\epsilon z(\omega))$. Which choice of $z$ and $\epsilon$ works?
- $z$ orthogonal to $\mathcal A$ in the Euclidean product $\sum_\omega z(\omega)f(\omega)=0$ for $f\in\mathcal A$, and $\epsilon\|z\|_\infty<1$
- $z$ orthogonal to $\mathcal A$ in $L^2(\mathbb Q)$, i.e. $\mathbb E_{\mathbb Q}[zf]=0$ for $f\in\mathcal A$, and any $\epsilon>0$, as $\mathcal A$ is a subspace
- $z$ orthogonal to $\mathcal A$ in $L^2(\mathbb Q)$, i.e. $\mathbb E_{\mathbb Q}[zf]=0$ for $f\in\mathcal A$, and $\epsilon\|z\|_\infty<1$
- $z$ orthogonal to $\Delta S$ only, $\mathbb E_{\mathbb Q}[z\,\Delta S]=0$ without the constants, and $\epsilon\|z\|_\infty<1$
<!-- YW5zOjI= -->
> Orthogonality to constants gives $\mathbb E_{\mathbb Q}z=0$ (total mass $1$), orthogonality to $\vartheta\cdot\Delta S$ gives $\mathbb E_{\mathbb Q'}\Delta S=\epsilon\mathbb E_{\mathbb Q}[z\Delta S]=0$, and $\epsilon\|z\|_\infty<1$ keeps $\mathbb Q'>0$, so $\mathbb Q'\sim\mathbb P$ is a second EMM. With the multiplicative form, Euclidean orthogonality does not give $\mathbb E_{\mathbb Q}[z\Delta S]=0$; a large $\epsilon$ breaks positivity; dropping constants breaks normalisation.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (Second FTAP and completeness); Resnick (RE) 10.16 (deck: "Proof of ($\Leftarrow$): incompleteness produces a second EMM")

Q: Brownian market on $[0,T]$: $W$ a Brownian motion generating $(\mathcal F_t)$, discounted price $dS_t=S_t\sigma_t(dW_t+\theta_tdt)$ with $\sigma_t>0$ and $\theta$ bounded, $\widetilde W=W+\int_0^\cdot\theta_sds$. For a bounded $\mathcal F_T$-measurable claim $H$, which construction gives the ELMM and the hedge?
- $\frac{d\mathbb Q}{d\mathbb P}=\mathcal E(\int\theta\,dW)_T$, $\widetilde W$ a $\mathbb Q$-BM; represent $\mathbb E_{\mathbb Q}[H\mid\mathcal F_t]=\mathbb E_{\mathbb Q}H+\int_0^t\varphi\,d\widetilde W$ and hold $\vartheta_t=\varphi_t/(S_t\sigma_t)$
- $\frac{d\mathbb Q}{d\mathbb P}=\mathcal E(-\int\theta\,dW)_T$, $\widetilde W$ a $\mathbb Q$-BM; represent $\mathbb E_{\mathbb Q}[H\mid\mathcal F_t]=\mathbb E_{\mathbb Q}H+\int_0^t\varphi\,d\widetilde W$ and hold $\vartheta_t=\varphi_t/(S_t\sigma_t)$
- $\frac{d\mathbb Q}{d\mathbb P}=\mathcal E(-\int\theta\,dW)_T$, $\widetilde W$ a $\mathbb Q$-BM; represent $\mathbb E_{\mathbb Q}[H\mid\mathcal F_t]=\mathbb E_{\mathbb Q}H+\int_0^t\varphi\,d\widetilde W$ and hold $\vartheta_t=\varphi_t/\sigma_t$
- $\frac{d\mathbb Q}{d\mathbb P}=\mathcal E(-\int\theta\,dW)_T$, $\widetilde W$ a $\mathbb Q$-BM; represent $\mathbb E_{\mathbb Q}[H\mid\mathcal F_t]=\mathbb E_{\mathbb Q}H+\int_0^t\varphi\,d\widetilde W$ and hold $\vartheta_t=\varphi_tS_t\sigma_t$
<!-- YW5zOjE= -->
> Girsanov with density $\mathcal E(-\int\theta dW)$ (Novikov holds, $\theta$ bounded) makes $\widetilde W=W+\int\theta$ a $\mathbb Q$-BM, so $dS=S\sigma\,d\widetilde W$ is a $\mathbb Q$-local martingale. The representation integrand $\varphi$ is the hedge in $\widetilde W$-units; since $\vartheta\,dS=\vartheta S\sigma\,d\widetilde W$, one needs $\vartheta=\varphi/(S\sigma)$. The density $\mathcal E(+\int\theta dW)$ adds drift instead of removing it — the sign pitfall of Class 09.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (Second FTAP and completeness), Self-check question 6; rules/09_representation-girsanov.md, Common pitfalls (sign of the drift); Karatzas–Shreve (KS) 5.8.B (deck: "Proof of ($\Leftarrow$): hedge = representation integrand")

## bubbles

Q: Zero rate; $B$ a 3-dimensional Brownian motion from $x\ne0$; discounted price $S=1/|B|$, $S_0=1/|x|$, a strict local martingale under the pricing measure $\mathbb Q$; $\Phi$ the standard normal CDF; and $\mathbb E_{\mathbb Q}S_T=S_0\bigl(2\Phi(1/(S_0\sqrt T))-1\bigr)$. What is the put–call parity gap $S_0-\mathbb E_{\mathbb Q}S_T$ and its limits as $T\to0$ and $T\to\infty$?
- $2S_0\bigl(1-\Phi(1/(S_0\sqrt T))\bigr)$, tending to $0$ as $T\to0$ and to $S_0$ as $T\to\infty$
- $S_0\bigl(1-\Phi(1/(S_0\sqrt T))\bigr)$, tending to $0$ as $T\to0$ and to $\tfrac12S_0$ as $T\to\infty$
- $2S_0\bigl(1-\Phi(1/(S_0\sqrt T))\bigr)$, tending to $S_0$ as $T\to0$ and to $0$ as $T\to\infty$
- $S_0\bigl(2\Phi(1/(S_0\sqrt T))-1\bigr)$, tending to $S_0$ as $T\to0$ and to $0$ as $T\to\infty$
<!-- YW5zOjA= -->
> $S_0-S_0(2\Phi-1)=2S_0(1-\Phi)$. As $T\to0$ the argument $1/(S_0\sqrt T)\to\infty$, $\Phi\to1$ and the gap vanishes; as $T\to\infty$, $\Phi\to\Phi(0)=\tfrac12$ and the gap tends to $S_0$: the whole price is bubble. The fourth option is $\mathbb E_{\mathbb Q}S_T$ itself, not the gap; dropping the factor $2$ gives the wrong long-horizon limit.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (Bubbles), Self-check question 7; rules/09_representation-girsanov.md, Key concepts (inverse Bessel(3)) (deck: "Deriving $\E_x[1/|B_t|]$, step 2: the closed form", "Bubble consequences")

Q: Zero rate; the discounted price $S\ge0$ is a strict local martingale under the unique ELMM $\mathbb Q$, so $\mathbb E_{\mathbb Q}S_T<S_0$; the payoff $S_T$ can be replicated by an admissible strategy with initial capital $\mathbb E_{\mathbb Q}S_T$. A trader shorts one unit of $S$ at $S_0$ and runs that replicating strategy. Which statement about this "free lunch" is correct?
- It is an admissible arbitrage with sure profit $S_0-\mathbb E_{\mathbb Q}S_T>0$, so NFLVR fails whenever the price has a bubble
- It is admissible because $S\ge0$ bounds the short position's value below by $-S_0$, so the profit $S_0-\mathbb E_{\mathbb Q}S_T$ is a free lunch
- It is not an arbitrage, because a strict local martingale bounded below satisfies $\mathbb E_{\mathbb Q}S_T=S_0$ after all, so the profit is $0$
- It is inadmissible: the short position's value $S_0-S_t+V_t$ is unbounded below since $S_t$ is unbounded above, so NFLVR is not contradicted
<!-- YW5zOjM= -->
> The combined wealth is $S_0-S_t$ plus the replicating value $V_t=\mathbb E_{\mathbb Q}[S_T\mid\mathcal F_t]$, which stays bounded while $S_t=1/|B_t|$ can be arbitrarily large: no finite credit line covers it, so the strategy is not admissible and NFLVR (which only restricts admissible strategies) is intact. $S\ge0$ bounds a long position, not a short one; a local martingale bounded below is only a supermartingale, so $\mathbb E_{\mathbb Q}S_T<S_0$ is possible.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (Bubbles; NFLVR) (deck: "Pitfall 5: shorting a bubble is not a free lunch")
