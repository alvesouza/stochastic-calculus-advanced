---
quiz: "Class 03 — Continuous-time martingales: foundations"
tags:
  foundations: "Foundations: filtrations, class D and decomposition"
  formal-setup: "Formal setup: measurability and random times"
  conditions: "Conditions: sampling and regularity"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal statements of the results"
  empirics: "Numerical verification by simulation and testing"
---

## foundations

Q: A filtration $(\mathcal F_t)_{t\ge0}$ on a complete space $(\Omega,\mathcal F,\mathbb P)$ satisfies the usual conditions when which two properties hold?
- $\mathcal F_0$ is trivial, $\{\emptyset,\Omega\}$, and $\mathcal F_t=\mathcal F_{t-}=\sigma\bigl(\bigcup_{s<t}\mathcal F_s\bigr)$ for every $t>0$
- $\mathcal F_0$ contains all $\mathbb P$-null sets of $\mathcal F$, and $\mathcal F_t=\mathcal F_{t+}=\bigcap_{s>t}\mathcal F_s$ for every $t\ge0$
- $\mathcal F$ is $\mathbb P$-complete, and $\mathcal F_t=\mathcal F_{t+}=\bigcap_{s>t}\mathcal F_s$ for every $t\ge0$
- $\mathcal F_0$ contains all $\mathbb P$-null sets of $\mathcal F$, and $\mathcal F_t=\mathcal F_{t-}=\sigma\bigl(\bigcup_{s<t}\mathcal F_s\bigr)$ for every $t>0$
<!-- YW5zOjE= -->
> Usual conditions = augmentation (null sets in $\mathcal F_0$, so modifications of adapted processes stay adapted) plus right-continuity ($\mathcal F_t=\mathcal F_{t+}$, so optional times are stopping times). Completeness of $\mathcal F$ alone does not put the null sets into $\mathcal F_0$; left-continuity is a different property; a trivial $\mathcal F_0$ excludes the null sets. The augmented Brownian filtration satisfies them.
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Usual conditions); KS 1.2, 2.7

Q: Let $X$ be a right-continuous adapted process. Which statement defines "$X$ is of class D"?
- $\{X_t:t\ge0\}$ is uniformly integrable, i.e. $\lim_K\sup_t\mathbb E[|X_t|\mathbf 1_{\{|X_t|>K\}}]=0$
- $\{X_\tau:\tau\le a\text{ a stopping time}\}$ is uniformly integrable for every fixed $a\in[0,\infty)$
- $\sup_{\tau}\mathbb E|X_\tau|<\infty$, the supremum taken over all finite stopping times $\tau$
- $\{X_\tau:\tau\text{ a finite stopping time}\}$ is uniformly integrable, the times possibly unbounded
<!-- YW5zOjM= -->
> Class D asks for uniform integrability over all finite stopping times, not only deterministic times; bounded stopping times give the weaker class DL, which suffices for Doob–Meyer, while class D gives a UI martingale part and $\mathbb EA_\infty<\infty$. $L^1$-boundedness over stopping times is weaker than UI. A UI martingale is of class D (optional stopping + UI of conditional expectations).
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Class D and Doob–Meyer); deck class 03, In-class exercise 4 (KS Problem 1.4.9)

## formal-setup

