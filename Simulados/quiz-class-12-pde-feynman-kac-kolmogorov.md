---
quiz: "Class 12 — Brownian Motion and PDEs: Feynman–Kac and Kolmogorov: derivations"
tags:
  heat-dirichlet: "Heat equation and the Dirichlet problem"
  recurrence: "Recurrence and transience via harmonic functions"
  kolmogorov: "Kolmogorov backward and forward equations"
  feynman-kac: "Feynman–Kac and the arcsine law"
---

## heat-dirichlet

Q: Let $B(0,R)\subset\mathbb R^d$ be the ball of radius $R$, $\sigma_R$ the normalised surface measure on $\{|y|=R\}$, $f\in C(\partial B(0,R))$, $W$ a $d$-dimensional Brownian motion and $\tau$ its exit time from the ball. Which Poisson kernel $K(x,y)$ gives $u(x)=\mathbb E_xf(W_\tau)=\int K(x,y)f(y)\,\sigma_R(dy)$, and which check does it pass?
- $K=\frac{R^{d-2}(R^2-|x|^2)}{|x-y|^{d-2}}$, and at $x=0$ it equals $R^2$, the mean exit time scaled by $d$
- $K=\frac{R^{d-2}(R^2-|x|^2)}{|x-y|^{d}}$, and at $x=0$ it equals $1$, which is the mean-value property of $u$
- $K=\frac{R^{d-2}(R^2+|x|^2)}{|x-y|^{d}}$, and at $x=0$ it equals $1$, which is the mean-value property of $u$
- $K=\frac{R^{d}(R^2-|x|^2)}{|x-y|^{d}}$, and at $x=0$ it equals $R^2$, the mean exit time scaled by $d$
<!-- YW5zOjE= -->
> At $x=0$, $|x-y|=R$ and $K=R^{d-2}R^2/R^d=1$: by rotation invariance $W_\tau$ is uniform on the sphere, so $u(0)$ is the average of $f$ (mean-value property); a kernel that equals $R^2$ at the centre does not integrate to $1$. The factor $R^2-|x|^2$ (not $R^2+|x|^2$) makes $K(x,\cdot)$ concentrate at $y$ as $x\to y\in\partial B$, which is what gives $u=f$ on the boundary; with $+$ the kernel does not vanish away from $y$ as $|x|\to R$. In $d=2$ this is $\frac{R^2-|x|^2}{|x-y|^2}$ against $d\theta/2\pi$.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Dirichlet problem, Poisson kernel); Karatzas–Shreve (KS) 4.2.D; Le Gall (LG) 7.2

Q: Let $D=\{x\in\mathbb R^2:0<|x|<1\}$ be the punctured disk, $W$ a planar Brownian motion, $\tau_D$ its exit time, and boundary data $f=0$ on $\{|x|=1\}$, $f(0)=1$. What is $u(x)=\mathbb E_xf(W_{\tau_D})$ in $D$, and what does it show?
- $u(x)=1-|x|^2$, the harmonic interpolation between the data; $u$ is continuous on $\bar D$, so $0$ is a regular boundary point
- $u(x)=\log(1/|x|)$, from the planar fundamental solution; $u$ blows up at $0$, so the Dirichlet problem has no bounded solution
- $u(x)=\mathbb P_x(\text{hit }0\text{ before }|x|=1)$, which is $\tfrac12$ by symmetry; $u$ jumps at $0$, so $0$ is an irregular point
- $u(x)=\mathbb P_x(\text{hit }0\text{ before }|x|=1)=0$, as planar BM does not hit points; $u\equiv0\ne f(0)$, so $0$ is irregular
<!-- YW5zOjM= -->
> From the annulus formula $\mathbb P_x(\tau_r<\tau_1)=\frac{\log1-\log|x|}{\log1-\log r}\to0$ as $r\to0$: planar BM a.s. never hits $0$, so $W_{\tau_D}$ lies on the unit circle and $u\equiv0$. Then $u(x)\to0\ne1=f(0)$ as $x\to0$: the boundary point $0$ is irregular ($\mathbb P_0(\sigma_D=0)=0$), and no classical solution attains the data there. $1-|x|^2$ is not harmonic ($\Delta=-4$); $\log(1/|x|)$ is harmonic but has the wrong boundary values.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Dirichlet problem; Recurrence/transience) and Self-check 2; Karatzas–Shreve (KS) 4.2.C; Le Gall (LG) 7.2

