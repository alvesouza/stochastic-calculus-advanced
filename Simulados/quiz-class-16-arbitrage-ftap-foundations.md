---
quiz: "Class 16 — Arbitrage and the FTAP: foundations"
tags:
  foundations: "Foundations: no-arbitrage and martingale measures"
  formal-setup: "Formal setup: arbitrage and admissible strategies"
  conditions: "Conditions: martingale measure and NFLVR"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal statements: Delbaen–Schachermayer and superreplication"
  empirics: "Testing no-arbitrage numerically and on prices"
---

## foundations

Q: Finite $\Omega$ with $\mathbb P(\omega)>0$ for every $\omega$, zero rate (prices discounted), one-period changes $\Delta S=S_1-S_0\in\mathbb R^d$. Which is the complete statement of the first FTAP (Harrison–Pliska), with the role of each condition?
- No arbitrage iff there is $\mathbb Q\sim\mathbb P$ with $\mathbb E_{\mathbb Q}[\Delta S]=0$; equivalence ($\mathbb Q(\omega)>0$ for all $\omega$) rules out gains on $\mathbb Q$-null states
- No arbitrage iff there is $\mathbb Q\ll\mathbb P$ with $\mathbb E_{\mathbb Q}[\Delta S]=0$; absolute continuity suffices because $\mathbb Q$ only has to price the claims that are traded
- No arbitrage iff there is a unique $\mathbb Q\sim\mathbb P$ with $\mathbb E_{\mathbb Q}[\Delta S]=0$; uniqueness is what rules out arbitrages built from two different pricing measures
- No arbitrage iff there is $\mathbb Q\sim\mathbb P$ with $\mathbb E_{\mathbb Q}[S_1]=S_0$ in undiscounted prices; the riskless rate enters only through the payoff of the bond
<!-- YW5zOjA= -->
> The theorem pairs NA with an equivalent measure making discounted prices martingales. With $\mathbb Q\ll\mathbb P$ only, a portfolio paying off on a $\mathbb Q$-null state has $\mathbb Q$-price $0$ and positive $\mathbb P$-payoff: an arbitrage survives. Uniqueness is the second FTAP (completeness), not a condition of the first; undiscounted martingales are wrong whenever the rate is nonzero.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (One-period / finite $\Omega$: FTAP), Common pitfalls; Resnick (RE) 10.16 "Fundamental Theorems of Mathematical Finance" (deck: "Theorem (first FTAP, finite $\Omega$)")

Q: Moving from finite $\Omega$ to a continuous-time market with discounted price $S$ a semimartingale, which chain correctly lists what changes in the definition of no-arbitrage and in the dual object?
- Nothing changes: NA for all predictable $\vartheta$ is equivalent to an EMM under which $S$ is a true martingale, exactly as in finite $\Omega$
- Strategies must be admissible, NA is replaced by NFLVR, and the dual object is an EMM under which $S$ is a true $\mathbb Q$-martingale
- Strategies must be admissible, NA is strengthened to NFLVR, and the dual weakens to an ELMM ($S$ a $\mathbb Q$-local martingale; σ-martingale in general)
- Strategies must be admissible, NA itself is kept, and the dual object weakens to an ELMM ($S$ a $\mathbb Q$-local martingale; σ-martingale in general)
<!-- YW5zOjI= -->
> Without admissibility even Black–Scholes has arbitrage (doubling); with it, NA alone is too weak to give a dual measure, so it is strengthened to NFLVR, and the dual is an equivalent measure under which $S$ is only a local (or σ-) martingale. Demanding a true martingale is the "ELMM is not EMM" pitfall: admissible gains are only supermartingales.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (Continuous time; NFLVR and the first FTAP), Common pitfalls; Steele (ST) Ch. 14 (deck: "Diagram: how the no-arbitrage conditions fit")

## formal-setup