Q: Which statement defines progressive measurability of $X=(X_t)_{t\ge0}$, and what does it buy?
- $(s,\omega)\mapsto X_s(\omega)$ on $[0,t]\times\Omega$ is $\mathcal B[0,t]\otimes\mathcal F_t$-measurable for each $t$; it makes $X_\tau$ $\mathcal F_\tau$-measurable
- $(s,\omega)\mapsto X_s(\omega)$ on $[0,\infty)\times\Omega$ is $\mathcal B[0,\infty)\otimes\mathcal F$-measurable; it makes $X_\tau$ $\mathcal F_\tau$-measurable
- $X_t$ is $\mathcal F_t$-measurable for each $t$; together with Fubini, it makes $\int_0^tX_s\,ds$ an $\mathcal F_t$-measurable variable
- $X$ has left-continuous paths and is adapted; it makes $X_\tau$ $\mathcal F_{\tau}$-measurable and $\int_0^tX_sds$ adapted
<!-- YW5zOjA= -->
> Progressivity is joint measurability on each $[0,t]\times\Omega$ with respect to the information $\mathcal F_t$ available at $t$. It makes $X_\tau$ $\mathcal F_\tau$-measurable and $\int_0^tX_sds$ adapted. Joint measurability with respect to $\mathcal F$ ignores the filtration; adaptedness alone is not joint measurability; adapted left- (or right-) continuous processes are progressive, but that is a sufficient condition, not the definition.
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Processes and versions) and Self-check 3; KS 1.1

Q: Let $X$ be a right-continuous adapted process, $G$ an open set and $\tau_G=\inf\{t:X_t\in G\}$. Which statement is correct?
- $\tau_G$ is always a stopping time, since $\{\tau_G\le t\}=\bigcup_{q\le t,\ q\in\mathbb Q}\{X_q\in G\}\in\mathcal F_t$
- $\tau_G$ is a stopping time only if $G$ is closed, and for open $G$ it is not even an optional time
- $\tau_G$ is optional, via rational times before $t$; it is a stopping time when $\mathcal F_t=\mathcal F_{t+}$
- $\tau_G$ is optional, $\{\tau_G<t\}=\bigcup_{q<t,\ q\in\mathbb Q}\{X_q\in G\}\in\mathcal F_t$; a stopping time with no further condition
<!-- YW5zOjI= -->
> Right-continuity and openness let you check rational times before $t$, so $\{\tau_G<t\}\in\mathcal F_t$: $\tau_G$ is optional. Whether $\{\tau_G\le t\}\in\mathcal F_t$ may need a peek just after $t$ (the path can touch $\partial G$ at $t$ and enter $G$ right after), so in general it holds only with a right-continuous filtration. For closed $F$ and continuous $X$, $\tau_F$ is a stopping time.
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Stopping and optional times) and Common pitfalls

## conditions

Q: Under which hypotheses does continuous-time optional sampling, $\mathbb E[X_\tau\mid\mathcal F_\sigma]\ge X_\sigma$ a.s. for stopping times $\sigma\le\tau$, hold?
- $X$ is a right-continuous submartingale with a last element $X_\infty$ (for instance $X$ uniformly integrable)
- $X$ is a submartingale with a last element $X_\infty$, path regularity being unnecessary since $\sigma,\tau$ are stopping times
- $X$ is a right-continuous submartingale and $\tau<\infty$ a.s., uniform integrability being needed only for martingales
- $X$ is a right-continuous submartingale bounded in $L^1$, which gives a.s. convergence and hence a last element
<!-- YW5zOjA= -->
> The proof samples on the dyadic grid ($\sigma_n\le\tau_n$), applies the discrete theorem, and passes to the limit using right-continuity (to get $X_{\tau_n}\to X_\tau$) and UI of $(X_{\tau_n})$ (to pass expectations). Without a last element it fails: BM with $\tau_1=\inf\{t:W_t=1\}$ gives $\mathbb EW_{\tau_1}=1\ne0$. $L^1$-boundedness gives an a.s. limit, not a closing element.
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Optional sampling) and Common pitfalls; KS 1.3.22, LG 3.4

Q: When does a submartingale $X$ admit a càdlàg modification that is still a submartingale?
- Always, since upcrossings along the dyadic rationals are a.s. finite for every submartingale on every finite interval
- When $(\mathcal F_t)$ satisfies the usual conditions and $t\mapsto\mathbb EX_t$ is right-continuous
- When $X$ is uniformly integrable, whatever the filtration, since a closing element fixes the path at every time
- When $(\mathcal F_t)$ satisfies the usual conditions and $t\mapsto\mathbb EX_t$ is continuous and nondecreasing
<!-- YW5zOjE= -->
> Finite upcrossings along the rationals give right limits $X_{t+}$ along $\mathbb Q$ for every submartingale; the usual conditions make $X_{t+}$ adapted and a modification candidate, and right-continuity of the mean gives $X_{t+}=X_t$ a.s. Continuity of the mean is more than needed, and UI without the usual conditions does not make $X_{t+}$ adapted. Under the usual conditions every martingale (constant mean) has a càdlàg modification.
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Regularity); KS 1.3

