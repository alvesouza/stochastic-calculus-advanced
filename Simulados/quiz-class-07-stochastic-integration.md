---
quiz: "Class 07 — Stochastic Integration: derivations"
tags:
  isometry: "Itô isometry, L2 and localisation"
  characterisation: "Bracket characterisation and Wiener integrals"
  riemann-sums: "Riemann sums and evaluation points"
  stratonovich: "Stratonovich integral and conversion"
---

## isometry

Q: Let $M\in\mathbb H^2$ and $H=\sum_iH_{(i)}\mathbf 1_{(t_i,t_{i+1}]}$ with $H_{(i)}$ bounded and $\mathcal F_{t_i}$-measurable, $\Delta M_i=M_{t_{i+1}}-M_{t_i}$ and $\Delta\langle M\rangle_i=\langle M\rangle_{t_{i+1}}-\langle M\rangle_{t_i}$. Which derivation of $\mathbb E[(\sum_iH_{(i)}\Delta M_i)^2]=\mathbb E\sum_iH_{(i)}^2\Delta\langle M\rangle_i$ is correct?
- For $i<j$, $H_{(i)}H_{(j)}\Delta M_i\in\mathcal F_{t_j}$ and $\mathbb E[\Delta M_j\mid\mathcal F_{t_j}]=0$; on the diagonal $(\Delta M_i)^2-\Delta\langle M\rangle_i$ has mean $0$ given $\mathcal F_{t_i}$
- For $i<j$, the increments $\Delta M_i$ and $\Delta M_j$ are independent with mean zero; on the diagonal $(\Delta M_i)^2-\Delta\langle M\rangle_i$ has mean $0$ given $\mathcal F_{t_i}$
- For $i<j$, $H_{(i)}H_{(j)}\Delta M_i\in\mathcal F_{t_j}$ and $\mathbb E[\Delta M_j\mid\mathcal F_{t_j}]=0$; on the diagonal $(\Delta M_i)^2-(t_{i+1}-t_i)$ has mean $0$ given $\mathcal F_{t_i}$ for every $M\in\mathbb H^2$
- For $i<j$, the cross terms vanish because every single $H_{(i)}$ is bounded; on the diagonal $(\Delta M_i)^2-\Delta\langle M\rangle_i$ has mean $0$ given $\mathcal F_{t_i}$
<!-- YW5zOjA= -->
> The $\mathcal F_{t_i}$-measurability of $H_{(i)}$ is used twice: it puts $H_{(i)}H_{(j)}\Delta M_i$ in $\mathcal F_{t_j}$ so the cross term is killed by conditioning, and it lets $H_{(i)}^2$ come out of $\mathbb E[\cdot\mid\mathcal F_{t_i}]$ on the diagonal, where $M^2-\langle M\rangle$ being a martingale gives $\mathbb E[(\Delta M_i)^2\mid\mathcal F_{t_i}]=\mathbb E[\Delta\langle M\rangle_i\mid\mathcal F_{t_i}]$. Independent increments hold for Brownian motion, not for a general $M$; $t_{i+1}-t_i$ replaces $d\langle M\rangle$ by $dt$, true only when $\langle M\rangle_t=t$.
> Ref: rules/07_stochastic-integration.md, Key concepts (Elementary integrands) and Self-check question 1; Le Gall (LG) Thm. 5.4 (deck: "Proof, step 1: the elementary integral is an isometry")

