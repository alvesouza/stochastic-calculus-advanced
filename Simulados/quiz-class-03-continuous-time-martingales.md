---
quiz: "Class 03 — Continuous-time martingales: derivations"
tags:
  processes-times: "Versions, measurability and stopping times"
  optional-sampling: "Optional sampling in continuous time"
  compensators: "Doob–Meyer, compensators and the space of L² martingales"
---

## processes-times

Q: Let $\tau$ be a stopping time of a filtration $(\mathcal F_t)_{t\ge0}$ (not assumed right-continuous). Which dyadic approximation is a sequence of stopping times converging to $\tau$, and why?
- $\tau_n=\lfloor2^n\tau\rfloor2^{-n}$: $\{\tau_n\le k2^{-n}\}=\{\tau\le k2^{-n}\}\in\mathcal F_{k2^{-n}}$, and $\tau_n\uparrow\tau$
- $\tau_n=\lceil2^n\tau\rceil2^{-n}$: $\{\tau_n\le k2^{-n}\}=\{\tau\le k2^{-n}\}\in\mathcal F_{k2^{-n}}$, and $\tau_n\downarrow\tau$
- $\tau_n=\lfloor2^n\tau\rfloor2^{-n}$: $\{\tau_n\le k2^{-n}\}=\{\tau<(k+1)2^{-n}\}\in\mathcal F_{k2^{-n}}$, and $\tau_n\uparrow\tau$
- $\tau_n=\lceil2^n\tau\rceil2^{-n}$: $\{\tau_n\le k2^{-n}\}=\{\tau<k2^{-n}\}$, which needs a right-continuous filtration
<!-- YW5zOjE= -->
> $\lceil2^n\tau\rceil\le k$ iff $2^n\tau\le k$, so $\{\tau_n\le k2^{-n}\}=\{\tau\le k2^{-n}\}\in\mathcal F_{k2^{-n}}$; $\tau_n$ takes dyadic values, $\tau_n\ge\tau$, and $\tau_n\downarrow\tau$. Rounding down gives $\{\lfloor2^n\tau\rfloor\le k\}=\{\tau<(k+1)2^{-n}\}$, an event only in $\mathcal F_{(k+1)2^{-n}}$: the rounded-down time anticipates. Rounding up is the bridge from discrete to continuous optional sampling.
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Stopping and optional times) and Self-check 2; KS 1.2

Q: Let $X,Y$ be right-continuous processes on $[0,\infty)$ with $\mathbb P(X_t=Y_t)=1$ for every $t$ (modifications). Which argument proves $\mathbb P(X_t=Y_t\ \forall t)=1$?
- $\{X_t=Y_t\ \forall t\}=\bigcap_{t\ge0}\{X_t=Y_t\}$ is an intersection of probability-one events, hence has probability one
- Fubini gives $\mathbb E\int_0^\infty\mathbf 1_{\{X_t\ne Y_t\}}dt=0$, so $X_t=Y_t$ for all $t$ outside a Lebesgue-null set, a.s.
- $\Omega_0=\bigcap_{q\in\mathbb Q_+}\{X_q=Y_q\}$ has probability one; on $\Omega_0$, right-continuity gives $X_t=Y_t$ for all $t$
- The usual conditions put the null sets in $\mathcal F_0$, so the exceptional sets $\{X_t\ne Y_t\}$ can be merged into one
<!-- YW5zOjI= -->
> A countable intersection of probability-one events has probability one; right-continuity then extends equality from the rationals to all $t$ pathwise. Over uncountably many $t$ the exceptional sets can cover $\Omega$ (take $Y_t=\mathbf 1_{\{t=U\}}$ for uniform $U$ and $X=0$: modifications, not indistinguishable). Fubini only gives equality for a.e. $t$; completeness of $\mathcal F_0$ does not merge uncountably many null sets.
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Processes and versions) and Self-check 1

## optional-sampling

