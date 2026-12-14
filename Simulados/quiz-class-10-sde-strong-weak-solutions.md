---
quiz: "Class 10 — SDEs: Strong and Weak Solutions: derivations"
tags:
  ito-theory: "Itô's existence and uniqueness theorem"
  uniqueness: "Weak vs strong, Tanaka, Yamada–Watanabe"
  linear-sdes: "Linear SDEs and explicit solutions"
  numerics: "Euler–Maruyama and Milstein orders"
---

## ito-theory

Q: Let $dX=b(X)dt+\sigma(X)dW$ on $[0,T]$ with $b,\sigma$ $K$-Lipschitz, Picard iterates $X^{(n+1)}=\xi+\int_0^\cdot b(X^{(n)})ds+\int_0^\cdot\sigma(X^{(n)})dW$, and $\phi_n(t)=\mathbb E\sup_{s\le t}|X^{(n+1)}_s-X^{(n)}_s|^2$. Doob's $L^2$ inequality and Cauchy–Schwarz give $\phi_n(t)\le C\int_0^t\phi_{n-1}(s)ds$ with $\phi_0\le C'$ ($C,C'$ constants). What follows?
- $\phi_n(t)\le C'(Ct)^n/n!$, summable in $n$, so Borel–Cantelli gives a.s. uniform convergence on $[0,T]$
- $\phi_n(t)\le C'(Ct)^n$, summable in $n$ only for $t<1/C$, so the solution exists on a short interval only
- $\phi_n(t)\le C'(Ct)^n/n!$, summable in $n$, but the iterates converge in $L^2$ only, with no a.s. uniform limit
- $\phi_n(t)\le C'e^{Ct}$ by Gronwall, so the iterates stay bounded and a compactness argument gives a limit
<!-- YW5zOjA= -->
> Iterating $\phi_n(t)\le C\int_0^t\phi_{n-1}$ integrates the simplex $\{0<s_1<\dots<s_n<t\}$, whose volume is $t^n/n!$; the factorial is what makes the series converge for *every* $t$, so there is no short-time restriction (that would be the bound with the factorial forgotten). Then $\mathbb P(\sup_{s\le T}|X^{(n+1)}-X^{(n)}|>2^{-n})\le4^n C'(CT)^n/n!$ is summable, and Borel–Cantelli gives a.s. uniform convergence, hence a continuous limit. Bounding the iterates alone proves no convergence.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Itô's theorem); Karatzas–Shreve (KS) 5.2.B; Le Gall (LG) 8.2 (deck: "Proof (4/5): factorial decay and a.s.\ uniform convergence")

Q: Let $X,Y$ be two continuous solutions of $dX=b(X)dt+\sigma(X)dW$ on $[0,T]$ on the same space with the same $W$ and $X_0=Y_0$, with $b,\sigma$ $K$-Lipschitz, $\tau_N=\inf\{t:|X_t|\vee|Y_t|\ge N\}$ and $\phi(t)=\mathbb E|X_{t\wedge\tau_N}-Y_{t\wedge\tau_N}|^2$. Which step correctly proves pathwise uniqueness?
- $\phi(t)\le2K^2(T+1)\int_0^t\phi(s)ds$ with no stopping needed, Gronwall applying since $\phi$ is a measurable function of $t$
- $\phi(t)\le2K^2(T+1)\int_0^t\sqrt{\phi(s)}\,ds$ from the Itô isometry, and Gronwall then gives $\phi\equiv0$ on $[0,T]$
- $\phi(t)\le2K^2(T+1)\int_0^t\phi(s)ds$ with $\phi\le4N^2$, so Gronwall gives $\phi\equiv0$; let $N\to\infty$
- $\phi(t)\le2K^2(T+1)\int_0^t\phi(s)ds+K^2t$, the growth bound adding a constant, so $\phi(t)\le K^2te^{Ct}$ only
<!-- YW5zOjI= -->
> $(a+b)^2\le2a^2+2b^2$, Cauchy–Schwarz on the $ds$ integral (factor $T$) and the Itô isometry on the $dW$ integral (factor $1$) give $\phi(t)\le2K^2(T+1)\int_0^t\phi$; the difference of two solutions has no constant term, since the growth condition never enters. Gronwall needs $\phi$ finite, which is exactly why one stops at $\tau_N$: without it, $\phi$ could be $+\infty$ (the pitfall "Gronwall applied to a function not known to be finite"). A square root inside the integral does not yield $\phi\equiv0$: $\phi(t)=ct^2$ satisfies such inequalities.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Itô's theorem) and Common pitfalls; Le Gall (LG) 8.2 (deck: "Proof (1/5): pathwise uniqueness")

