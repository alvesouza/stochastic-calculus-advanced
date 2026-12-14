---
quiz: "Class 04 — Gaussian processes and constructions of Brownian motion: derivations"
tags:
  foundations: "Foundations: white noise, Gaussian projection and the Kolmogorov–Čentsov hypothesis"
  gaussian: "Gaussian processes, bridge and invariances"
  kc-continuity: "Kolmogorov–Čentsov and continuous modifications"
  levy-ciesielski: "Lévy–Ciesielski (Schauder) construction"
  donsker: "Donsker's invariance principle and reflection"
---

## foundations

Q: Let $G$ be Gaussian white noise on $L^2([0,1],dt)$, $B_t=G(\mathbf 1_{[0,t]})$, and $f\in L^2[0,1]$. Using the isometry $\mathbb E[G(f)G(g)]=\langle f,g\rangle$ and projection in the Gaussian space, what are $\operatorname{Var}G(f)$ and $\mathbb E[G(f)\mid B_1]$?
- $\operatorname{Var}G(f)=\bigl(\int_0^1f\bigr)^2$ and $\mathbb E[G(f)\mid B_1]=\bigl(\int_0^1f\bigr)B_1$
- $\operatorname{Var}G(f)=\int_0^1f^2$ and $\mathbb E[G(f)\mid B_1]=\bigl(\int_0^1f\bigr)B_1$
- $\operatorname{Var}G(f)=\int_0^1f^2$ and $\mathbb E[G(f)\mid B_1]=\bigl(\int_0^1f^2\bigr)B_1$
- $\operatorname{Var}G(f)=\int_0^1f^2$ and $\mathbb E[G(f)\mid B_1]=0$, by independence of increments
<!-- YW5zOjE= -->
> The isometry gives $\operatorname{Var}G(f)=\|f\|_2^2$. In a Gaussian space conditional expectation is orthogonal projection, so $\mathbb E[G(f)\mid B_1]=\frac{\mathbb E[G(f)B_1]}{\mathbb EB_1^2}B_1=\langle f,\mathbf 1_{[0,1]}\rangle B_1$. $(\int f)^2$ is the squared mean of $f$, not its norm; $G(f)$ and $B_1$ are correlated whenever $\int f\ne0$. This is the Wiener integral that Unit 07 generalises.
> Ref: rules/04_brownian-constructions.md, Key concepts (Gaussian white noise; Gaussian vectors); LG 1.3–1.4; deck: “Gaussian white noise (LG §1.4)”, “Pre-Brownian motion (LG §2.1)”, “Conditioning in a Gaussian space is projection (LG Cor. 1.10)”

Q: Let $N$ be a Poisson process with rate $\lambda>0$ and $h=|t-s|$ small. What does Kolmogorov–Čentsov give for $N$, and why?
- Nothing: $\mathbb E|N_t-N_s|^\alpha=\lambda h+O(h^2)$ for every $\alpha>0$, so $\beta=0$; indeed $N$ has no continuous modification
- A continuous modification: with $\alpha=2$, $\mathbb E|N_t-N_s|^2=\lambda h+\lambda^2h^2$, so $\beta=1$ and $\gamma<\frac12$
- A continuous modification: with $\alpha=1$, $\mathbb E|N_t-N_s|=\lambda h$ gives $\beta=0$, so $\gamma<0$, i.e. continuity without Hölder control
- Nothing at $\alpha=1$, but with $\alpha$ large the moment is of order $(\lambda h)^\alpha$, so $\beta=\alpha-1$ and $\gamma<1-\frac1\alpha$
<!-- YW5zOjA= -->
> For an integer-valued increment, $\mathbb E|N_t-N_s|^\alpha=\sum_kk^\alpha e^{-\lambda h}\frac{(\lambda h)^k}{k!}=\lambda h+O(h^2)$: the single-jump event of probability $\approx\lambda h$ dominates every moment, so $1+\beta=1$. The theorem needs $\beta>0$; here it says nothing, and $N$ jumps, so no continuous modification exists. The $\lambda^2h^2$ term is lower order, and the moment is not $(\lambda h)^\alpha$.
> Ref: rules/04_brownian-constructions.md, Common pitfalls; deck: “Pitfall 3: Kolmogorov–Čentsov with β=0”; KS 2.2

## gaussian