Q: One period, discounted price changes $\Delta S=S_1-S_0\in\mathbb R^d$ on a probability space $(\Omega,\mathcal F,\mathbb P)$. Which is the definition of an arbitrage $\vartheta\in\mathbb R^d$ used in the course?
- $\mathbb E_{\mathbb P}[\vartheta\cdot\Delta S]>0$: the portfolio has positive expected gain at zero initial cost, the investor being risk neutral under $\mathbb P$
- $\vartheta\cdot\Delta S\ge0$ $\mathbb P$-a.s. and $\mathbb P(\vartheta\cdot\Delta S>0)>0$: no loss in any state and a gain with positive probability
- $\vartheta\cdot\Delta S>0$ $\mathbb P$-a.s.: a strictly positive gain in every state, which is the only kind of riskless profit a market can offer
- $\vartheta\cdot\Delta S\ge0$ $\mathbb Q$-a.s. and $\mathbb Q(\vartheta\cdot\Delta S>0)>0$ for some martingale measure $\mathbb Q$, not necessarily equivalent to $\mathbb P$
<!-- YW5zOjE= -->
> An arbitrage costs nothing (discounted, zero initial capital), never loses and sometimes wins; only the null sets of $\mathbb P$ matter. A positive expected gain is just a good bet, with possible losses; the strict version ("strong arbitrage") is a special case, so excluding it is too weak a requirement; arbitrage is defined under $\mathbb P$, before any $\mathbb Q$.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (One-period / finite $\Omega$: arbitrage); Resnick (RE) 10.16 (deck: "Setup 3: admissibility, arbitrage, viability, EMM")

Q: Continuous-time market, discounted price $S$ a continuous semimartingale on $[0,T]$, self-financing gains $(\vartheta\cdot S)_t=\int_0^t\vartheta_u\,dS_u$ for predictable $\vartheta$. Which is the course's definition of an admissible strategy?
- $(\vartheta\cdot S)_T\ge-a$ a.s. for some constant $a\ge0$: only the terminal loss has to be bounded below, intermediate losses being irrelevant
- $(\vartheta\cdot S)_t\ge-a_t$ for all $t$, with $a_t$ an adapted finite process: every path's credit line may be random but finite at each time
- $\mathbb E_{\mathbb P}\sup_{t\le T}|(\vartheta\cdot S)_t|<\infty$: the gains are integrable uniformly in time, which excludes doubling strategies
- $(\vartheta\cdot S)_t\ge-a$ for all $t\in[0,T]$ a.s., for some constant $a\ge0$: a deterministic credit line bounds the running wealth
<!-- YW5zOjM= -->
> The bound is uniform in time and deterministic; it is what makes gains local martingales bounded below, hence supermartingales under any ELMM. A terminal bound alone is met by the stopped doubling strategy (its terminal gain is $1$) while its running minimum is unbounded; a random credit line restores the doubling arbitrage; integrability is a different condition from the one the theorem uses.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (Continuous time: Admissible); Steele (ST) Ch. 14; Øksendal (OK) 12.1 (deck: "Admissibility and arbitrage")

## conditions

Q: Finite market with states $\omega_1,\dots,\omega_n$ and the matrix $D$ of discounted price changes ($D_{\omega,j}=\Delta S_j(\omega)$). Which conditions on a vector $q\in\mathbb R^n$ exactly characterise an equivalent martingale measure?
- $q_\omega\ge0$ for all $\omega$, $\sum_\omega q_\omega=1$, and $D^\top q=0$: a probability vector under which every discounted price change has mean zero
- $q_\omega>0$ for all $\omega$, $\sum_\omega q_\omega=1$, and $D^\top q\ge0$: a strictly positive vector under which no asset has a negative mean change
- $q_\omega>0$ for all $\omega$, $\sum_\omega q_\omega=1$, and $D^\top q=0$: a strictly positive probability giving every price change mean zero
- $q_\omega>0$ for all $\omega$, and $Dq=0$: a strictly positive vector, not necessarily normalised, orthogonal to the matrix of price changes
<!-- YW5zOjI= -->
> Normalisation makes $q$ a probability, strict positivity makes it equivalent to $\mathbb P$, and $D^\top q=0$ is the martingale condition $\mathbb E_{\mathbb Q}\Delta S_j=0$ for every asset. This is why the course's LP maximises $\min_\omega q_\omega$: a value $0$ means the polytope touches the boundary (only $\mathbb Q\ll\mathbb P$). $D^\top q\ge0$ is a supermartingale-type condition; $Dq$ has the wrong dimension.
> Ref: rules/16_arbitrage-ftap.md, Code patterns (finite-$\Omega$ FTAP as an LP), Common pitfalls (strict positivity) (deck: "Code 1: what each step does")