## assumptions

Q: In Doob's maximal inequalities in continuous time, $\lambda\mathbb P(\sup_{s\le t}X_s\ge\lambda)\le\mathbb EX_t^+$, what does the assumption that $X$ is right-continuous buy?
- It makes $X$ uniformly integrable on $[0,t]$, which the discrete proof needs to pass to the limit
- Nothing: the inequality holds for every submartingale, as the supremum of a submartingale is always measurable
- It makes $X$ predictable, so that the first passage over $\lambda$ is a predictable stopping time
- It reduces $\sup_{s\le t}X_s$ to a countable, hence measurable, supremum over rationals and $t$
<!-- YW5zOjM= -->
> Apply the discrete inequality on finite sets increasing to $D=\mathbb Q\cap[0,t]\cup\{t\}$ and use monotone convergence; right-continuity identifies the supremum over $D$ with the supremum over $[0,t]$. For an arbitrary process $\sup_{s\le t}X_s$ need not even be a random variable. Right-continuity buys neither UI nor predictability.
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Convergence, inequalities) and Common pitfalls; deck class 03, "Proof of Doob's inequalities: discrete → continuous"

Q: Doob–Meyer requires a right-continuous submartingale of class DL. What does class DL buy, and what breaks without it?
- It buys continuity of $A$; without it the decomposition still exists but the compensator may jump
- It buys uniqueness of $A$; without it the decomposition exists but different predictable $A$ can serve
- It makes the dyadic compensators $A^{(n)}_a$ UI, so they have a limit; $1/|B|$ in $\mathbb R^3$ fails it
- It makes the martingale part UI; without it the decomposition holds with $M$ a martingale that is not closed
<!-- YW5zOjI= -->
> Existence is proved by discretising, taking the discrete Doob compensators $A^{(n)}$, and using class DL to get UI of $A^{(n)}_a$, so a weak-$L^1$ limit exists (Dunford–Pettis). Uniqueness comes from naturality, not from DL; continuity of $A$ comes from continuity (regularity) of $X$; UI of $M$ is what class D (not DL) adds. The 3-d Bessel inverse $1/|B|$ is a local martingale and supermartingale that is not of class D, so it is not a true martingale.
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Class D and Doob–Meyer) and Common pitfalls; KS Thm. 1.4.10

## formal-results

Q: Which is the Doob–Meyer theorem as stated in the course (KS Thm. 1.4.10)?
- Every submartingale is uniquely $X=M+A$, $M$ a martingale and $A$ an adapted increasing process with $A_0=0$
- Under the usual conditions, every right-continuous submartingale is uniquely $X=M+A$, $M$ a martingale and $A$ continuous increasing with $A_0=0$
- Under the usual conditions, a right-continuous class DL submartingale is uniquely $X=M+A$, $M$ a martingale and $A$ adapted increasing with $A_0=0$
- Under the usual conditions, a right-continuous class DL submartingale is uniquely $X=M+A$, $M$ a càdlàg martingale and $A$ natural increasing, $A_0=0$
<!-- YW5zOjM= -->
> The hypotheses are the usual conditions, right-continuity and class DL; the compensator is natural (equivalently predictable), which is what makes it unique — "adapted" is not enough, since for Poisson both $\lambda t$ and $N_t$ make $M^2-A$ a martingale. $A$ is continuous only when $X$ is continuous (regular). Without class DL existence fails.
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Class D and Doob–Meyer); KS Thm. 1.4.10