Q: Let $W$ be a standard Brownian motion and $I=\int_0^1W_s\,dW_s$. Which computation of $\mathbb E[I^2]$ is correct?
- Isometry: $\mathbb E\int_0^1W_s^2\,ds=\int_0^1s^2\,ds=\tfrac13$; closed form $I=\tfrac12W_1^2$ gives $\tfrac14\mathbb E W_1^4=\tfrac34$
- Closed form $I=\tfrac12(W_1^2-1)$ gives $\tfrac14\mathbb E W_1^4=\tfrac34$, the additive constant $-1$ not affecting second moments
- Isometry: $\mathbb E\int_0^1W_s^2\,ds=\int_0^1s\,ds=\tfrac12$; closed form $I=\tfrac12(W_1^2-1)$ gives $\tfrac14\mathrm{Var}(W_1^2)=\tfrac12$
- Isometry: $\mathbb E\int_0^1W_s^2\,ds=\int_0^1s\,ds=\tfrac12$; closed form $I=\tfrac12(W_1^2+1)$ gives $\tfrac14\mathbb E(W_1^2+1)^2=\tfrac32$
<!-- YW5zOjI= -->
> $\mathbb E W_s^2=s$, so the isometry gives $\tfrac12$. The left-point closed form is $\tfrac12(W_1^2-1)$ (the $-\tfrac12$ is the quadratic variation correction), whose second moment is $\tfrac14\mathbb E(W_1^2-1)^2=\tfrac14\mathrm{Var}(W_1^2)=\tfrac14\cdot2$. A constant does change a second moment (only a variance ignores it), and $\tfrac12(W_1^2+1)$ is the right-point limit, not the Itô integral; the two routes must agree, and only the correct pair does.
> Ref: rules/07_stochastic-integration.md, Key concepts (Endpoints matter) (deck: in-class exercise 1)

Q: Let $W$ be a standard Brownian motion, $T$ a stopping time with $\mathbb E T<\infty$, and $H=\mathbf 1_{[0,T]}$. Which derivation of the Wald identities, and of their consequence for $\tau_b=\inf\{t:W_t=b\}$ with $b\ne0$, is correct?
- $W^T=H\cdot W$ is a martingale for any a.s. finite $T$, so $\mathbb E W_T=0$ and $\mathbb E W_T^2=\mathbb E T$; hence $\mathbb E\tau_b=b^2$
- $\|H\|_{L^2(W)}^2=\mathbb E T$, and optional stopping at the unbounded $T$ gives $\mathbb E W_T^2=(\mathbb E T)^2$; hence $\mathbb E\tau_b=|b|$
- $\|H\|_{L^2(W)}^2=\mathbb E T<\infty$, so $W^T=H\cdot W\in\mathbb H^2$: $\mathbb E W_T=0$, $\mathbb E W_T^2=\mathbb E T$; hence $\mathbb E\tau_b<\infty$
- $\|H\|_{L^2(W)}^2=\mathbb E T<\infty$, so $W^T=H\cdot W\in\mathbb H^2$: $\mathbb E W_T=0$, $\mathbb E W_T^2=\mathbb E T$; hence $\mathbb E\tau_b=\infty$
<!-- YW5zOjM= -->
> $H$ is left-continuous and adapted, hence progressive, with $\mathbb E\int_0^\infty H^2ds=\mathbb E T$: the hypothesis $\mathbb E T<\infty$ is exactly $H\in L^2(W)$. Then $H\cdot W=W^T$ is an $\mathbb H^2$ martingale closed by $W_T$, giving $\mathbb E W_T=0$ and, by the isometry, $\mathbb E W_T^2=\mathbb E T$. If $\mathbb E\tau_b$ were finite, $\mathbb E W_{\tau_b}=b\ne0$ would contradict the first identity, so $\mathbb E\tau_b=\infty$. Without $\mathbb E T<\infty$ the identities fail, which is the point of the first option's error.
> Ref: rules/07_stochastic-integration.md, Key concepts (Spaces, Elementary integrands); Karatzas–Shreve (KS) 3.2 (deck: worked example 2)
> Similar: Karatzas–Shreve Problem 3.2.12 and Exercise 3.2.13 (deck: worked example 2)

Q: Let $W$ be a standard Brownian motion and $H_s=e^{W_s^2}$ on $[0,1]$. Using $\mathbb E e^{cW_s^2}=(1-2cs)^{-1/2}$ for $2cs<1$ (and $+\infty$ otherwise), what can be said of $\int_0^1H\,dW$?
- $\mathbb E H_s^2=\infty$ for $s\ge\tfrac14$, so $H\in L^2_{\rm loc}(W)\setminus L^2(W)$: a local martingale, with no guaranteed isometry or zero mean
- $\mathbb E H_s^2=\infty$ for $s\ge\tfrac12$, so $H\in L^2_{\rm loc}(W)\setminus L^2(W)$: a local martingale, with no guaranteed isometry or zero mean
- $\mathbb E H_s^2=\infty$ for $s\ge\tfrac14$, so the integral is undefined on $[0,1]$, because $L^2(W)$ is the domain of the Itô integral
- $\mathbb E H_s^2<\infty$ for all $s\le1$ because $\int_0^1H_s^2ds<\infty$ a.s., so the isometry holds and the integral has mean $0$
<!-- YW5zOjA= -->
> $H_s^2=e^{2W_s^2}$, so $c=2$ and finiteness needs $4s<1$: $\mathbb E H_s^2=\infty$ for $s\ge\tfrac14$ (the $\tfrac12$ threshold uses $c=1$, the moment of $H$ rather than $H^2$). Paths are continuous, so $\int_0^1H_s^2ds<\infty$ a.s. and $H\in L^2_{\rm loc}(W)$: the integral exists by localisation as a continuous local martingale. What is lost is $\mathbb E\int_0^1H^2ds<\infty$, the condition for the isometry and $\mathbb E\int H\,dW=0$.
> Ref: rules/07_stochastic-integration.md, Key concepts (Localisation) and Common pitfalls (deck: "Pitfall 3: moments after localisation")