Q: Let $S$ be a discounted semimartingale on $[0,T]$ and admissible strategies as in the course. Which is the definition of No Free Lunch with Vanishing Risk (NFLVR)?
- There is no sequence of admissible $\vartheta^n$ with $(\vartheta^n\cdot S)_T^-\to0$ uniformly and $(\vartheta^n\cdot S)_T\to f\ge0$ a.s. with $\mathbb P(f>0)>0$
- There is no admissible $\vartheta$ with $(\vartheta\cdot S)_T\ge0$ a.s. and $\mathbb P((\vartheta\cdot S)_T>0)>0$, the risk of the strategy vanishing identically
- There is no sequence of admissible $\vartheta^n$ with $(\vartheta^n\cdot S)_T^-\to0$ in probability and $(\vartheta^n\cdot S)_T\to f\ge0$ a.s. with $\mathbb P(f>0)>0$
- There is no sequence of strategies $\vartheta^n$, admissible or not, with $(\vartheta^n\cdot S)_T^-\to0$ uniformly and $\mathbb E(\vartheta^n\cdot S)_T\to c>0$
<!-- YW5zOjA= -->
> NFLVR rules out limits of admissible strategies whose downside vanishes uniformly (in $L^\infty$) while the payoff converges to a nonnegative, nontrivial $f$. The single-strategy version is plain NA, which is strictly weaker; convergence of the negative parts in probability gives a stronger notion than the theorem needs; dropping admissibility makes everything an arbitrage again.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (NFLVR and the first FTAP); Delbaen–Schachermayer (1997 summary) (deck: "NFLVR: the right notion of no arbitrage")

## assumptions

Q: The admissibility bound $(\vartheta\cdot S)_t\ge-a$ is imposed in continuous time. What exactly does it buy, and what happens without it in the Bachelier market $S=W$ with zero rate?
- It buys completeness: every bounded claim becomes replicable; without it the Bachelier market is incomplete, as the hedge of a digital is unbounded
- It buys the martingale property of gains under any ELMM; without it gains are only local martingales and prices are no longer defined as expectations
- It buys uniqueness of the ELMM; without it many measures make $W$ a local martingale, and the doubling strategy selects one of them as the price
- It buys gains that are local martingales bounded below, so $\mathbb Q$-supermartingales under any ELMM; without it the doubling strategy is an arbitrage
<!-- YW5zOjM= -->
> A local martingale bounded below is a supermartingale (Fatou), so $\mathbb E_{\mathbb Q}(\vartheta\cdot S)_T\le0$ and no admissible arbitrage exists. It does not make gains true martingales (suicide strategies and bubbles show that), and it is unrelated to completeness or to uniqueness of $\mathbb Q$, which is already unique in the Bachelier market. Without the bound, the doubling strategy turns $0$ into $1$ almost surely.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (Continuous time), Learning goals; Steele (ST) Ch. 14 (deck: "Theorem: the doubling strategy", "Proposition: an ELMM excludes admissible arbitrage")