Q: Let $B$ be a standard Brownian motion and $0\le s<t<u$. Which is the conditional law of $B_t$ given $(B_s,B_u)$ — the rule used to refine a path at an intermediate time?
- $N\Bigl(\frac{(u-t)B_s+(t-s)B_u}{u-s},\ \frac{(t-s)(u-t)}{u-s}\Bigr)$
- $N\Bigl(\frac{(t-s)B_s+(u-t)B_u}{u-s},\ \frac{(t-s)(u-t)}{u-s}\Bigr)$
- $N\Bigl(\frac{(u-t)B_s+(t-s)B_u}{u-s},\ \frac{(t-s)(u-t)}{u}\Bigr)$
- $N\Bigl(\frac{(u-t)B_s+(t-s)B_u}{u-s},\ \frac{(t-s)(u-t)}{(u-s)^2}\Bigr)$
<!-- YW5zOjA= -->
> By the Markov property only $B_s$ matters from the past; given $B_s$, $(B_t-B_s,B_u-B_s)$ is a Gaussian vector and projecting gives mean $B_s+\frac{t-s}{u-s}(B_u-B_s)$ — the weight on $B_s$ is the distance from $t$ to $u$ — and variance $(t-s)-\frac{(t-s)^2}{u-s}=\frac{(t-s)(u-t)}{u-s}$. At the midpoint this is $\frac{u-s}4$, the $\sqrt{dt/2}$ of the code. Swapped weights, dividing by $u$, or by $(u-s)^2$ are the classic bridge-simulation slips.
> Ref: rules/04_brownian-constructions.md, Common pitfalls and Code patterns; deck: “Truncation = Brownian-bridge midpoint refinement”, “Pitfall 5: the bridge variance and the white-noise measure”; KS 2.3, (3.1)

Q: Let $B$ be a standard Brownian motion, $X_0=0$ and $X_t=tB_{1/t}$ for $t>0$. Which computation shows that $X$ has the covariance of Brownian motion on $(0,\infty)$?
- $\operatorname{Cov}(X_s,X_t)=st\,(s\wedge t)$, which equals $s\wedge t$ after the time change $t\mapsto1/t$
- $\operatorname{Cov}(X_s,X_t)=\frac1s\wedge\frac1t$, the covariance of $B$ evaluated at the inverted times
- $\operatorname{Cov}(X_s,X_t)=st/(s\wedge t)=s\vee t$, which is the Brownian covariance read backwards in time
- $\operatorname{Cov}(X_s,X_t)=st\,\bigl(\tfrac1s\wedge\tfrac1t\bigr)=st/(s\vee t)=s\wedge t$
<!-- YW5zOjM= -->
> $\operatorname{Cov}(sB_{1/s},tB_{1/t})=st\operatorname{Cov}(B_{1/s},B_{1/t})=st\,(\frac1s\wedge\frac1t)=\frac{st}{s\vee t}=s\wedge t$. Since $X$ is a centred Gaussian process, this identifies its finite-dimensional laws with those of BM on $(0,\infty)$; continuity at $0$ is a separate step. The other options drop the factor $st$ or invert the minimum.
> Ref: rules/04_brownian-constructions.md, Key concepts (Brownian motion) and Self-check 5; deck: “Invariances (LG Prop. 2.5) and the general recipe”; LG Ex. 2.25

## kc-continuity

Q: Kolmogorov–Čentsov: if $\mathbb E|X_t-X_s|^\alpha\le C|t-s|^{1+\beta}$, $X$ has a continuous modification that is $\gamma$-Hölder for every $\gamma<\beta/\alpha$. For Brownian motion, using $\mathbb E|B_t-B_s|^{2m}=c_m|t-s|^m$, which exponents result?
- $\alpha=2m$, $\beta=m$: every $\gamma<\frac m{2m}=\frac12$ already for $m=1$
- $\alpha=m$, $\beta=m-1$: every $\gamma<\frac{m-1}{m}$, which tends to $1$ as $m\to\infty$
- $\alpha=2m$, $\beta=m-1$: every $\gamma<\frac{m-1}{2m}$, increasing to $\frac12$
- $\alpha=2m$, $\beta=m-1$: every $\gamma<\frac{1}{2m}$, the best exponent coming from $m=1$
<!-- YW5zOjI= -->
> Matching $|t-s|^m=|t-s|^{1+\beta}$ gives $\beta=m-1$ and $\alpha=2m$, so $\gamma<\frac{m-1}{2m}\uparrow\frac12$: BM is $\gamma$-Hölder for every $\gamma<\frac12$ (and $m=1$ gives nothing, since $\beta=0$). Taking $\beta=m$ forgets the "$1+$"; taking $\alpha=m$ misreads the moment order; and $\frac1{2m}$ inverts the ratio.
> Ref: rules/04_brownian-constructions.md, Key concepts (Kolmogorov–Čentsov) and Self-check 2; KS 2.2; deck: “Corollary: Brownian motion exists and is γ-Hölder for γ<1/2”, “Worked example 2 (KS Problem 2.2.10)”

## levy-ciesielski