Q: Let $W$ be a standard Brownian motion and $T=\inf\{t:|W_t|=1\}$, with $\mathbb E T=1$ and $\mathbb E T^2=\tfrac53$. Using $\int_0^TW\,dW=\tfrac12(W_T^2-T)$ and the isometry for $W\mathbf 1_{[0,T]}\in L^2(W)$, what is $\mathbb E\int_0^TW_s^2\,ds$?
- $\tfrac14\mathbb E T^2=\tfrac5{12}$, from $\int_0^TW\,dW=-\tfrac12T$ after dropping the $W_T^2$ term
- $\tfrac12\mathrm{Var}\,T=\tfrac13$, from $\mathbb E[(\tfrac12(1-T))^2]$ with the $\tfrac12$ left unsquared
- $\tfrac14\mathbb E(1+T)^2=\tfrac76$, from $\tfrac12(W_T^2+T)$ after a sign error in the bracket term
- $\tfrac14\mathrm{Var}\,T=\tfrac16$, from $\mathbb E[(\tfrac12(1-T))^2]$ with $W_T^2=1$
<!-- YW5zOjM= -->
> $|W|\le1$ on $[0,T]$ and $\mathbb E T<\infty$, so $W\mathbf 1_{[0,T]}\in L^2(W)$ and the isometry applies: $\mathbb E\int_0^TW^2ds=\mathbb E[(\int_0^TW\,dW)^2]$. At exit $W_T^2=1$, so the integral is $\tfrac12(1-T)$ and its second moment is $\tfrac14\mathbb E(1-T)^2=\tfrac14(1-2+\tfrac53)=\tfrac16$, which equals $\tfrac14\mathrm{Var}\,T$ because $\mathbb E T=1$. Each distractor keeps the right isometry but mishandles one term of the closed form.
> Ref: rules/07_stochastic-integration.md, Key concepts (Elementary integrands, Localisation) (deck: in-class exercise 2)

## characterisation

Q: Let $W$ be a standard Brownian motion and $Y_t=\int_0^te^{s}\,dW_s$. Which pair gives $\int_0^te^{-s}\,dY_s$ and $\langle Y\rangle_t$?
- $\int_0^te^{-s}e^{s}\,dW_s=W_t$ by associativity, and $\langle Y\rangle_t=\int_0^te^{2s}ds=\tfrac12(e^{2t}-1)$
- $\int_0^te^{-s}e^{s}\,dW_s=W_t$ by associativity, and $\langle Y\rangle_t=\int_0^te^{s}ds=e^{t}-1$, linear in the integrand
- $e^{-t}Y_t$ by pulling the integrand out, and $\langle Y\rangle_t=\int_0^te^{2s}ds=\tfrac12(e^{2t}-1)$
- $\int_0^te^{-2s}\,dW_s$ by associativity, and $\langle Y\rangle_t=\bigl(\int_0^te^{s}ds\bigr)^2=(e^{t}-1)^2$
<!-- YW5zOjA= -->
> Associativity $K\cdot(H\cdot M)=(KH)\cdot M$ gives $\int e^{-s}e^{s}dW_s=W_t$, and $\langle H\cdot M\rangle=H^2\cdot\langle M\rangle$ gives $\int_0^te^{2s}ds$. Both follow in one line from the characterisation $\langle H\cdot M,N\rangle=H\cdot\langle M,N\rangle$. A random-free integrand still cannot be pulled out of a stochastic integral when it varies in time ($e^{-t}Y_t$ is a different process, as integration by parts shows), and the bracket is quadratic, not linear, in the integrand.
> Ref: rules/07_stochastic-integration.md, Key concepts (Characterisation); Le Gall (LG) Prop. 5.5 (deck: in-class exercise 3)