Q: Let $B$ be a Brownian motion from $0$, $a<0<b$, $T_x=\inf\{t:B_t=x\}$ and $T=T_a\wedge T_b$. Which value of $\mathbb P(T_a<T_b)$ and which justification are correct?
- $\frac{b}{b-a}$, from $0=a\,p+b\,(1-p)$ with $p=\mathbb P(T_a<T_b)$, the stopped process $|B_{t\wedge T}|\le b\vee|a|$ being UI
- $\frac{-a}{b-a}$, from $0=a\,p+b\,(1-p)$ with $p=\mathbb P(T_a<T_b)$, the stopped process $|B_{t\wedge T}|\le b\vee|a|$ being UI
- $\frac{b^2}{a^2+b^2}$, from the martingale $B_t^2-t$ stopped at $T$, the stopped process being bounded by $a^2+b^2$
- $\frac12$, by the symmetry $B\overset d=-B$, the stopped process $|B_{t\wedge T}|\le b\vee|a|$ being UI and $T<\infty$ a.s.
<!-- YW5zOjA= -->
> $B^T$ is a bounded, hence UI, martingale and $T<\infty$ a.s., so $0=\mathbb EB_T=a\,p+b(1-p)$, giving $p=b/(b-a)$: the nearer barrier is more likely. $-a/(b-a)$ is $\mathbb P(T_b<T_a)$, a solving slip. $B_t^2-t$ is not bounded on $[0,T]$ and yields $\mathbb ET=-ab$, not $p$; symmetry holds only when $a=-b$.
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Optional sampling); deck class 03, Worked example 2 (Le Gall §3.4)

Q: Let $B$ be a Brownian motion from $0$, $a>0$, $T_a=\inf\{t:B_t=a\}$, $\lambda>0$, and $N^\theta_t=\exp(\theta B_t-\theta^2t/2)$. Which value of $\mathbb Ee^{-\lambda T_a}$ does optional stopping give, with which $\theta$?
- $e^{a\sqrt{2\lambda}}$, with $\theta=-\sqrt{2\lambda}$, since $N^\theta$ is a martingale for every real $\theta$
- $e^{-a\sqrt{\lambda}}$, with $\theta=\sqrt{\lambda}$, since $0<N^\theta_{t\wedge T_a}\le e^{\theta a}$ makes the stopped process UI
- $e^{-\lambda a^2}$, since $\mathbb ET_a=a^2$ and the exponential of a martingale time is computed at its mean
- $e^{-a\sqrt{2\lambda}}$, with $\theta=\sqrt{2\lambda}$, since $0<N^\theta_{t\wedge T_a}\le e^{\theta a}$ makes the stopped process UI
<!-- YW5zOjM= -->
> For $\theta>0$ the stopped martingale is bounded by $e^{\theta a}$, so $1=e^{\theta a}\mathbb Ee^{-\theta^2T_a/2}$; set $\theta^2/2=\lambda$. With $\theta<0$ the stopped process is not UI and the same computation gives a "Laplace transform" larger than $1$ — Le Gall's absurd result. $\theta=\sqrt\lambda$ forgets the $\frac12$ in $\theta^2/2$; $\mathbb ET_a=\infty$, and $\mathbb Ee^{-\lambda T}\ne e^{-\lambda\mathbb ET}$.
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Optional sampling) and Common pitfalls; deck class 03, Worked example 5 (Le Gall §3.4 (c))

Q: Let $M$ be a continuous martingale with $M_0=x>0$, $M_t\ge0$ and $M_t\to0$ a.s., and fix $y>x$ with $T_y=\inf\{t:M_t=y\}$. What is $\mathbb P(\sup_{t\ge0}M_t\ge y)$, and how is it derived?
- $1-x/y$, by optional stopping of $M$ itself at $T_y$, using $\mathbb EM_{T_y}=x$ on $\{T_y<\infty\}$
- $x/y$, by stopping the bounded martingale $M^{T_y}$ at $\infty$: $x=y\,\mathbb P(T_y<\infty)$
- $(x/y)^2$, by Doob's $L^2$ inequality applied to the stopped martingale $M^{T_y}$ with $\|M^{T_y}_\infty\|_2\le y$
- $1$, because $M$ is not UI, so $\mathbb E\sup_tM_t=\infty$ and the supremum exceeds every level a.s.
<!-- YW5zOjE= -->
> $0\le M^{T_y}\le y$, so $M^{T_y}$ is UI with limit $y$ on $\{T_y<\infty\}$ and $\lim M_t=0$ on $\{T_y=\infty\}$; optional stopping at $\infty$ gives $x=y\,\mathbb P(T_y<\infty)$, and continuity gives $\{T_y<\infty\}=\{\sup M\ge y\}$. $M$ itself is not UI ($\mathbb EM_\infty=0\ne x$), which is why one stops it first. An infinite mean of $\sup M$ (density $x/y^2$) does not make $\sup M$ infinite.
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Optional sampling); deck class 03, Worked example 3 (Le Gall Ex. 3.26)