Q: Let $M$ be a right-continuous martingale and $p>1$. Which is Doob's $L^p$ inequality in continuous time?
- $\bigl\|\sup_{s\le t}|M_s|\bigr\|_p\le\frac p{p-1}\|M_t\|_p$ for every $t\ge0$
- $\bigl\|\sup_{s\le t}|M_s|\bigr\|_p\le p\,\|M_t\|_p$ for every $t\ge0$
- $\bigl\|\sup_{s\le t}|M_s|\bigr\|_p\le\frac p{p-1}\|M_0\|_p$ for every $t\ge0$
- $\bigl\|\sup_{s\le t}|M_s|\bigr\|_p\le\frac{p-1}p\|M_t\|_p$ for every $t\ge0$
<!-- YW5zOjA= -->
> The constant is the conjugate exponent $q=p/(p-1)$, and the bound uses the terminal value $M_t$ ($|M|$ is a submartingale whose $L^p$ norm grows in $t$). $\frac{p-1}p<1$ would contradict $\sup|M_s|\ge|M_t|$; $M_0$ cannot control later fluctuations. For $p=2$: $\mathbb E\sup_{s\le t}M_s^2\le4\mathbb EM_t^2$, used to show $\mathcal M_2^c$ is closed.
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Convergence, inequalities); KS 1.3

## empirics

Q: Euler paths with step $\Delta$ estimate $\mathbb EU_1=1$ for $U_1=\inf\{t:|B_t|=1\}$ and give $1.120\pm0.006$ at $\Delta=10^{-2}$ and $1.031\pm0.006$ at $\Delta=10^{-3}$. What is the correct diagnosis?
- Monte Carlo noise: the error is a few standard errors, so more paths at $\Delta=10^{-2}$ will remove it
- Optional stopping fails for $B^2-t$ at $U_1$, because $U_1$ is unbounded, so $\mathbb EU_1\ne1$ in truth
- Discretisation bias: the discrete path detects the exit late; the bias decays like $\sqrt\Delta$
- Discretisation bias of order $\Delta$, the weak Euler rate, so halving $\Delta$ halves the error
<!-- YW5zOjI= -->
> The error at $\Delta=10^{-2}$ is about 19 standard errors, and still about 5 at $\Delta=10^{-3}$: it is bias, not noise. Discrete monitoring sees the exit only at grid times, overshooting by about $0.5826\sqrt\Delta$, so $(1+0.5826\sqrt\Delta)^2-1\approx0.12$ and $0.037$ — matching the data and decaying like $\sqrt\Delta$. $\mathbb EU_1=a^2=1$ holds: $B^2_{t\wedge U_1}\le1$ justifies the limit.
> Ref: rules/03_continuous-time-martingales.md, Common pitfalls; deck class 03, Worked example 2 and "Numerical verification: threats"

Q: For a Poisson process with rate $\lambda$ and $M_t=N_t-\lambda t$, a simulation checks that $\overline{M_t^2-\lambda t}$ and $\overline{M_t^2-N_t}$ are both within 3 SE of $0$. What does this test establish about $\langle M\rangle$ and $[M]$?
- It shows $\langle M\rangle=[M]$, since both candidate brackets pass the same martingale-mean test
- It cannot separate $\lambda t$ from $N_t$: both have mean $\lambda t$; only a pathwise check does
- It identifies $\langle M\rangle=\lambda t$, because a deterministic process always has a smaller sample variance
- It rejects $[M]=N_t$, because $N_t$ is random and the test statistic has a larger standard error
<!-- YW5zOjE= -->
> A mean test of "$M^2-A$ has mean zero" only checks $\mathbb EA_t=\lambda t$, which both brackets satisfy. They are different processes: $\langle M\rangle$ is the predictable compensator (deterministic here), $[M]=\sum(\Delta M)^2=N$ is random; the distinction is checked pathwise, and predictability is a structural property no mean test sees. Passing a test means the bias is below the noise, not identification.
> Ref: rules/03_continuous-time-martingales.md, Code patterns; deck class 03, Worked example 1 and "Numerical verification: theorem → test"