Q: In the Brownian market $dS=S\sigma(dW+\theta\,dt)$, the second FTAP gives completeness, i.e. a unique ELMM. Which assumptions does that conclusion use, and what breaks without them?
- Only NFLVR: any market without free lunches has a unique ELMM, so stochastic volatility and jumps are complete as soon as they are arbitrage-free
- $W$ generates the filtration and $\sigma$ is invertible (as many assets as noises); with stochastic volatility or jumps $\mathbb Q$ is not unique
- The filtration is generated by $W$ and $\theta$ is bounded; with stochastic volatility or jumps Novikov fails, so no ELMM exists at all and the market has arbitrage
- Continuous paths of $S$ and $\sigma$ constant; with any time-varying $\sigma_t$ the representation theorem fails and the ELMM is no longer unique
<!-- YW5zOjE= -->
> Uniqueness comes from the martingale representation theorem in the Brownian filtration (Class 09): the representation integrand is the hedge, and an invertible $\sigma$ turns it into a position in the assets. Extra sources of noise (a second BM driving volatility, jumps) leave directions that cannot be hedged and give a family of ELMMs; that is incompleteness, not arbitrage. Time-varying (adapted) $\sigma$ is fine.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (Second FTAP and completeness), Self-check question 6; Karatzas–Shreve (KS) 5.8 (deck: "Completeness $\iff$ martingale representation")

## formal-results

Q: Which is the correct statement of the Delbaen–Schachermayer theorem (first FTAP in continuous time)?
- For every semimartingale $S$: NA for admissible strategies iff there is $\mathbb Q\sim\mathbb P$ under which $S$ is a true martingale (an EMM)
- For a locally bounded semimartingale $S$: NFLVR iff there is $\mathbb Q\sim\mathbb P$ under which $S$ is a local martingale; for general $S$, a σ-martingale
- For a locally bounded semimartingale $S$: NFLVR iff there is $\mathbb Q\ll\mathbb P$ under which $S$ is a local martingale; for general $S$, a σ-martingale
- For a locally bounded semimartingale $S$: NFLVR iff there is a unique $\mathbb Q\sim\mathbb P$ under which $S$ is a local martingale (an ELMM)
<!-- YW5zOjE= -->
> The hypotheses matter: local boundedness gives local martingales, while unbounded jumps need σ-martingales; the measure is equivalent, not merely absolutely continuous; the condition is NFLVR, not NA. Uniqueness is the separate completeness statement. The proof (statement level here) is a separation argument in $L^\infty$ plus closedness of the superreplicable cone.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (NFLVR and the first FTAP); Delbaen–Schachermayer (1997 summary) (deck: "The Delbaen--Schachermayer theorem (statement)")

Q: Let $\mathcal M_e$ be the set of equivalent (local) martingale measures and $H\ge0$ a claim. Which is the correct statement of superreplication duality and the optional decomposition?
- $\pi(H)=\inf_{\mathbb Q\in\mathcal M_e}\mathbb E_{\mathbb Q}H$ is the minimal admissible superhedging capital, and $\operatorname{ess\,inf}_{\mathbb Q}\mathbb E_{\mathbb Q}[H\mid\mathcal F_t]=\pi(H)+(\vartheta\cdot S)_t+C_t$ with $C$ increasing
- $\pi(H)=\sup_{\mathbb Q\in\mathcal M_e}\mathbb E_{\mathbb Q}H$ is the minimal admissible superhedging capital, attained by some $\mathbb Q^*\in\mathcal M_e$, and $\mathbb E_{\mathbb Q^*}[H\mid\mathcal F_t]=\pi(H)+(\vartheta\cdot S)_t$
- $\pi(H)=\sup_{\mathbb Q\in\mathcal M_e}\mathbb E_{\mathbb Q}H$ is the minimal admissible superhedging capital, and $\operatorname{ess\,sup}_{\mathbb Q}\mathbb E_{\mathbb Q}[H\mid\mathcal F_t]=\pi(H)+(\vartheta\cdot S)_t+C_t$ with $C$ increasing
- $\pi(H)=\sup_{\mathbb Q\in\mathcal M_e}\mathbb E_{\mathbb Q}H$ is the minimal admissible superhedging capital, and $\operatorname{ess\,sup}_{\mathbb Q}\mathbb E_{\mathbb Q}[H\mid\mathcal F_t]=\pi(H)+(\vartheta\cdot S)_t-C_t$ with $C$ increasing
<!-- YW5zOjM= -->
> The seller's price is the supremum over pricing measures; the upper value process is a supermartingale under every $\mathbb Q$, and the optional decomposition writes it as initial capital plus gains minus an increasing consumption $C$ (the superhedge may throw money away). The supremum need not be attained by an equivalent measure (trinomial example: only at $q_m=0$); the infimum is the buyer's (subhedging) price; $+C$ would make it a submartingale.
> Ref: rules/16_arbitrage-ftap.md, Key concepts (Superreplication) (deck: "Superreplication and the optional decomposition (statement)", "Worked Example 1 (answer and interpretation)")

