---
quiz: "Class 13 — Local Time and Tanaka's Formula: derivations"
tags:
  tanaka: "Tanaka's formula and the definition of local time"
  occupation: "Occupation-times formula and regularity in the level"
  meyer: "Itô–Tanaka (Meyer) formula for convex functions"
  skorokhod-levy: "Skorokhod problem, reflected BM and Lévy's theorem"
---

## tanaka

Q: Let $X$ be a continuous semimartingale, $a\in\mathbb R$, $\mathrm{sgn}(x)=\mathbf 1_{x>0}-\mathbf 1_{x\le0}$, and let $L^a$ be the local time defined by $|X_t-a|=|X_0-a|+\int_0^t\mathrm{sgn}(X_s-a)\,dX_s+L^a_t$. Writing $(x-a)^+=\tfrac12\bigl(|x-a|+(x-a)\bigr)$, which decomposition of $(X_t-a)^+$ follows?
- $(X_t-a)^+=(X_0-a)^++\int_0^t\mathbf 1_{\{X_s>a\}}\,dX_s+L^a_t$, the local time passing through the average unchanged
- $(X_t-a)^+=(X_0-a)^++\int_0^t\mathbf 1_{\{X_s>a\}}\,dX_s+\tfrac12L^a_t$, since $\tfrac12(\mathrm{sgn}+1)=\mathbf 1_{x>0}$
- $(X_t-a)^+=(X_0-a)^++\int_0^t\mathbf 1_{\{X_s\ge a\}}\,dX_s+\tfrac12L^a_t$, since $\tfrac12(\mathrm{sgn}+1)=\mathbf 1_{x\ge0}$
- $(X_t-a)^+=(X_0-a)^++\int_0^t\mathbf 1_{\{X_s>a\}}\,dX_s$, as Itô's formula applies with $f''=0$ off $\{a\}$
<!-- YW5zOjE= -->
> Average the Tanaka identity with $X_t-a=X_0-a+\int_0^tdX_s$: the integrand becomes $\tfrac12(\mathrm{sgn}(X_s-a)+1)=\mathbf 1_{\{X_s>a\}}$ (with this convention $\mathrm{sgn}(0)=-1$, so the indicator is strict) and the local-time term is halved. Keeping the full $L^a_t$ mixes the two conventions the rule file warns about; dropping it is the classic "Itô on a kink" error, which loses exactly the term that makes the left side a submartingale.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Tanaka's formula) and Common pitfalls; Le Gall (LG) 9.1 "Tanaka's Formula and the Definition of Local Times"

Q: Let $W$ be a standard Brownian motion with $W_0=0$, $\mathrm{sgn}(x)=\mathbf 1_{x>0}-\mathbf 1_{x\le0}$, and $L^0$ its local time at $0$ in the convention $|W_t|=\int_0^t\mathrm{sgn}(W_s)\,dW_s+L^0_t$. Taking expectations in this identity, what is $\mathbb E L^0_t$ and why?
- $\mathbb E L^0_t=\sqrt{t/(2\pi)}$, because $\mathbb E W_t^+=\sqrt{t/(2\pi)}$ is the mean of the local time
- $\mathbb E L^0_t=\sqrt t$, because $L^0_t\overset d=|W_t|$ and $|W_t|$ has mean $\sqrt t$ for a variance $t$
- $\mathbb E L^0_t=0$, because $L^0_t=|W_t|-\int\mathrm{sgn}(W)dW$ is a difference of two martingales
- $\mathbb E L^0_t=\sqrt{2t/\pi}$, because $\int_0^t\mathrm{sgn}(W_s)dW_s$ has a bounded integrand and mean $0$
<!-- YW5zOjM= -->
> The integrand is bounded, so $\int_0^t\mathrm{sgn}(W)dW$ is an $L^2$ martingale with mean zero, and $\mathbb EL^0_t=\mathbb E|W_t|=\sqrt t\,\mathbb E|N(0,1)|=\sqrt{2t/\pi}$. The value $\sqrt{t/(2\pi)}$ is $\mathbb EW_t^+=\tfrac12\mathbb EL^0_t$, i.e. the half-local-time convention; $|W_t|$ is a submartingale, not a martingale, so the mean cannot be zero.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Skorokhod problem and reflected BM: consequences) and Common pitfalls; Le Gall (LG) 9.1, 9.4