Q: Let $h_0\equiv1$ and $h_{n,k}$ form the Haar orthonormal basis of $L^2[0,1]$, and $s_{n,k}(t)=\int_0^th_{n,k}$ the Schauder functions (the constant $h_0$ integrates to $t$). Which step proves $st+\sum_{n,k}s_{n,k}(s)s_{n,k}(t)=s\wedge t$?
- The Schauder functions are orthonormal in $L^2[0,1]$, so the sum is the kernel of the identity evaluated at $(s,t)$
- Each $s_{n,k}$ is a tent of height $2^{-n/2-1}$, and summing the products of tents over a dyadic level gives $2^{-n}(s\wedge t)$
- The series converges uniformly, so it may be integrated term by term against $\mathbf 1_{[0,s]}$ and $\mathbf 1_{[0,t]}$
- $s_{n,k}(t)=\langle h_{n,k},\mathbf 1_{[0,t]}\rangle$, so Parseval gives $\langle\mathbf 1_{[0,s]},\mathbf 1_{[0,t]}\rangle=s\wedge t$
<!-- YW5zOjM= -->
> The Schauder function is the Haar coefficient (and $t=\langle h_0,\mathbf 1_{[0,t]}\rangle$ the coefficient on the constant) of the indicator $\mathbf 1_{[0,t]}$; Parseval in the orthonormal Haar basis turns the sum of products of coefficients into the inner product of the two indicators, which is $s\wedge t$. Haar functions are orthonormal, Schauder functions are not. Uniform convergence of the random series is a separate step, about paths, not covariance.
> Ref: rules/04_brownian-constructions.md, Key concepts (Lévy–Ciesielski construction) and Self-check 3; KS 2.3; deck: “The series: white noise in the Haar basis”, “The Haar system is an orthonormal basis of L²[0,1]”

Q: In the Lévy–Ciesielski series $B_t=\sum_{n,k}\xi_{n,k}s_{n,k}(t)$ with iid $\xi_{n,k}\sim N(0,1)$, level-$n$ tents of height $2^{-n/2-1}$ with disjoint supports, which bound on the level-$n$ term gives uniform a.s. convergence on $[0,1]$?
- $\sup_t|\sum_k\xi_{n,k}s_{n,k}(t)|\le2^{-n/2-1}\sum_k|\xi_{n,k}|$, of mean $2^{n/2-1}\sqrt{2/\pi}$, summable in $n$
- $\sup_t|\sum_k\xi_{n,k}s_{n,k}(t)|=2^{-n/2-1}\max_k|\xi_{n,k}|\le2^{-n/2-1}\sqrt{2(1+\epsilon)n\log2}$ eventually, summable
- $\sup_t|\sum_k\xi_{n,k}s_{n,k}(t)|=2^{-n/2-1}\max_k|\xi_{n,k}|$, with $\max_k|\xi_{n,k}|$ bounded in $n$ a.s., so the terms are summable
- $\sup_t|\sum_k\xi_{n,k}s_{n,k}(t)|=2^{-n-1}\max_k|\xi_{n,k}|$, with tents of height $2^{-n-1}$, summable for any growth of the maxima
<!-- YW5zOjE= -->
> Disjoint supports turn the sum into a maximum; Gaussian tails and Borel–Cantelli give $\max_{k<2^n}|\xi_{n,k}|\le\sqrt{2(1+\epsilon)\log2^n}$ for all large $n$, so the level-$n$ term is $O(\sqrt n\,2^{-n/2})$ and $\sum_n\sqrt n2^{-n/2}<\infty$ (Weierstrass M-test). Summing $|\xi_{n,k}|$ ignores disjointness and grows like $2^{n/2}$; the maxima grow like $\sqrt n$, unboundedly; the tent height is $2^{-n/2-1}$, which is why the $\sqrt n$ growth matters.
> Ref: rules/04_brownian-constructions.md, Key concepts (Lévy–Ciesielski construction) and Self-check 4; deck: “Proof, step 1: the Gaussian tail and Borel–Cantelli”, “Proof, step 2: disjoint supports give a summable sup norm”; KS Lemma 2.3.1, Thm. 2.3.2

## donsker