## empirics

Q: A linear program classifies random finite one-period markets (matrix $D$ of discounted changes) as having an EMM or an arbitrage. Which verification protocol is the course's?
- Check each certificate independently of the solver ($q_{\min}>10^{-9}$, $|D^\top q|<10^{-10}$, or $D\theta\ge0$ with a positive entry), expect exactly one, and log $q_{\min}$
- For each market accept the solver's status flag as the certificate, since by Harrison–Pliska exactly one of the two LPs is feasible; no independent check is required for exact LP solvers
- For each market verify the EMM certificate only, since an arbitrage certificate follows whenever $q_{\min}\le0$; markets with $q_{\min}$ near $0$ are classified as arbitrage-free
- For each market accept $q\ge0$ with $D^\top q=0$ as an EMM certificate, since the theorem only needs a nonnegative solution of the martingale equations, zeros allowed
<!-- YW5zOjA= -->
> The theorem says exactly one certificate exists, so both directions must be found and checked independently: strict positivity (up to a stated tolerance) and the martingale equations for $q$, or a nonnegative, nonzero payoff for $\theta$. Markets whose EMM barely touches the simplex are where tolerances misclassify, hence logging $q_{\min}$. A nonnegative $q$ with zeros is only $\mathbb Q\ll\mathbb P$, not an EMM.
> Ref: rules/16_arbitrage-ftap.md, Code patterns (check each certificate independently) (deck: "Numerical verification 1: the FTAP certificates", "Numerical verification 3: threats and how to read the checks")

Q: How can no-arbitrage be tested empirically, in simulations of a continuous-time model or on observed option prices with strike $K$, maturity $T$ and zero rate?
- Simulate many paths and show that no tested strategy makes money; if none of a large family of strategies does, no arbitrage is established for the model
- Test the martingale identity $\mathbb E_{\mathbb Q}S_T=S_0$ by Monte Carlo; any $z$-score beyond $3$ proves an arbitrage, and parity gaps $C-P\ne S_0-K$ are always arbitrage opportunities
- Test consequences: martingale identities by $z$-scores over several tests, and parity $C-P$ vs $S_0-K$ net of bid–ask; a gap may be a bubble, not arbitrage
- Test consequences: parity $C-P=S_0-K$ must hold exactly in mid prices, so any nonzero gap in data rejects no-arbitrage; martingale tests are unnecessary once parity holds
<!-- YW5zOjI= -->
> Simulation cannot prove "no arbitrage" in continuous time; it checks consequences of the theorems, and several 3-SE checks will occasionally produce one near the edge, so rerun before calling a failure. On data, a deviation from parity counts only beyond transaction costs, and under a strict-local-martingale price $C-P=\mathbb E_{\mathbb Q}S_T-K<S_0-K$ without any admissible arbitrage (the deck's bubble: $-0.3167$ vs naive $0$).
> Ref: rules/16_arbitrage-ftap.md, Key concepts (Bubbles: put–call parity) (deck: "Numerical verification 2: doubling and the bubble", "Numerical verification 3: threats and how to read the checks", "Pitfall 5: shorting a bubble is not a free lunch")