Q: Let $B$ be a standard Brownian motion, $I=\int_0^1s\,dB_s$ and $J=\int_0^1B_s\,ds$. Using integration by parts $B_1=\int_0^1s\,dB_s+\int_0^1B_s\,ds$ and the polarised isometry, what is $(\mathrm{Var}\,I,\ \mathrm{Var}\,J,\ \mathrm{Cov}(I,J))$?
- $(\tfrac13,\tfrac13,-\tfrac16)$, using $J=I-B_1$ and $\mathrm{Cov}(I,B_1)=\tfrac12$
- $(\tfrac12,\tfrac12,0)$, using $\mathrm{Var}\,I=\int_0^1s\,ds$ and $J=B_1-I$
- $(\tfrac13,\tfrac13,\tfrac16)$, using $J=B_1-I$ and $\mathrm{Cov}(I,B_1)=\tfrac12$
- $(\tfrac13,\tfrac23,0)$, using $J=B_1-I$ and $\mathrm{Cov}(I,B_1)=\tfrac13$
<!-- YW5zOjI= -->
> Wiener integral: $\mathrm{Var}\,I=\int_0^1s^2ds=\tfrac13$ (the integrand is squared). Polarised isometry: $\mathrm{Cov}(I,B_1)=\mathbb E[\int s\,dB\int1\,dB]=\int_0^1s\,ds=\tfrac12$. With $J=B_1-I$: $\mathrm{Var}\,J=1-2\cdot\tfrac12+\tfrac13=\tfrac13$ and $\mathrm{Cov}(I,J)=\tfrac12-\tfrac13=\tfrac16$. Each distractor follows consistently from one wrong step: a sign in the integration by parts, an unsquared integrand, or $s^2$ in place of $s$ in the covariance.
> Ref: rules/07_stochastic-integration.md, Key concepts (Wiener integral as special case) (deck: worked example 5)

## riemann-sums

Q: Let $W$ be a standard Brownian motion, $\theta\in[0,1]$, $\{t_i\}$ a partition of $[0,t]$ with $\delta_i=t_{i+1}-t_i$ and $\Delta_i=W_{t_{i+1}}-W_{t_i}$, and $S_\theta=\sum_i[(1-\theta)W_{t_i}+\theta W_{t_{i+1}}]\Delta_i$. Using $W_{t_{i+1}}^2-W_{t_i}^2=2W_{t_i}\Delta_i+\Delta_i^2$, what are the $L^2$ limit of $S_\theta$ and its exact $L^2$ error?
- limit $\tfrac12W_t^2-(\theta-\tfrac12)t$; error $|\theta-\tfrac12|\bigl(2\sum_i\delta_i^2\bigr)^{1/2}$
- limit $\tfrac12W_t^2+(\theta-\tfrac12)t$; error $|\theta-\tfrac12|\bigl(2\sum_i\delta_i^2\bigr)^{1/2}$
- limit $\tfrac12W_t^2+(\theta-\tfrac12)t$; error $(\theta-\tfrac12)^2\bigl(2\sum_i\delta_i^2\bigr)^{1/2}$
- limit $\tfrac12W_t^2+\theta t$; error $\theta\bigl(2\sum_i\delta_i^2\bigr)^{1/2}$, which vanishes only at $\theta=0$
<!-- YW5zOjE= -->
> Telescoping gives $S_0=\tfrac12W_t^2-\tfrac12\sum\Delta_i^2$ and $S_\theta=S_0+\theta\sum\Delta_i^2=\tfrac12W_t^2+(\theta-\tfrac12)\sum\Delta_i^2$. So $S_\theta-[\tfrac12W_t^2+(\theta-\tfrac12)t]=(\theta-\tfrac12)(\sum\Delta_i^2-t)$, whose $L^2$ norm is $|\theta-\tfrac12|\sqrt{2\sum\delta_i^2}$; $(\theta-\tfrac12)^2$ is the squared error, not the error. On a uniform grid of $[0,1]$ with $\theta\in\{0,1\}$ this is $1/\sqrt{2n}$, and at $\theta=\tfrac12$ the sum equals $\tfrac12W_t^2$ exactly for every partition.
> Ref: rules/07_stochastic-integration.md, Key concepts (Endpoints matter); Karatzas–Shreve (KS) 3.2 (deck: worked example 1)
> Similar: Karatzas–Shreve Problem 3.2.29 (deck: worked example 1)