Q: Let $S$ be a simple random walk ($\pm1$ steps, $S_0=0$) and $m\ge1$ an integer. Using the reflection of paths after their first visit to $m$, what is $\mathbb P(\max_{k\le n}S_k\ge m)$?
- $2\,\mathbb P(S_n\ge m)$, since each path ending at or above $m$ has a reflected twin ending at or below $m$ at time $n$
- $2\,\mathbb P(S_n>m)+\mathbb P(S_n=m)$, since paths that reach $m$ and end below $m$ reflect onto paths ending above $m$
- $2\,\mathbb P(S_n>m)-\mathbb P(S_n=m)$, since paths ending exactly at $m$ are counted twice by the reflection
- $\mathbb P(S_n\ge m)$, since for a skip-free walk reaching $m$ and ending at or above $m$ are the same event
<!-- YW5zOjE= -->
> Split $\{M_n\ge m\}$ by the endpoint: $\{S_n\ge m\}$ is inside it, and reflection after the first hit of $m$ maps $\{M_n\ge m,S_n<m\}$ bijectively onto $\{S_n>m\}$. So $\mathbb P(M_n\ge m)=\mathbb P(S_n\ge m)+\mathbb P(S_n>m)$. The factor-2 formula is the continuous-time one, where $\mathbb P(W_t=m)=0$; the lattice atom at $m$ is counted once, and it is the source of the $O(n^{-1/2})$ Kolmogorov distance.
> Ref: rules/04_brownian-constructions.md, Code patterns and Key concepts (Donsker's invariance principle); deck: “Worked example 6 (List L04, Question 8): the maximum of a walk, and the rate”

Q: Let $\xi_i$ be iid with mean $0$ and variance $\sigma^2\in(0,\infty)$, $S_k=\sum_{i\le k}\xi_i$. Which limit law of $\max_{k\le n}S_k/(\sigma\sqrt n)$ holds, and what justifies it?
- $|N(0,1)|$, since $X^{(n)}\Rightarrow W$ on $C[0,1]$ (fdd plus tightness) and $\omega\mapsto\sup_{t\le1}\omega(t)$ is continuous
- $N(0,1)$, since the maximum and the endpoint $S_n/(\sigma\sqrt n)$ share the same limit by the central limit theorem
- $|N(0,1)|$, by finite-dimensional convergence alone, the maximum over the grid being a function of finitely many coordinates
- $\sqrt2\,|N(0,1)|$, since the reflection principle doubles the probability of exceeding each level by the maximum
<!-- YW5zOjA= -->
> Donsker gives weak convergence on path space, and the continuous mapping theorem applies to the sup-norm continuous functional $\omega\mapsto\max_{t\le1}\omega(t)$; reflection gives $\mathbb P(\max_{t\le1}W_t\ge x)=2\mathbb P(W_1\ge x)$, i.e. the law of $|N(0,1)|$. The grid has $n$ points, a number that grows, so fdd convergence does not control the maximum — that is what tightness adds. Doubling the probability is not scaling the variable by $\sqrt2$.
> Ref: rules/04_brownian-constructions.md, Key concepts (Weak convergence on $C[0,1]$; Donsker's invariance principle); KS 2.4; deck: “Donsker's theorem”, “Using Donsker: continuous functionals”

Q: Let $S$ be a simple random walk ($\pm1$ fair steps, $S_0=0$), $M_n=\max_{k\le n}S_k$, $\Phi$ the standard normal cdf and $D_n=\sup_x|\mathbb P(M_n/\sqrt n\le x)-(2\Phi(x)-1)^+|$. Which leading-order behaviour of $D_n$, and which mechanism, are correct?
- $D_n\sim2\sqrt{2/(\pi n)}$: the sup sits at $x=0$, where $\mathbb P(S_n=0)$ and $\mathbb P(S_n=-1)$ each add $\sqrt{2/(\pi n)}$
- $D_n\sim\sqrt{2/(\pi n)}$: the sup sits in the tail $x\to\infty$, where the CLT error of the endpoint $S_n/\sqrt n$ is largest
- $D_n\sim\sqrt{2/(\pi n)}$: the sup sits at $x=0$, where $\mathbb P(M_n=0)=\mathbb P(S_n\in\{0,-1\})$ but the limit has no atom
- $D_n=O(n^{-1})$: Berry–Esseen gains a factor $n^{-1/2}$ for symmetric steps, and the maximum inherits that faster rate
<!-- YW5zOjI= -->
> Reflection gives $\mathbb P(M_n\ge1)=\mathbb P(S_n\ge1)+\mathbb P(S_n\ge2)$, so by symmetry $\mathbb P(M_n=0)=\mathbb P(S_n\in\{0,-1\})$. Parity makes only one of the two atoms positive, and the local CLT (lattice span $2$) gives it $\approx\sqrt{2/(\pi n)}$; the limit $|N(0,1)|$ has a continuous cdf at $0$, so the step of the exact cdf at $0$ is the gap. Exact computation: $\sqrt nD_n=0.7959,0.7974,0.7978$ at $n=100,400,1600$, against $\sqrt{2/\pi}=0.797885$, and the log-log slope is $-0.4984$. Counting both atoms double-counts; the tails are where both cdfs are flat; and $n^{-1/2}$ is the generic rate, made sharp here by the lattice.
> Ref: rules/04_brownian-constructions.md, Key concepts (Donsker's invariance principle) and Code patterns; KS 2.4; deck: “Worked example 6: answer and interpretation”, “Numerical verification: threats” (lattice effects)
> Similar: Lista L04, Q8