Q: In Tanaka's equation $dX_t=\mathrm{sgn}(X_t)\,dW_t$, $X_0=0$, with $\mathrm{sgn}(x)=\mathbf 1_{x>0}-\mathbf 1_{x\le0}$, every weak solution $X$ is a Brownian motion. Let $L^0(X)$ be its local time at $0$ in the convention $|X_t|=\int_0^t\mathrm{sgn}(X_s)dX_s+L^0_t(X)$. Which identity holds, and what does it imply for strong solutions?
- $W_t=|X_t|+L^0_t(X)$, so $\mathcal F^W_t=\mathcal F^{|X|}_t$, and $X$ fails to be $\mathcal F^W$-adapted because $\mathcal F^{|X|}$ misses the sign
- $W_t=|X_t|-\tfrac12L^0_t(X)$, so $\mathcal F^W_t\subseteq\mathcal F^{X}_t$, and $X$ is $\mathcal F^W$-adapted as the half local time is a functional of $W$
- $W_t=|X_t|-L^0_t(X)$, so $\mathcal F^W_t\subseteq\mathcal F^{|X|}_t$, and $X$ fails to be $\mathcal F^W$-adapted because $\mathcal F^{|X|}$ misses the sign
- $W_t=X_t-L^0_t(X)$, so $\mathcal F^W_t=\mathcal F^{X}_t$, and $X$ is $\mathcal F^W$-adapted, so a strong solution exists for this equation after all
<!-- YW5zOjI= -->
> Since $\mathrm{sgn}^2=1$, $W=\int\mathrm{sgn}(X)\,dX$, and Tanaka for $X$ reads $|X_t|=W_t+L^0_t(X)$. The local time is a functional of $|X|$ (e.g. $\lim\frac1{2\epsilon}\int\mathbf 1_{\{|X_s|<\epsilon\}}ds$), so $W$ is $\mathcal F^{|X|}$-measurable; an $\mathcal F^W$-adapted $X$ would be $\mathcal F^{|X|}$-adapted, impossible since $-X$ has the same $|X|$. The sign of $L^0$ in the first option is reversed, and the half-local-time version mixes conventions.
> Ref: rules/13_local-time-tanaka.md, Self-check question 7; rules/10_sde-strong-weak-solutions.md, Key concepts (Tanaka's example); Le Gall (LG) 9.1

## occupation

Q: Let $W$ be a standard Brownian motion with local times $(L^b_t)$ in the convention $|W_t-b|=|W_0-b|+\int\mathrm{sgn}(W_s-b)dW_s+L^b_t$, and fix $a\in\mathbb R$, $t>0$, $\epsilon>0$. Applying the occupation-times formula to $\varphi=\frac1{2\epsilon}\mathbf 1_{(a-\epsilon,a+\epsilon)}$, what follows as $\epsilon\downarrow0$?
- $\frac1{2\epsilon}\int_0^t\mathbf 1_{\{|W_s-a|<\epsilon\}}ds=\frac1{2\epsilon}\int_{a-\epsilon}^{a+\epsilon}L^b_t\,db\to L^a_t$, by continuity of $b\mapsto L^b_t$
- $\frac1{2\epsilon}\int_0^t\mathbf 1_{\{|W_s-a|<\epsilon\}}ds=\frac1{2\epsilon}\int_{a-\epsilon}^{a+\epsilon}L^b_t\,db\to\tfrac12L^a_t$, each side of $a$ adding one half
- $\frac1{\epsilon}\int_0^t\mathbf 1_{\{|W_s-a|<\epsilon\}}ds=\frac1{\epsilon}\int_{a-\epsilon}^{a+\epsilon}L^b_t\,db\to L^a_t$, by continuity of $b\mapsto L^b_t$
- $\frac1{2\epsilon}\int_0^t\mathbf 1_{\{|W_s-a|<\epsilon\}}ds=\frac1{2\epsilon}\int_{a-\epsilon}^{a+\epsilon}L^b_t\,db\to2L^a_t$, as $d\langle W\rangle$ counts twice
<!-- YW5zOjA= -->
> For BM, $d\langle W\rangle_s=ds$, so $\int_0^t\varphi(W_s)ds=\int\varphi(b)L^b_tdb$ is an average of $L^b_t$ over a window of length $2\epsilon$; joint continuity (Trotter) gives the limit $L^a_t$. The $\frac1\epsilon$ normalisation doubles the answer; the "half" limit is what one gets by mislabelling the convention, not from this computation.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Occupation-times formula; Approximations); Le Gall (LG) 9.2–9.3; Karatzas–Shreve (KS) 3.6.B