Q: Let $N$ be a Poisson process with rate $\lambda>0$, $T>0$, and $\tau=\inf\{t:N_t=1\}\wedge T$. Using optional stopping for $M_t=N_t-\lambda t$, what is $\mathbb E\tau$?
- $1/\lambda$, since the first jump time is exponential with rate $\lambda$ and $\mathbb E[N_\tau-\lambda\tau]=0$
- $1-e^{-\lambda T}$, since $\mathbb EN_\tau=\mathbb P(\text{first jump}\le T)$ and $\mathbb E[N_\tau-\lambda\tau]=0$
- $(1-e^{-\lambda T})/\lambda$, since $\tau\le T$ gives $\lambda\mathbb E\tau=\mathbb EN_\tau=1-e^{-\lambda T}$
- $Te^{-\lambda T}$, since $\tau=T$ exactly on the event of no jump, which has probability $e^{-\lambda T}$
<!-- YW5zOjI= -->
> $\tau$ is a bounded stopping time, so $\mathbb EM_\tau=0$, i.e. $\mathbb EN_\tau=\lambda\mathbb E\tau$; and $N_\tau=\mathbf 1_{\{\text{first jump}\le T\}}$. Check: $\mathbb E\tau=\int_0^T\mathbb P(\tau>u)du=\int_0^Te^{-\lambda u}du$. $1/\lambda$ ignores the cap at $T$; $1-e^{-\lambda T}$ forgets to divide by $\lambda$; $Te^{-\lambda T}$ is only the contribution of $\{\tau=T\}$.
> Ref: rules/03_continuous-time-martingales.md, Self-check 7; deck class 03, In-class exercise 3

## compensators

Q: Let $N$ be a Poisson process with rate $\lambda>0$ and $M_t=N_t-\lambda t$. Using $\mathbb E[M_t^2\mid\mathcal F_s]=M_s^2+\operatorname{Var}(N_t-N_s)$ and the jumps of $M$, what are $\langle M\rangle_t$ and $[M]_t$?
- $\langle M\rangle_t=\lambda t$ and $[M]_t=N_t$: the predictable compensator is deterministic, the bracket counts jumps
- $\langle M\rangle_t=N_t$ and $[M]_t=\lambda t$: the predictable compensator counts jumps, the bracket is deterministic
- $\langle M\rangle_t=\lambda t$ and $[M]_t=\lambda t$: the two brackets coincide because $M^2-\lambda t$ is a martingale
- $\langle M\rangle_t=N_t$ and $[M]_t=N_t$: the two brackets coincide because $M^2-N_t$ is a martingale
<!-- YW5zOjA= -->
> $\mathbb E[M_t^2\mid\mathcal F_s]=M_s^2+\lambda(t-s)$, so $M^2-\lambda t$ is a martingale and $\lambda t$ is continuous, hence natural: $\langle M\rangle=\lambda t$ by Doob–Meyer uniqueness. $[M]_t=\sum_{s\le t}(\Delta M_s)^2=N_t$, and $M^2-N$ is also a martingale — but $N$ is not predictable, so it is not the compensator. With jumps the two brackets differ; both have mean $\lambda t$.
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Compensators — the Poisson example); deck class 03, Worked example 1 (KS Problem 1.3.4)