## uniqueness

Q: Let $W$ be a Brownian motion and $X$ a weak solution of Tanaka's equation $dX_t=\mathrm{sgn}(X_t)dW_t$, $X_0=0$, with $\mathrm{sgn}(x)=\mathbf 1_{x>0}-\mathbf 1_{x\le0}$, and $L^0(X)$ the local time of $X$ at $0$. Which argument shows that no strong solution exists?
- $W_t=|X_t|$ by Itô's formula applied to $|x|$, so $\mathcal F^W_t=\mathcal F^{|X|}_t$, blind to $\mathrm{sgn}(X_t)$
- $W_t=|X_t|-L^0_t(X)$ by Tanaka's formula, so $\mathcal F^W_t=\mathcal F^{|X|}_t$, blind to $\mathrm{sgn}(X_t)$
- $W_t=X_t$ by Lévy's characterisation, so $X$ is $\mathcal F^W$-adapted and a strong solution does in fact exist
- $W_t=|X_t|-L^0_t(X)$ by Tanaka's formula, so uniqueness in law fails and no solution can be $\mathcal F^W$-adapted
<!-- YW5zOjE= -->
> $W=\int\mathrm{sgn}(X)dX$ (since $\mathrm{sgn}^2=1$), and Tanaka gives $|X_t|=\int_0^t\mathrm{sgn}(X)dX+L^0_t$, so $W=|X|-L^0(X)$; $L^0$ is a functional of $|X|$, so $\mathcal F^W=\mathcal F^{|X|}$, and $X=\pm|X|$ with a symmetric sign cannot be adapted to it. Itô's formula does not apply to $|x|$ at $0$ (the missing term is $L^0$). $X$ is a BM by Lévy, so uniqueness in law *holds*; it is pathwise uniqueness that fails ($-X$ solves too), and $X$ is a BM but not equal to $W$.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Tanaka's example); Karatzas–Shreve (KS) 5.3.A (deck: "Tanaka's equation: no strong solution")