Q: Let $W$ be a one-dimensional Brownian motion, $a>0$, $C>0$, and $f$ continuous with $|f(x)|\le Ce^{ax^2}$. For which $t$ is $u(t,x)=\mathbb E_xf(W_t)=\int(2\pi t)^{-1/2}e^{-(y-x)^2/2t}f(y)\,dy$ guaranteed finite, and why?
- For $t<1/(2a)$, since $e^{ay^2-(y-x)^2/2t}$ is integrable in $y$ iff $a<1/(2t)$
- For $t<1/a$, since $e^{ay^2-(y-x)^2/2t}$ is integrable in $y$ iff $a<1/t$
- For all $t>0$, since the Gaussian factor $e^{-(y-x)^2/2t}$ dominates every $e^{ay^2}$
- For $t<a/2$, since $e^{ay^2-(y-x)^2/2t}$ is integrable in $y$ iff $t<a/2$
<!-- YW5zOjA= -->
> The exponent is $y^2(a-\frac1{2t})+O(|y|)$, integrable iff $a<\frac1{2t}$, i.e. $t<\frac1{2a}$; the Gaussian dominates $e^{ay^2}$ only for small $t$. This is the growth class $|u|\le Ke^{a|x|^2}$ in which Tychonoff's uniqueness theorem holds; outside it there are non-zero solutions of $u_t=\tfrac12u_{xx}$ with zero initial data. Forgetting the $2$ in $2t$ gives $t<1/a$.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Heat equation); Karatzas–Shreve (KS) 4.3.A; Le Gall (LG) 7.1

## recurrence

Q: Let $W$ be a Brownian motion in $\mathbb R^d$, $d\ge3$, started at $x$ with $|x|>r>0$, and $\tau_\rho$ the hitting time of the sphere of radius $\rho$. Using $\mathbb P_x(\tau_r<\tau_R)=\frac{u(R)-u(|x|)}{u(R)-u(r)}$ with the radial harmonic $u$, what is the probability of ever hitting the ball of radius $r$?
- $(r/|x|)^{d}$, from $u(\rho)=\rho^{-d}$ and $R\to\infty$; it tends to $0$ as $|x|\to\infty$, so BM is transient
- $1$, from $u(\rho)=\log\rho$ and $R\to\infty$; BM is neighbourhood-recurrent in every dimension $d$
- $(r/|x|)^{d-2}$, from $u(\rho)=\rho^{2-d}$ and $R\to\infty$; it is below $1$, so BM is transient in $d\ge3$
- $(r/|x|)^{d-1}$, from $u(\rho)=\rho^{1-d}$ and $R\to\infty$; it is below $1$, so BM is transient in $d\ge3$
<!-- YW5zOjI= -->
> Radial harmonic functions solve $u''+\frac{d-1}\rho u'=0$, so $u=\rho^{2-d}$ in $d\ge3$ (not $\rho^{1-d}$, the derivative's power, nor $\rho^{-d}$). With $u(R)\to0$: $\mathbb P_x(\tau_r<\infty)=\frac{|x|^{2-d}}{r^{2-d}}=(r/|x|)^{d-2}<1$. Applying the optional-stopping identity to the bounded martingale $u(W_{t\wedge\tau_r\wedge\tau_R})$ is what justifies the formula. $\log\rho$ is the harmonic function in $d=2$ only.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Recurrence/transience); Le Gall (LG) 7.4