Q: Let $N$ be a Poisson process with rate $\lambda>0$. Using $\mathbb E[N_{t+h}^2-N_t^2\mid\mathcal F_t]=2N_t\lambda h+\lambda h+\lambda^2h^2$, what is the Doob–Meyer compensator $A$ of $N_t^2$?
- $A_t=\lambda^2t^2+\lambda t$, the deterministic function that matches $\mathbb EN_t^2$ for every $t\ge0$
- $A_t=\int_0^t2\lambda N_{s-}\,ds$, the rate of the cross term $2N_t\Delta$ in the expansion of the square
- $A_t=\lambda t$, the compensator of $N$ itself, since $N_t^2$ and $N_t$ jump at the same times with the same intensity
- $A_t=\int_0^t\lambda(2N_{s-}+1)\,ds$, a continuous adapted increasing process, hence natural
<!-- YW5zOjM= -->
> Dividing by $h$ and letting $h\downarrow0$ gives the rate $\lambda(2N_t+1)$; $A$ is continuous (so natural/predictable) and $N^2-A$ is a martingale; check $\mathbb EA_t=\lambda^2t^2+\lambda t=\mathbb EN_t^2$. Matching the mean is necessary but not sufficient: $N^2-(\lambda^2t^2+\lambda t)$ has constant mean yet is not a martingale. Dropping the $+\lambda h$ term forgets the variance of the increment.
> Ref: rules/03_continuous-time-martingales.md, Self-check 4; deck class 03, In-class exercise 6

Q: Let $W$ be a standard Brownian motion with filtration $(\mathcal F_t)$. Using $\mathbb E[e^{W_{t+h}}-e^{W_t}\mid\mathcal F_t]=e^{W_t}(e^{h/2}-1)$, what is the Doob–Meyer compensator $A$ of the submartingale $e^{W_t}$?
- $A_t=e^{t/2}-1$, the deterministic increase of $\mathbb Ee^{W_t}$, which is continuous and hence natural
- $A_t=\frac12\int_0^te^{W_s}\,ds$, from the rate $\lim_{h\downarrow0}e^{W_t}(e^{h/2}-1)/h=\frac12e^{W_t}$
- $A_t=\int_0^te^{W_s}\,ds$, from the rate $\lim_{h\downarrow0}e^{W_t}(e^{h/2}-1)/h=e^{W_t}$ of the increment
- $A_t=e^{W_t}(e^{t/2}-1)$, the conditional increase over $[0,t]$ evaluated at the current state $W_t$
<!-- YW5zOjE= -->
> The conditional drift rate is $e^{W_t}\cdot\frac{d}{dh}e^{h/2}|_{h=0}=\frac12e^{W_t}$, so $A_t=\frac12\int_0^te^{W_s}ds$, continuous and increasing — the same term Itô's formula will produce as $\frac12f''(W)\,d\langle W\rangle$. Dropping the $\frac12$ is the derivative slip; $e^{t/2}-1$ matches the mean only; $e^{W_t}(e^{t/2}-1)$ is not increasing and not the integrated rate.
> Ref: rules/03_continuous-time-martingales.md, Key concepts (Class D and Doob–Meyer) and Self-check 4

Q: Let $M^n\in\mathcal M_2^c$ (continuous square-integrable martingales, $M^n_0=0$) converge to $M\in\mathcal M_2$ in the metric $\sum_k2^{-k}(\|M_k\|_{L^2}\wedge1)$. Which step shows that $M$ has continuous paths?
- For each $t$, $M^n_t\to M_t$ in $L^2$, and an $L^2$ limit of continuous random variables is a continuous random variable
- Kolmogorov–Čentsov applies, since $\mathbb E|M_t-M_s|^2=\mathbb E|M_t^2-M_s^2|$ is uniformly controlled in $n$ by $|t-s|$
- Fatou gives $\mathbb E\sup_{t\le T}|M_t|^2\le\liminf_n\mathbb E\sup_{t\le T}|M^n_t|^2<\infty$, so $M$ is bounded and hence continuous
- Doob's $L^2$ inequality: $\mathbb E\sup_{t\le T}|M^n_t-M_t|^2\le4\mathbb E|M^n_T-M_T|^2\to0$, so a subsequence converges uniformly
<!-- YW5zOjM= -->
> Doob's inequality upgrades $L^2$ convergence at the endpoint to $L^2$ convergence of the supremum on $[0,T]$; a subsequence then converges uniformly a.s., and uniform limits of continuous functions are continuous, so $\mathcal M_2^c$ is closed. Pointwise $L^2$ convergence says nothing about paths; Kolmogorov–Čentsov needs a moment bound of order $|t-s|^{1+\beta}$, which no martingale assumption gives; boundedness does not imply continuity.
> Ref: rules/03_continuous-time-martingales.md, Key concepts ($\mathcal M_2$ and $\mathcal M_2^c$) and Self-check 6; KS Prop. 1.5.23