Q: Let $X,Y$ solve $dX=b(X)dt+\sigma(X)dW$ on one space with one $W$, $X_0=Y_0$, $b$ $K$-Lipschitz, $|\sigma(x)-\sigma(y)|\le h(|x-y|)$ with $h$ increasing, $h(0)=0$, $\int_{0+}h(u)^{-2}du=\infty$; $\Delta=X-Y$; $\psi_n\uparrow|x|$ even, $|\psi_n'|\le1$, $0\le\psi_n''(x)\le2/(n\,h(|x|)^2)$ on a band $a_n<|x|<a_{n-1}$ with $\int_{a_n}^{a_{n-1}}h^{-2}=n$, and $\psi_n''=0$ off it. What does Itô on $\psi_n(\Delta)$ give?
- Itô term $\tfrac12\mathbb E\int_0^t\psi_n''(\Delta)(\sigma(X)-\sigma(Y))^2\le t/n$ for any increasing $h$ with $h(0)=0$, so the integral condition is idle
- Itô term $\tfrac12\mathbb E\int_0^t\psi_n''(\Delta)(\sigma(X)-\sigma(Y))^2\le t/n\to0$, so $\mathbb E\Delta_t^2\le K\int_0^t\mathbb E\Delta_s^2ds$ and Gronwall gives $\Delta\equiv0$
- Itô term $\tfrac12\mathbb E\int_0^t\psi_n''(\Delta)(\sigma(X)-\sigma(Y))^2=0$ for every $n$, so uniqueness holds for every continuous $\sigma$
- Itô term $\tfrac12\mathbb E\int_0^t\psi_n''(\Delta)(\sigma(X)-\sigma(Y))^2\le t/n\to0$, so $\mathbb E|\Delta_t|\le K\int_0^t\mathbb E|\Delta_s|ds$ and Gronwall gives $\Delta\equiv0$
<!-- YW5zOjM= -->
> On the band $\psi_n''(\Delta)(\sigma(X)-\sigma(Y))^2\le\frac{2}{n\,h(|\Delta|)^2}h(|\Delta|)^2=\frac2n$, so the second-order term is at most $t/n$. The stochastic integral has mean $0$ ($|\psi_n'|\le1$), the drift term is at most $K\int\mathbb E|\Delta|$, and $\psi_n\uparrow|x|$ gives a bound on the *first* moment $\mathbb E|\Delta_t|$ (not the second, which is the tempting slip). The integral condition $\int_{0+}h^{-2}=\infty$ is what lets the bands $(a_n,a_{n-1})$ exist for every $n$ with $a_n\downarrow0$: for $h(u)=u^\alpha$, $\alpha<\tfrac12$, it fails and so does uniqueness.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Yamada–Watanabe, pathwise-uniqueness criterion); Karatzas–Shreve (KS) 5.2.C (deck: "Proof (2/3): It\^o's formula on $\psi_n(\Delta)$")

Q: Let $W$ be a Brownian motion, $\alpha\in(0,1)$, and consider $X_t=\int_0^t|X_s|^\alpha dW_s$ (so $X_0=0$, $\sigma(x)=|x|^\alpha$, $b=0$). Using the criterion $|\sigma(x)-\sigma(y)|\le h(|x-y|)$ with $\int_{0+}h^{-2}=\infty$, which statement is correct?
- For $\alpha\ge\tfrac12$, $h(u)=u^\alpha$ gives $\int_{0+}u^{-2\alpha}du=\infty$, so uniqueness holds and $X\equiv0$ is the solution
- For every $\alpha>0$, since $\sigma(0)=0$ the zero path is absorbing, so $X\equiv0$ is the unique solution for any $\alpha$
- For $\alpha\ge1$ only, since $h(u)=u^\alpha$ must be Lipschitz near $0$; for every $\alpha<1$ non-zero solutions always exist besides $0$
- For $\alpha<\tfrac12$, $\int_{0+}u^{-2\alpha}du<\infty$ is the stronger condition, so uniqueness holds a fortiori and $X\equiv0$
<!-- YW5zOjA= -->
> $\big||x|^\alpha-|y|^\alpha\big|\le|x-y|^\alpha$, and $\int_{0+}u^{-2\alpha}du$ diverges iff $2\alpha\ge1$; so for $\alpha\ge\tfrac12$ Yamada–Watanabe gives pathwise uniqueness and $X\equiv0$ is the only solution, Lipschitz or not. For $\alpha<\tfrac12$ the integral *converges*, the criterion is silent, and indeed (Girsanov's example) non-trivial solutions exist besides $X\equiv0$, so even uniqueness in law fails. "$\sigma(0)=0$ forces the zero solution" is exactly the reasoning this counterexample refutes.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Yamada–Watanabe) and Self-check 4; Karatzas–Shreve (KS) 5.2.C, Example 5.2.15 (deck: "Sharpness: two counterexamples")

## linear-sdes

Q: Let $W$ be a Brownian motion, $\kappa>0$, $\sigma>0$, $x\in\mathbb R$, and $X$ the Ornstein–Uhlenbeck process $dX_t=-\kappa X_tdt+\sigma dW_t$, $X_0=x$. Applying Itô to $e^{\kappa t}X_t$, what are the solution and $\mathrm{Var}(X_t)$?
- $X_t=e^{-\kappa t}x+\sigma\int_0^te^{-\kappa(t-s)}dW_s$, with $\mathrm{Var}(X_t)=\sigma^2(1-e^{-\kappa t})/\kappa$
- $X_t=e^{-\kappa t}x+\sigma\int_0^te^{-\kappa s}dW_s$, with $\mathrm{Var}(X_t)=\sigma^2(1-e^{-2\kappa t})/(2\kappa)$
- $X_t=e^{-\kappa t}x+\sigma\int_0^te^{-\kappa(t-s)}dW_s$, with $\mathrm{Var}(X_t)=\sigma^2(1-e^{-2\kappa t})/(2\kappa)$
- $X_t=e^{-\kappa t}x+\sigma e^{-\kappa t}W_t$, with $\mathrm{Var}(X_t)=\sigma^2te^{-2\kappa t}$ by the scaling of $W_t$
<!-- YW5zOjI= -->
> $d(e^{\kappa t}X_t)=e^{\kappa t}\sigma\,dW_t$ (the drift cancels, no Itô correction since $e^{\kappa t}$ is deterministic), so $X_t=e^{-\kappa t}x+\sigma\int_0^te^{-\kappa(t-s)}dW_s$; the Itô isometry gives $\sigma^2\int_0^te^{-2\kappa(t-s)}ds=\sigma^2(1-e^{-2\kappa t})/(2\kappa)$, tending to the stationary $\sigma^2/(2\kappa)$. The first option forgets the square in the isometry; the second has the wrong kernel (it is $e^{-\kappa(t-s)}$, not $e^{-\kappa s}$); the last integrates as if $e^{\kappa s}$ were constant.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Linear SDEs) and Self-check 6; Karatzas–Shreve (KS) 5.6; Le Gall (LG) 8.4 (deck: "The Ornstein--Uhlenbeck process (Le Gall \S8.4.1)")

Q: Let $W$ be a Brownian motion, $a,b\in\mathbb R$, and $X$ solve $dX_t=\frac{b-X_t}{1-t}dt+dW_t$ on $[0,1)$, $X_0=a$. Applying Itô to $X_t/(1-t)$, what are the solution and $\mathrm{Var}(X_t)$?
- $X_t=a(1-t)+bt+(1-t)\int_0^t\frac{dW_s}{1-s}$, with $\mathrm{Var}(X_t)=t(1-t)^2$
- $X_t=a(1-t)+bt+\int_0^t\frac{1-t}{1-s}dW_s$, with $\mathrm{Var}(X_t)=t$ as for $W_t$
- $X_t=a(1-t)+bt+(1-t)\int_0^t\frac{dW_s}{1-s}$, with $\mathrm{Var}(X_t)=(1-t)^2$
- $X_t=a(1-t)+bt+(1-t)\int_0^t\frac{dW_s}{1-s}$, with $\mathrm{Var}(X_t)=t(1-t)$
<!-- YW5zOjM= -->
> $d\bigl(\frac{X_t}{1-t}\bigr)=\frac{dX_t}{1-t}+\frac{X_tdt}{(1-t)^2}=\frac{b\,dt}{(1-t)^2}+\frac{dW_t}{1-t}$; integrating, $\frac{X_t}{1-t}=a+b\bigl(\frac1{1-t}-1\bigr)+\int_0^t\frac{dW_s}{1-s}$, i.e. the stated solution (the second option writes the same integral but then computes its variance as if the integrand were $1$). Isometry: $(1-t)^2\int_0^t(1-s)^{-2}ds=(1-t)^2\bigl(\frac1{1-t}-1\bigr)=t(1-t)$, the Brownian-bridge variance, vanishing at both ends so $X_t\to b$ as $t\uparrow1$.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Linear SDEs) and Self-check 6; Karatzas–Shreve (KS) 5.6 (deck: "Linear SDEs (KS \S5.6; Le Gall \S8.4)")