Q: Let $W$ be a planar Brownian motion from $x\ne0$, $0<r<|x|<R$, and $\tau_\rho$ the hitting time of the circle of radius $\rho$. Which formula for $\mathbb P_x(\tau_r<\tau_R)$ is correct, and what do the two limits $R\to\infty$ and then $r\to0$ give?
- $\frac{\log R-\log|x|}{\log R-\log r}$; it tends to $1$ as $R\to\infty$ (recurrence), and to $0$ as $r\to0$ at fixed $R$ (points not hit)
- $\frac{\log|x|-\log r}{\log R-\log r}$; it tends to $0$ as $R\to\infty$ (transience), and to $1$ as $r\to0$ at fixed $R$ (points hit)
- $\frac{R-|x|}{R-r}$; it tends to $1$ as $R\to\infty$ (recurrence), and to $\frac{R-|x|}{R}$ as $r\to0$ at fixed $R$ (points hit)
- $\frac{\log R-\log|x|}{\log R-\log r}$; it tends to $1$ as $R\to\infty$ (recurrence), and to $1$ as $r\to0$ at fixed $R$ (points hit)
<!-- YW5zOjA= -->
> In $d=2$, $u=\log\rho$, so the probability of reaching the small circle first is $\frac{\log R-\log|x|}{\log R-\log r}$ (the second option is the complementary event). As $R\to\infty$ it tends to $1$: every disk is hit, neighbourhood recurrence. At fixed $R$, as $r\to0$, $\log r\to-\infty$ and the ratio tends to $0$: a fixed point is a.s. never hit. The linear formula is the $d=1$ case.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Recurrence/transience) and Self-check 7; Le Gall (LG) 7.4

## kolmogorov

Q: Let $X$ be the Ornstein–Uhlenbeck process $dX=-\kappa X\,dt+\sigma dW$ with $\kappa,\sigma>0$, and $p(t,x,y)$ its transition density. Which equation is the forward (Fokker–Planck) equation in $y$?
- $\partial_tp=-\kappa y\,\partial_yp+\tfrac12\sigma^2\partial_{yy}p$, applying the generator $\mathcal A$ in the variable $y$
- $\partial_tp=-\partial_y(\kappa yp)+\tfrac12\sigma^2\partial_{yy}p$, applying $\mathcal A^*g=\tfrac12\sigma^2g''-(bg)'$ with $b=\kappa y$
- $\partial_tp=\partial_y(\kappa yp)-\tfrac12\sigma^2\partial_{yy}p$, applying $\mathcal A^*g=-\tfrac12\sigma^2g''+(-bg)'$ with $b=-\kappa y$
- $\partial_tp=\partial_y(\kappa yp)+\tfrac12\sigma^2\partial_{yy}p$, applying $\mathcal A^*g=\tfrac12\sigma^2g''-(bg)'$ with $b=-\kappa y$
<!-- YW5zOjM= -->
> $\mathcal A^*g=\tfrac12\partial_{yy}(\sigma^2g)-\partial_y(bg)$ with $b(y)=-\kappa y$ gives $\partial_y(\kappa yp)+\tfrac12\sigma^2\partial_{yy}p$; equivalently $\partial_tp=\kappa p+\kappa y\partial_yp+\tfrac12\sigma^2\partial_{yy}p$, where the extra $\kappa p$ is exactly what applying $\mathcal A$ in $y$ (the first option) misses. The second option uses $b=+\kappa y$ (the wrong drift sign); the third flips the sign of the diffusion term, giving a backward heat operator. The stationary $N(0,\sigma^2/2\kappa)$ density makes the flux $\kappa yp+\tfrac12\sigma^2\partial_yp$ vanish.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Kolmogorov equations) and Self-check 4; Øksendal (OK) 8.1; Karatzas–Shreve (KS) 5.7