Q: Let $W$ be a standard Brownian motion, $X=|W|$, and for each level $a$ let $L^a_t(X)$ be the local time of $X$ in the convention $|X_t-a|=|X_0-a|+\int\mathrm{sgn}(X_s-a)dX_s+L^a_t(X)$. Writing $X=\beta+A$ with $\beta$ the martingale part and $A$ the finite-variation part, and using $L^a_t-L^{a-}_t=2\int_0^t\mathbf 1_{\{X_s=a\}}dA_s$, what is $L^0_t(X)$ in terms of $L^0_t(W)$?
- $L^0_t(X)=L^0_t(W)$, since $A=L^0(W)$ and $\int_0^t\mathbf 1_{\{X_s=0\}}dA_s=L^0_t(W)$ with $L^{0-}_t(X)=0$
- $L^0_t(X)=\tfrac12L^0_t(W)$, since $A=\tfrac12L^0(W)$ and $\int_0^t\mathbf 1_{\{X_s=0\}}dA_s=\tfrac12L^0_t(W)$ with $L^{0-}_t(X)=0$
- $L^0_t(X)=2L^0_t(W)$, since $A=L^0(W)$ and $\int_0^t\mathbf 1_{\{X_s=0\}}dA_s=L^0_t(W)$ with $L^{0-}_t(X)=0$
- $L^0_t(X)=0$, since $b\mapsto L^b_t$ is continuous and $L^{b}_t(X)=0$ for every level $b<0$ below the range
<!-- YW5zOjI= -->
> Tanaka gives $|W|=\beta+L^0(W)$, so $A=L^0(W)$, which grows only on $\{W=0\}=\{X=0\}$: the jump is $2L^0_t(W)$. Since $X\ge0$, the occupation formula forces $L^b_t(X)=0$ for $b<0$, so $L^{0-}_t(X)=0$ and $L^0_t(X)=2L^0_t(W)$. Continuity in the level holds for continuous local martingales only; $|W|$ has a nonzero drift on its zero set, which is exactly what creates the jump.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Regularity in $a$), Self-check question 6, Common pitfalls; Le Gall (LG) 9.2

Q: Let $X$ be a continuous semimartingale with quadratic variation $\langle X\rangle$, local times $(L^b_t)$, and the occupation-times formula $\int_0^t\varphi(X_s)\,d\langle X\rangle_s=\int_{\mathbb R}\varphi(b)L^b_t\,db$ for all nonnegative Borel $\varphi$. Fix a level $a$. Which derivation about the time $X$ spends at $a$ is correct?
- With $\varphi=\mathbf 1_{\{a\}}$, $\int_0^t\mathbf 1_{\{X_s=a\}}d\langle X\rangle_s=\int\mathbf 1_{\{a\}}(b)L^b_tdb=L^a_t$, so the time at $a$ is the local time
- With $\varphi=\mathbf 1_{\{a\}}$, $\int_0^t\mathbf 1_{\{X_s=a\}}d\langle X\rangle_s=\int\mathbf 1_{\{a\}}(b)L^b_tdb=0$, so $\langle X\rangle$-time at $a$ is null
- With $\varphi=\mathbf 1_{\{a\}}$, $\int_0^t\mathbf 1_{\{X_s=a\}}d\langle X\rangle_s=\int\mathbf 1_{\{a\}}(b)L^b_tdb=\tfrac12L^a_t$, half from each side of $a$
- With the support property $\int\mathbf 1_{\{X_s\ne a\}}dL^a_s=0$, one gets $\int_0^t\mathbf 1_{\{X_s=a\}}d\langle X\rangle_s=L^a_t$ for every $t$
<!-- YW5zOjE= -->
> The right side integrates $L^b_t$ against Lebesgue measure over the single point $\{a\}$, which is null, so the $d\langle X\rangle$-measure of $\{s\le t:X_s=a\}$ is zero; when $\langle X\rangle$ is strictly increasing (BM) this is $\mathrm{Leb}\{s\le t:X_s=a\}=0$. The local time is not the time spent at $a$; it is the density of occupation, and the support property says where $dL^a$ lives, not how $d\langle X\rangle$ charges the level set.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Occupation-times formula, Corollary); Le Gall (LG) 9.2 "Continuity of Local Times and the Generalized Itô Formula"