Q: Let $W$ be a Brownian motion, $a,b,c$ bounded deterministic functions on $[0,T]$, $x\in\mathbb R$, and $dX_t=(a(t)X_t+b(t))dt+c(t)X_tdW_t$, $X_0=x$. With $\Phi_t=\exp(\int_0^t(a-\tfrac12c^2)ds+\int_0^tc\,dW)$, which formula solves the equation?
- $X_t=\Phi_tx+\int_0^tb(s)ds$, since the additive drift $b$ is not multiplied by the noise $c\,dW$
- $X_t=\Phi_t\bigl(x+\int_0^t\Phi_s^{-1}b(s)ds\bigr)$, by Itô's product rule on $\Phi_tY_t$ with $dY=\Phi^{-1}b\,dt$
- $X_t=\Phi_t\bigl(x+\int_0^t\Phi_sb(s)ds\bigr)$, by Itô's product rule on $\Phi_tY_t$ with $dY=\Phi\,b\,dt$
- $X_t=\Phi_t\bigl(x+\int_0^t\Phi_s^{-1}b(s)ds\bigr)$, but with $\Phi_t=\exp(\int_0^ta\,ds+\int_0^tc\,dW)$ instead
<!-- YW5zOjE= -->
> $\Phi$ solves $d\Phi=\Phi(a\,dt+c\,dW)$, the $-\tfrac12c^2$ being the Itô correction (dropping it gives $d\Phi=\Phi((a+\tfrac12c^2)dt+c\,dW)$). With $Y=x+\int\Phi^{-1}b\,ds$, a finite-variation process, $d(\Phi Y)=Y\,d\Phi+\Phi\,dY=(aX+b)dt+cX\,dW$ with no bracket term; this is variation of constants. Multiplying instead of dividing by $\Phi_s$ gives the wrong drift, and $\Phi x+\int b$ forgets that $b$ added at time $s$ is then multiplied by $\Phi_t/\Phi_s$.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Linear SDEs); Karatzas–Shreve (KS) 5.6 (deck: "Linear SDEs (KS \S5.6; Le Gall \S8.4)")

## numerics