Q: Let $X$ be a diffusion on $\mathbb R^d$ with generator $\mathcal Af=\tfrac12\sum a_{ij}\partial_{ij}f+\sum b_i\partial_if$ and smooth coefficients, and $g,f$ smooth with compact support. Integrating $\int g\,\mathcal Af\,dx$ by parts, which adjoint $\mathcal A^*$ satisfies $\int g\,\mathcal Af=\int f\,\mathcal A^*g$?
- $\mathcal A^*g=\tfrac12\sum a_{ij}\partial_{ij}g-\sum b_i\partial_ig$, the coefficients passing through the derivatives unchanged
- $\mathcal A^*g=\tfrac12\sum\partial_{ij}(a_{ij}g)-\sum\partial_i(b_ig)$, one sign change per integration by parts
- $\mathcal A^*g=\tfrac12\sum\partial_{ij}(a_{ij}g)+\sum\partial_i(b_ig)$, both integrations by parts keeping the sign
- $\mathcal A^*g=\sum\partial_{ij}(a_{ij}g)-\sum\partial_i(b_ig)$, the $\tfrac12$ being absorbed into $a=\sigma\sigma^\top$
<!-- YW5zOjE= -->
> Each integration by parts moves one derivative onto $g$ *together with its coefficient* and costs a sign: the first-order term gets one minus sign, the second-order term two (so a plus). Hence $\mathcal A^*g=\tfrac12\sum\partial_{ij}(a_{ij}g)-\sum\partial_i(b_ig)$, the operator of the forward equation $\partial_tp=\mathcal A^*_yp$. Leaving the coefficients outside is only right for constant coefficients; the $\tfrac12$ stays because $a=\sigma\sigma^\top$ and $\mathcal A$ has $\tfrac12a$.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Kolmogorov equations); Karatzas–Shreve (KS) 5.7

## feynman-kac

Q: Let $u\in C^{1,2}$ solve $-\partial_tu+ku=\mathcal Au+g$ on $[0,T)\times\mathbb R^d$, $u(T,\cdot)=f$, where $\mathcal A$ is the generator of $dX=b(X)dt+\sigma(X)dW$, $k\ge0$, and $X_t=x$. Applying Itô to $Y_s=u(s,X_s)e^{-\int_t^sk(X_r)dr}$, which differential and which representation follow (after localisation and limits)?
- $dY_s=-g(X_s)e^{-\int_t^sk}ds+dM_s$, so $u(t,x)=\mathbb E_{t,x}[f(X_T)e^{-\int_t^Tk}+\int_t^Tg(X_s)e^{-\int_t^sk}ds]$
- $dY_s=+g(X_s)e^{-\int_t^sk}ds+dM_s$, so $u(t,x)=\mathbb E_{t,x}[f(X_T)e^{-\int_t^Tk}-\int_t^Tg(X_s)e^{-\int_t^sk}ds]$
- $dY_s=-g(X_s)e^{-\int_t^sk}ds+dM_s$, so $u(t,x)=\mathbb E_{t,x}[f(X_T)e^{-\int_t^Tk}+\int_t^Tg(X_s)\,ds]$, with $g$ undiscounted
- $dY_s=-(g+ku)(X_s)e^{-\int_t^sk}ds+dM_s$, so $u(t,x)=\mathbb E_{t,x}[f(X_T)e^{-\int_t^Tk}+\int_t^T(g+ku)e^{-\int_t^sk}ds]$
<!-- YW5zOjA= -->
> $dY=e^{-\int k}\,[(\partial_su+\mathcal Au-ku)ds+\nabla u\cdot\sigma\,dW]$, and the PDE says $\partial_su+\mathcal Au-ku=-g$: the $ku$ term is cancelled by differentiating the discount, so it does not survive. Integrating from $t$ to $T$ and taking expectations (after stopping at the exit of a ball and $T-\epsilon$, then dominated convergence using polynomial growth and moments of $\sup|X|$) gives the formula, with the running cost $g$ discounted up to time $s$. The sign of $g$ follows from $-\partial_tu$ in the terminal-value convention.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Feynman–Kac) and Common pitfalls (sign conventions); Karatzas–Shreve (KS) 4.4.A, 5.7.B