## meyer

Q: Let $W$ be a Brownian motion with $W_0=0$, $K\in\mathbb R$ a strike, $T>0$, and $L^K$ the local time at $K$ in the convention $|W_t-K|=|K|+\int_0^t\mathrm{sgn}(W_s-K)dW_s+L^K_t$. Applying the Itô–Tanaka (Meyer) formula to $f(x)=(x-K)^+$, with $f'_-=\mathbf 1_{(K,\infty)}$ and $f''(da)=\delta_K(da)$, and taking expectations, which identity holds?
- $\tfrac12\mathbb EL^K_T=\mathbb E(W_T-K)^+-(-K)^+$, because $\int_0^T\mathbf 1_{\{W_s>K\}}dW_s$ has mean zero
- $\mathbb EL^K_T=\mathbb E(W_T-K)^+-(-K)^+$, because $\int_0^T\mathbf 1_{\{W_s>K\}}dW_s$ has mean zero
- $\tfrac12\mathbb EL^K_T=\mathbb E(W_T-K)^+$, because $\int_0^T\mathbf 1_{\{W_s>K\}}dW_s$ has mean zero
- $\tfrac12\mathbb EL^K_T=\mathbb E(W_T-K)^+-(-K)^+-\int_0^T\mathbb P(W_s>K)\,ds$, from the drift of the stochastic integral
<!-- YW5zOjA= -->
> Meyer gives $(W_T-K)^+=(0-K)^++\int_0^T\mathbf 1_{\{W_s>K\}}dW_s+\tfrac12\int L^a_T\,\delta_K(da)$, and the bounded-integrand stochastic integral has mean zero. The factor $\tfrac12$ comes from $\tfrac12\int L^af''(da)$ in this convention; dropping it uses the half-local-time convention twice. Omitting $(-K)^+$ forgets the initial value, wrong for $K<0$; a $dW$-integral has no drift term.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Itô–Tanaka / Meyer formula), Self-check question 5; Le Gall (LG) 9.2; Karatzas–Shreve (KS) 3.6.D

Q: Let $W$ be a standard Brownian motion with $W_0=0$, local times $L^a$ in the convention $|W_t-a|=|a|+\int\mathrm{sgn}(W_s-a)dW_s+L^a_t$, and $f(x)=x|x|$, so $f'(x)=2|x|$ and $f''(da)=2\,\mathrm{sgn}(a)\,da$. What does the Itô–Tanaka formula give for $W_t|W_t|$?
- $2\int_0^t|W_s|dW_s+\int_0^t\mathrm{sgn}(W_s)ds+L^0_t$, the kink of $f'$ at $0$ contributing a local-time term
- $2\int_0^t|W_s|dW_s+\int_0^t\mathrm{sgn}(W_s)ds$, because $f''(da)=2\,\mathrm{sgn}(a)da$ has no atom at $0$
- $2\int_0^t|W_s|dW_s+2\int_0^t\mathrm{sgn}(W_s)ds$, because $f''(da)=2\,\mathrm{sgn}(a)da$ has no atom at $0$
- $2\int_0^t|W_s|dW_s$, because $\tfrac12\int L^a_t\,2\,\mathrm{sgn}(a)\,da=0$ by the symmetry of $a\mapsto L^a_t$
<!-- YW5zOjE= -->
> $f$ is $C^1$ with $f''$ absolutely continuous, so the second-order term is $\tfrac12\int L^a_t\,2\,\mathrm{sgn}(a)da=\int_0^t\mathrm{sgn}(W_s)ds$ by the occupation formula: Itô's formula survives. A local-time term appears only where $f''$ has an atom (a kink of $f$, not of $f'$). The map $a\mapsto L^a_t$ is not pathwise symmetric, so the "symmetry" cancellation is false; the doubled $ds$ term forgets the $\tfrac12$.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Itô–Tanaka / Meyer formula; Occupation-times formula); Le Gall (LG) 9.2; Karatzas–Shreve (KS) 3.6.D