Q: Let $B$ be a Brownian motion with $B_0=0$ and $H$ an adapted process with continuous paths. Splitting $\int_0^tH\,dB=H_0B_t+R_t$ with $R_t=\int_0^t(H_s-H_0)\,dB_s$, what happens to $\frac1{B_t}\int_0^tH_s\,dB_s$ as $t\downarrow0$, and why?
- It converges to $H_0$ in $L^1$, since after localisation $\mathbb E|R_t|\le\delta\sqrt t$ and $\mathbb E[\sqrt t/|B_t|]$ stays bounded
- It converges to $H_0$ in probability: after localisation $\mathbb E R_t^2\le\delta^2t$, while $|B_t|$ is of exact order $\sqrt t$
- It converges to $0$ in probability, since $\int_0^tH\,dB=O_P(\sqrt t)$ and $1/B_t$ is integrable in $\omega$ for all small $t>0$
- It converges to $H_0$ almost surely, since $R_t/B_t\to0$ pathwise for every $\omega$ by the continuity of $H$ at time $0$
<!-- YW5zOjE= -->
> Stop at $\tau_\delta=\inf\{s:|H_s-H_0|\ge\delta\}>0$; the isometry gives $\mathbb E R_t'^2\le\delta^2t$, so $R_t=O_P(\delta\sqrt t)$, while $\mathbb P(|B_t|<c\sqrt t)\le2c/\sqrt{2\pi}$. Choosing $c$ then $\delta$ small makes $R_t/B_t$ small in probability, and the ratio tends to $H_0$. $\mathbb E[1/|B_t|]=\infty$ (the density of $B_t$ is positive at $0$), so no $L^1$ statement is available, and the integral has no pathwise meaning that would give a.s. convergence for free.
> Ref: rules/07_stochastic-integration.md, Key concepts (Stochastic dominated convergence, Riemann sums) (deck: worked example 3)
> Similar: Le Gall Exercise 5.25 (deck: worked example 3)

## stratonovich

Q: Let $W$ be a standard Brownian motion. Using $\int_0^tY\circ dX=\int_0^tY\,dX+\tfrac12\langle Y,X\rangle_t$, which Itô form of $\int_0^tW_s^2\circ dW_s$ and which expectation are correct?
- $\int_0^tW_s^2\,dW_s+\tfrac12t$, with expectation $\tfrac12t$, since $\langle W^2,W\rangle_t=t$
- $\int_0^tW_s^2\,dW_s+\tfrac12\int_0^tW_s\,ds$, with expectation $0$, since $d\langle W^2,W\rangle=W\,ds$
- $\int_0^tW_s^2\,dW_s+\int_0^tW_s^2\,ds$, with expectation $\tfrac12t^2$, since $d\langle W^2,W\rangle=2W^2ds$
- $\int_0^tW_s^2\,dW_s+\int_0^tW_s\,ds$, with expectation $0$, since $d\langle W^2,W\rangle=2W\,ds$
<!-- YW5zOjM= -->
> Itô gives $d(W^2)=2W\,dW+dt$, so $d\langle W^2,W\rangle=2W\,d\langle W\rangle=2W\,ds$ and the correction is $\tfrac12\int2W\,ds=\int_0^tW_s\,ds$. Its mean is $0$, and $\int_0^tW^2dW$ has mean $0$ because $\mathbb E\int_0^tW^4ds<\infty$. Consistently, the Stratonovich chain rule gives $\int_0^tW^2\circ dW=\tfrac13W_t^3$, whose mean is $0$. The distractors misread the bracket of $W^2$ with $W$: dropping the $2$, treating it as $t$, or squaring $W$.
> Ref: rules/07_stochastic-integration.md, Key concepts (Stratonovich integral) and Self-check question 6 (deck: "The Stratonovich integral")