Q: Let $W$ be a one-dimensional Brownian motion from $x$ and $u(t,x)=\mathbb E_x\exp(-\tfrac12\int_0^tW_s^2ds)$, which solves $u_t=\tfrac12u_{xx}-\tfrac{x^2}2u$, $u(0,\cdot)=1$. Substituting $u=A(t)e^{-x^2B(t)/2}$, which ODEs and solution follow?
- $B'=1+B^2$, $A'/A=-B/2$, so $B=\tan t$ and $u=(\cos t)^{-1/2}e^{-x^2\tan t/2}$
- $B'=1-B^2$, $A'/A=-B$, so $B=\tanh t$ and $u=(\cosh t)^{-1}e^{-x^2\tanh t/2}$
- $B'=1-B^2$, $A'/A=-B/2$, so $B=\tanh t$ and $u=(\cosh t)^{-1/2}e^{-x^2\tanh t/2}$
- $B'=\tfrac12(1-B^2)$, $A'/A=-B/2$, so $B=\tanh(t/2)$ and $u=(\cosh\tfrac t2)^{-1}e^{-x^2\tanh(t/2)/2}$
<!-- YW5zOjI= -->
> $u_{xx}=(x^2B^2-B)u$, so $\tfrac12u_{xx}-\tfrac{x^2}2u=(-\tfrac B2+\tfrac{x^2}2(B^2-1))u$, while $u_t=(\tfrac{A'}A-\tfrac{x^2}2B')u$. Matching the $x^2$ and constant terms: $B'=1-B^2$ and $A'/A=-B/2$, with $B(0)=0$, $A(0)=1$: $B=\tanh t$, $A=\exp(-\tfrac12\log\cosh t)=(\cosh t)^{-1/2}$. The $\tan$ version is the wrong-sign potential (it blows up at $\pi/2$, as $\mathbb Ee^{+\frac12\int W^2}$ does). As $t\to\infty$, $u\approx\sqrt2e^{-t/2}e^{-x^2/2}$: survival decays at the ground-state rate $\tfrac12$.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (A closed form to test against) and Self-check 6; Karatzas–Shreve (KS) 4.4.A

Q: Let $W$ be a one-dimensional Brownian motion from $0$, $\Gamma_t=\int_0^t\mathbf 1_{\{W_s>0\}}ds$, $\alpha,\beta>0$, and $z(x)=\mathbb E_x\int_0^\infty e^{-\alpha t-\beta\Gamma_t}dt$, which solves $(\alpha+\beta\mathbf 1_{(0,\infty)})z=\tfrac12z''+1$. Which value of $z(0)$ and which law of $\Gamma_t/t$ are consistent?
- $z(0)=\frac12(\frac1\alpha+\frac1{\alpha+\beta})$, matching $\Gamma_t/t\in\{0,1\}$ with probability $\tfrac12$ each
- $z(0)=\frac1{\alpha+\beta/2}$, matching $\Gamma_t/t\equiv\tfrac12$, by the symmetry of $W$ about $0$
- $z(0)=\frac1{\sqrt{\alpha(\alpha+\beta)}}$, matching $\Gamma_t/t$ uniformly distributed on $(0,1)$, all fractions equally likely
- $z(0)=\frac1{\sqrt{\alpha(\alpha+\beta)}}$, matching $\Gamma_t/t$ with density $\frac1{\pi\sqrt{\theta(1-\theta)}}$
<!-- YW5zOjM= -->
> Solve with bounded $C^1$ solutions: $z=\frac1{\alpha+\beta}+Ae^{-\sqrt{2(\alpha+\beta)}x}$ for $x>0$, $z=\frac1\alpha+Be^{\sqrt{2\alpha}x}$ for $x<0$; matching $z$ and $z'$ at $0$ gives $z(0)=1/\sqrt{\alpha(\alpha+\beta)}$. The arcsine density has $\int_0^1\frac{d\theta}{\pi\sqrt{\theta(1-\theta)}(\alpha+\beta\theta)}=\frac1{\sqrt{\alpha(\alpha+\beta)}}$, so $\mathbb P(\Gamma_t/t\le\theta)=\frac2\pi\arcsin\sqrt\theta$. The uniform law gives $\log(1+\beta/\alpha)/\beta$ instead; "half the time" is the intuitive error the arcsine law refutes; the $\{0,1\}$ law is too extreme.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (One-dimensional form and the arcsine law) and Self-check 5; Karatzas–Shreve (KS) 4.4.B