## skorokhod-levy

Q: Let $y:[0,\infty)\to\mathbb R$ be continuous with $y(0)\ge0$. The Skorokhod problem asks for $(z,k)$ with $z=y+k\ge0$, $k$ continuous, nondecreasing, $k(0)=0$, and $\int_0^\infty\mathbf 1_{\{z(s)>0\}}dk(s)=0$. Which $k$ solves it?
- $k(t)=(-y(t))^+$, which pushes $z$ up to $0$ exactly when $y$ is negative and keeps $z=y^+\ge0$ throughout
- $k(t)=\int_0^t\mathbf 1_{\{y(s)<0\}}ds$, which increases only while $y$ is negative and starts at $0$
- $k(t)=\max_{s\le t}|y(s)|-|y(t)|$, which vanishes at $0$ and grows when $|y|$ falls off its max
- $k(t)=\max_{s\le t}(-y(s))^+$, which is nondecreasing and increases only when $z=y+k$ is at $0$
<!-- YW5zOjM= -->
> $k=\max(-y)^+$ is continuous, nondecreasing, $k(0)=(-y(0))^+=0$, and $z=y+k\ge0$; $k$ increases only at times when $-y$ reaches a new maximum, i.e. when $z=0$. The choice $(-y)^+$ makes $z=y^+\ge0$ but is not nondecreasing; the occupation integral does not keep $z\ge0$; the last option is not monotone.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Skorokhod problem and reflected BM), Self-check question 3; Karatzas–Shreve (KS) 3.6.C

Q: Let $W$ be a standard Brownian motion from $0$, $\mathrm{sgn}(x)=\mathbf 1_{x>0}-\mathbf 1_{x\le0}$, $L^0$ its local time at $0$ in the convention $|W|=\int\mathrm{sgn}(W)dW+L^0$, $\beta=\int\mathrm{sgn}(W)dW$, and $M_t=\max_{s\le t}W_s$. Which chain of steps proves Lévy's theorem?
- $|W|=\beta+L^0$, $\beta$ a BM by Lévy's characterisation, $L^0$ flat off $\{|W|=0\}$; Skorokhod gives $L^0_t=\max_{s\le t}(-\beta_s)$, and $-\beta\overset d=W$ yields $(|W|,L^0)\overset d=(M-W,M)$
- $|W|=\beta+L^0$, $\beta$ a BM by Lévy's characterisation, $L^0$ flat off $\{|W|=0\}$; Skorokhod gives $L^0_t=\max_{s\le t}\beta_s$, and $\beta\overset d=W$ yields $(|W|,L^0)\overset d=(M-W,M)$
- $|W|=\beta+\tfrac12L^0$, $\beta$ a BM by Lévy's characterisation, $L^0$ flat off $\{|W|=0\}$; Skorokhod gives $L^0_t=2\max_{s\le t}(-\beta_s)$, so $(|W|,L^0)\overset d=(M-W,2M)$
- $|W|=W+L^0$ by Itô's formula on $|x|$, $W$ itself a BM, $L^0$ flat off $\{|W|=0\}$; Skorokhod gives $L^0_t=\max_{s\le t}(-W_s)$, so $(|W|,L^0)=(M'-W,M')$ pathwise, for $M'=\max(-W)$
<!-- YW5zOjA= -->
> Tanaka writes $|W|$ as BM $\beta$ plus a nondecreasing process charging only $\{|W|=0\}$: that is a solution of the Skorokhod problem for $y=\beta$, so uniqueness forces $L^0=\max(-\beta)^+$. With $B=-\beta$, a BM, $(|W|,L^0)=(\max B-B,\max B)$, which has the law of $(M-W,M)$. Taking $\max\beta$ violates $z=y+k$ (the identity is pathwise in $\beta$, not just in law); the half convention contradicts the one stated; $|W|-W$ is not $L^0$.
> Ref: rules/13_local-time-tanaka.md, Key concepts (Skorokhod problem and reflected BM; Lévy's theorem); Karatzas–Shreve (KS) 3.6.C; Le Gall (LG) 9.4