Q: Let $dX=a(X)dt+b(X)dW$ be scalar with smooth $a,b$, step $h$, $\Delta W_n=W_{t_{n+1}}-W_{t_n}$. Expanding $b(X_s)$ by Itô around $X_{t_n}$ inside $\int_{t_n}^{t_{n+1}}b(X_s)dW_s$, which correction term turns Euler–Maruyama into Milstein?
- $\tfrac12b\,b'(X_{t_n})((\Delta W_n)^2-h)$, since $\int_{t_n}^{t_{n+1}}\!\int_{t_n}^sdW_u\,dW_s=\tfrac12((\Delta W_n)^2-h)$
- $\tfrac12b\,b'(X_{t_n})(\Delta W_n)^2$, since $\int_{t_n}^{t_{n+1}}\!\int_{t_n}^sdW_u\,dW_s=\tfrac12(\Delta W_n)^2$ as in calculus
- $b\,b'(X_{t_n})((\Delta W_n)^2-h)$, since $\int_{t_n}^{t_{n+1}}\!\int_{t_n}^sdW_u\,dW_s=(\Delta W_n)^2-h$ by Itô's isometry
- $\tfrac12b'(X_{t_n})^2((\Delta W_n)^2-h)$, since $\int_{t_n}^{t_{n+1}}\!\int_{t_n}^sdW_u\,dW_s=\tfrac12((\Delta W_n)^2-h)$
<!-- YW5zOjA= -->
> Itô gives $b(X_s)\approx b(X_{t_n})+b'b(X_{t_n})(W_s-W_{t_n})$ plus $O(s-t_n)$ terms (the chain rule produces $b'\cdot b$, the diffusion coefficient of $X$ times $b'$, not $b'^2$). The double integral is $\int_{t_n}^{t_{n+1}}(W_s-W_{t_n})dW_s=\tfrac12((\Delta W_n)^2-h)$ by $\int W\,dW=\tfrac12(W^2-t)$; the calculus value $\tfrac12(\Delta W)^2$ has the wrong mean and leaves an $O(h)$ drift bias per step. Euler drops this term of $L^2$ size $h$ per step, which is why its strong order is only $\tfrac12$.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Numerical orders); Kloeden–Platen (KP) 10.3 (deck: "Where the Milstein term comes from (It\^o--Taylor)")

Q: Let $X$ be geometric BM, $dX=\mu X\,dt+\sigma X\,dW$, $X_0=x>0$, on $[0,T]$, and $Y$ its Euler scheme $Y_{n+1}=Y_n(1+\mu h+\sigma\Delta W_n)$ with $h=T/N$. Computing $\mathbb EY_N$ exactly, what is the weak error $|\mathbb EX_T-\mathbb EY_N|$ for $f(x)=x$ to leading order?
- $\mathbb EY_N=x(1+\mu h)^N$ and the error is $\approx x\mu\sqrt{Th}\,e^{\mu T}$: weak order $\tfrac12$, as for the strong error
- $\mathbb EY_N=xe^{\mu T}$ exactly, because each $\Delta W_n$ has mean zero: the weak error is $0$ for every step $h$
- $\mathbb EY_N=x(1+\mu h+\tfrac12\sigma^2h)^N$ and the error is $\approx\tfrac12x\sigma^2Te^{\mu T}$: the scheme does not converge
- $\mathbb EY_N=x(1+\mu h)^N$ and the error is $\approx\tfrac12x\mu^2Te^{\mu T}h$: weak order $1$, above the strong order $\tfrac12$
<!-- YW5zOjM= -->
> $\Delta W_n$ is independent of $Y_n$ with mean $0$, so $\mathbb EY_{n+1}=(1+\mu h)\mathbb EY_n$ and $\mathbb EY_N=x(1+\mu h)^N=x\exp(N\log(1+\mu h))=xe^{\mu T}e^{-\mu^2Th/2+O(h^2)}$; with $\mathbb EX_T=xe^{\mu T}$ the error is $\tfrac12x\mu^2Te^{\mu T}h+O(h^2)$, order $1$. Zero-mean noise does not make $(1+\mu h)^N$ equal $e^{\mu T}$; there is no $\sigma^2$ term because $\mathbb E\Delta W_n=0$, not $\mathbb E(\Delta W_n)^2$. Weak errors average out the $O(\sqrt h)$ pathwise fluctuations, which is why weak order exceeds strong order.
> Ref: rules/10_sde-strong-weak-solutions.md, Key concepts (Numerical orders) and Self-check 7; Kloeden–Platen (KP) 14.1 (deck: "Exercise 4: Euler's weak error for geometric BM, exactly")
