---
quiz: "Class 12 — Brownian Motion and PDEs: Feynman–Kac and Kolmogorov: foundations"
tags:
  foundations: "Foundations: PDE problems and their probabilistic solutions"
  formal-setup: "Formal setup: regular points and the Cauchy problem"
  conditions: "Conditions a solution must satisfy"
  assumptions: "Assumptions and what breaks without them"
  formal-results: "Formal statements of the theorems"
  empirics: "Numerical verification and testing"
---

## foundations

Q: Let $D\subset\mathbb R^d$ be a bounded open set, $f\in C(\partial D)$, $W$ a $d$-dimensional Brownian motion and $\tau_D$ its exit time from $D$. What is the Dirichlet problem, and what is its probabilistic candidate solution?
- Find $u\in C^2(D)\cap C(\bar D)$ with $\Delta u=0$ in $D$ and $u=f$ on $\partial D$; candidate $u(x)=\mathbb E_xf(W_{\tau_D})$, harmonic in $D$
- Find $u\in C^2(D)\cap C(\bar D)$ with $\Delta u=f$ in $D$ and $u=0$ on $\partial D$; candidate $u(x)=\mathbb E_x\int_0^{\tau_D}f(W_s)ds$, harmonic in $D$
- Find $u\in C^2(\bar D)$ with $\Delta u=0$ in $D$ and $\partial_nu=f$ on $\partial D$; candidate $u(x)=\mathbb E_xf(W_{\tau_D})$, harmonic in $D$
- Find $u\in C^2(D)\cap C(\bar D)$ with $\Delta u=0$ in $D$ and $u=f$ on $\partial D$; candidate $u(x)=f(\mathbb E_xW_{\tau_D})$, harmonic in $D$
<!-- YW5zOjA= -->
> The Dirichlet problem prescribes boundary *values* for a harmonic function; the candidate averages the data over the exit position, $u(x)=\mathbb E_xf(W_{\tau_D})$, harmonic by the strong Markov and mean-value properties. $\mathbb E_x\int_0^{\tau_D}f$ solves the Poisson problem $\tfrac12\Delta u=-f$ with zero data (and is not harmonic); Neumann data correspond to reflected BM. $f(\mathbb E_xW_{\tau_D})$ puts the expectation inside a nonlinear $f$, which is not an average of the data.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Dirichlet problem); Karatzas–Shreve (KS) 4.2.B; Le Gall (LG) 7.2

Q: Let $X$ be a diffusion with generator $\mathcal A$ and Itô coefficients, $k\ge0$, and $f,g$ of polynomial growth. What exactly does the Feynman–Kac theorem assert about the terminal-value problem $-\partial_tu+ku=\mathcal Au+g$, $u(T,\cdot)=f$?
- It asserts existence: the expectation $\mathbb E_{t,x}[f(X_T)e^{-\int_t^Tk}+\int_t^Tg\,e^{-\int_t^sk}ds]$ is always a $C^{1,2}$ solution of the problem
- It asserts both existence and uniqueness of classical solutions, under the sole hypothesis that $k\ge0$ is continuous and bounded
- It asserts uniqueness: any $C^{1,2}$ solution of polynomial growth equals $\mathbb E_{t,x}[f(X_T)e^{-\int_t^Tk}+\int_t^Tg\,e^{-\int_t^sk}ds]$
- It asserts that the expectation solves the problem in the viscosity sense only, with no statement about classical solutions
<!-- YW5zOjI= -->
> The proof starts from a given classical solution $u$ and shows, by Itô and localisation, that it must equal the expectation: it is a representation and hence uniqueness theorem in the polynomial-growth class. Existence of a $C^{1,2}$ solution needs separate PDE hypotheses (uniform ellipticity, Hölder coefficients; KS 5.7.B); the expectation is only a candidate otherwise. That is the pitfall "claiming the probabilistic formula solves the PDE without checking regularity".
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Feynman–Kac) and Common pitfalls; Karatzas–Shreve (KS) 4.4.A, 5.7.B

## formal-setup

Q: Let $D\subset\mathbb R^d$ be open, $z\in\partial D$, $W$ a Brownian motion from $z$, $\tau_D=\inf\{t\ge0:W_t\notin D\}$ and $\sigma_D=\inf\{t>0:W_t\notin D\}$. Which definition of "$z$ is a regular boundary point" is correct?
- $z$ is regular if $\mathbb P_z(\tau_D=0)=1$, i.e. Brownian motion started at $z$ is outside $D$ at time $0$
- $z$ is regular if $\mathbb P_z(\sigma_D=0)=1$; by Blumenthal's 0–1 law this probability is either $0$ or $1$
- $z$ is regular if $\mathbb P_z(\sigma_D<\infty)=1$, i.e. Brownian motion started at $z$ leaves $D$ eventually
- $z$ is regular if $\partial D$ is a $C^1$ hypersurface near $z$; by Blumenthal's 0–1 law this is also necessary
<!-- YW5zOjE= -->
> Regularity asks whether BM from $z$ leaves $D$ *immediately*, with $t>0$ in the infimum; $\{\sigma_D=0\}\in\mathcal F_{0+}$, so Blumenthal makes its probability $0$ or $1$. With $t\ge0$ the condition is trivial since $z\notin D$. Leaving eventually is true for every boundary point of a bounded domain. Smoothness is sufficient (via the Poincaré cone condition), not necessary.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Dirichlet problem); Karatzas–Shreve (KS) 4.2.B–C; Le Gall (LG) 7.2

Q: Let $X$ solve $dX=b(X)dt+\sigma(X)dW$ with generator $\mathcal A$, $k\ge0$, $f$ the terminal data and $T$ the horizon. Which pair correctly matches the two time conventions for the same killed expectation?
- Terminal-value form $-\partial_tu-ku=\mathcal Au$, $u(T,\cdot)=f$; forward form $\partial_tv=\mathcal Av+kv$, $v(0,\cdot)=f$, with $v(\tau,x)=u(T-\tau,x)$
- Terminal-value form $\partial_tu+ku=\mathcal Au$, $u(T,\cdot)=f$; forward form $\partial_tv=\mathcal Av-kv$, $v(0,\cdot)=f$, with $v(\tau,x)=u(\tau,x)$
- Terminal-value form $-\partial_tu+ku=\mathcal Au$, $u(0,\cdot)=f$; forward form $\partial_tv=\mathcal Av-kv$, $v(T,\cdot)=f$, with $v(\tau,x)=u(T-\tau,x)$
- Terminal-value form $-\partial_tu+ku=\mathcal Au$, $u(T,\cdot)=f$; forward form $\partial_tv=\mathcal Av-kv$, $v(0,\cdot)=f$, with $v(\tau,x)=u(T-\tau,x)$
<!-- YW5zOjM= -->
> With $u(t,x)=\mathbb E_{t,x}[f(X_T)e^{-\int_t^Tk}]$, the time to maturity $\tau=T-t$ turns $-\partial_tu+ku=\mathcal Au$ into $\partial_\tau v=\mathcal Av-kv$ with initial data $v(0)=f$; killing always enters as $-k$ on the generator side. Each distractor breaks one piece: the sign of $k$, the identification $v(\tau)=u(\tau)$ without time reversal, or the data placed at the wrong end. This is the rule file's pitfall on sign conventions.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Feynman–Kac) and Common pitfalls (sign conventions); Karatzas–Shreve (KS) 4.4.A

## conditions

Q: Let $D$ be bounded open, $f\in C(\partial D)$ and $u(x)=\mathbb E_xf(W_{\tau_D})$. Which conditions does $u$ satisfy, and when is it the unique solution of the Dirichlet problem?
- $u$ is harmonic and continuous on $\bar D$ for every $D$, and it is unique among all bounded harmonic functions on $D$ with these values
- $u$ is harmonic in $D$, but continuous at boundary points only where $f$ is smooth; uniqueness holds when $f$ is $C^2$ on $\partial D$
- $u$ is harmonic in $D$ and $u(x)\to f(z)$ at regular $z$; if $\partial D$ is regular, $u$ is the unique solution in $C^2(D)\cap C(\bar D)$
- $u$ is harmonic in $D$ and $u(x)\to f(z)$ at each regular $z$; uniqueness in $C^2(D)\cap C(\bar D)$ holds only if $D$ is convex
<!-- YW5zOjI= -->
> Harmonicity in $D$ holds always; boundary continuity holds exactly at regular points (at irregular ones, like the puncture of a punctured disk, $u$ misses the data). If every boundary point is regular, $u\in C(\bar D)$ and any other solution $v$ in $C^2(D)\cap C(\bar D)$ equals $u$ by the maximum principle or by optional stopping of $v(W_{t\wedge\tau_D})$. Convexity is sufficient for regularity (cone condition), not needed for uniqueness; smoothness of $f$ is irrelevant.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Dirichlet problem); Karatzas–Shreve (KS) 4.2.B; Le Gall (LG) 7.2

Q: Let $X$ be a diffusion with generator $\mathcal A$, adjoint $\mathcal A^*$ and transition density $p(t,x,y)$, under smoothness and growth hypotheses (e.g. uniform ellipticity and Hölder coefficients). Which pair of equations does $p$ satisfy?
- Backward: $\partial_tp=\mathcal A_xp$ in the initial point $x$; forward (Fokker–Planck): $\partial_tp=\mathcal A^*_yp$ in the terminal point $y$
- Backward: $\partial_tp=\mathcal A^*_xp$ in the initial point $x$; forward (Fokker–Planck): $\partial_tp=\mathcal A_yp$ in the terminal point $y$
- Backward: $\partial_tp=\mathcal A_yp$ in the terminal point $y$; forward (Fokker–Planck): $\partial_tp=\mathcal A^*_xp$ in the initial point $x$
- Backward: $\partial_tp=-\mathcal A_xp$ in the initial point $x$; forward (Fokker–Planck): $\partial_tp=\mathcal A^*_yp$ in the terminal point $y$
<!-- YW5zOjA= -->
> The backward equation differentiates in the starting point (it is the equation for $u(t,x)=\mathbb E_xf(X_t)$, $u_t=\mathcal Au$); the forward equation evolves the density in the arrival point with the formal adjoint $\mathcal A^*g=\tfrac12\sum\partial_{ij}(a_{ij}g)-\sum\partial_i(b_ig)$. Swapping $\mathcal A$ and $\mathcal A^*$ is the usual slip; the minus sign belongs to the terminal-value convention $-\partial_t u=\mathcal Au$, not to $p(t,x,y)$ in forward time.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Kolmogorov equations); Karatzas–Shreve (KS) 5.7

## assumptions

Q: Let $u$ solve the heat equation $u_t=\tfrac12u_{xx}$ on $(0,T]\times\mathbb R$ with $u(0,\cdot)=0$, and $a,K>0$. What does the growth condition in Tychonoff's theorem buy, and what fails without it?
- It buys existence only; uniqueness of $u\equiv0$ holds for every solution because the heat equation is linear and well posed
- It buys uniqueness only for $t<1/(2a)$; for larger $t$ even solutions with $|u|\le Ke^{ax^2}$ can be non-zero with zero data
- It buys smoothness of $u$; without it a solution can be non-zero only if it is discontinuous at $t=0$, which the data exclude
- It buys uniqueness in the class $|u|\le Ke^{ax^2}$; without a growth bound there are non-zero solutions with zero initial data
<!-- YW5zOjM= -->
> Tychonoff: in the class $|u(t,x)|\le Ke^{a|x|^2}$, the solution with given data is unique (on its interval of definition), so $u\equiv0$. Without a growth bound Tychonoff's counterexample is a genuine, smooth, non-zero solution with zero data: linearity does not give uniqueness on unbounded domains. Nonnegative solutions are unique without a growth bound (Widder). The restriction $t<1/(2a)$ concerns where $\mathbb E_xf(W_t)$ is finite, not where uniqueness holds.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Heat equation) and Common pitfalls; Karatzas–Shreve (KS) 4.3.A–B

Q: Let $u(t,x)=\mathbb E_{t,x}[f(X_T)e^{-\int_t^Tk(X_s)ds}]$ for a diffusion $X$, with $k$ continuous and $f$ of polynomial growth. What do the hypotheses $k\ge0$ and polynomial growth buy in the Feynman–Kac proof?
- $k\ge0$ makes $u$ smooth in $x$, and polynomial growth makes the stochastic integral a true martingale without any localisation
- $k\ge0$ bounds the discount $e^{-\int k}\le1$, and polynomial growth plus moments of $\sup|X|$ give dominated convergence
- $k\ge0$ is only a sign convention, any bounded $k$ working, and polynomial growth makes $u$ bounded, so no limit argument is needed
- $k\ge0$ ensures the killed process survives, and polynomial growth is needed only to make $f(X_T)$ integrable at the single time $T$
<!-- YW5zOjE= -->
> The proof stops at the exit of a ball and at $T-\epsilon$, then lets both go; the integrands are dominated by $C(1+\sup_{s\le T}|X_s|^m)$ times $e^{-\int k}\le1$, and $\mathbb E\sup|X|^m<\infty$ by the Itô moment bounds. With $k<0$ the weight $e^{-\int k}$ can have infinite mean (with $k=-x^2/2$ the closed form becomes $(\cos t)^{-1/2}$, which blows up at $t=\pi/2$). Integrability at $T$ alone does not control the stopped values; the stochastic integral is only a local martingale.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Feynman–Kac; A closed form to test against); Karatzas–Shreve (KS) 4.4.A

## formal-results

Q: Let $D\subset\mathbb R^d$ be bounded open and $z\in\partial D$. Which statement of the Poincaré cone condition is correct?
- If some truncated open cone with vertex $z$ lies outside $D$, then $z$ is regular, so $u(x)=\mathbb E_xf(W_{\tau_D})\to f(z)$ as $x\to z$
- If some truncated open cone with vertex $z$ lies inside $D$, then $z$ is regular, so $u(x)=\mathbb E_xf(W_{\tau_D})\to f(z)$ as $x\to z$
- If $z$ is regular, then some truncated open cone with vertex $z$ lies outside $D$, so the cone condition characterises regularity
- If some truncated open cone with vertex $z$ lies outside $D$, then $z$ is regular in $d=2$ only, as Lebesgue's thorn shows for $d\ge3$
<!-- YW5zOjA= -->
> A cone *outside* $D$ at $z$ is hit immediately by BM from $z$ (by scaling, with probability bounded below at every small time, then Blumenthal), so $\sigma_D=0$ a.s. The condition is sufficient, not necessary (there are regular points with only thin exterior sets), so it does not characterise regularity. Lebesgue's thorn is irregular precisely because its exterior is too thin at the tip to contain a cone; it does not contradict the cone condition in $d\ge3$.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (Dirichlet problem, Poincaré cone condition); Karatzas–Shreve (KS) 4.2.C

Q: Let $W$ be a one-dimensional Brownian motion from $0$ and $\Gamma_t=\int_0^t\mathbf 1_{\{W_s>0\}}ds$ its occupation time of $(0,\infty)$. Which statement of Lévy's arcsine law is correct?
- $\mathbb P(\Gamma_t/t\le\theta)=\frac2\pi\arcsin\theta$ for every $t>0$ and $\theta\in[0,1]$, the law not depending on $t$ by Brownian scaling
- $\mathbb P(\Gamma_t/t\le\theta)\to\frac2\pi\arcsin\sqrt\theta$ only as $t\to\infty$, since for finite $t$ the path has not yet mixed
- $\mathbb P(\Gamma_t/t\le\theta)=\theta$ for every $t>0$ and $\theta\in[0,1]$, the law not depending on $t$ by Brownian scaling
- $\mathbb P(\Gamma_t/t\le\theta)=\frac2\pi\arcsin\sqrt\theta$ for all $t>0$, $\theta\in[0,1]$, the law not depending on $t$ by Brownian scaling
<!-- YW5zOjM= -->
> Scaling $W_{ct}\overset d=\sqrt cW_t$ makes $\Gamma_t/t$ have the same law for all $t$, so the statement is exact at every $t$, not a limit. The law is $\frac2\pi\arcsin\sqrt\theta$, with U-shaped density $\frac1{\pi\sqrt{\theta(1-\theta)}}$: BM tends to spend most of its time on one side. Without the square root one gets a different CDF, with density $\frac2{\pi\sqrt{1-\theta^2}}$, piling mass near $1$ instead of at both ends; the uniform law is the intuitive answer the theorem refutes.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (One-dimensional form and the arcsine law); Karatzas–Shreve (KS) 4.4.B

## empirics

Q: Let $u(x)=\mathbb E_xf(W_{\tau})$ for planar BM in the unit disk, estimated by walk-on-spheres stopped in the $\epsilon$-shell $\{1-|x|\le\epsilon\}$ with $n$ walks, and compared with Poisson-kernel quadrature. How should the error be reported?
- As the Monte Carlo SE only, since walk-on-spheres samples the exit point exactly and has no bias at any $\epsilon>0$
- As an $O(\epsilon)$ shell bias for smooth $f$, shown by varying $\epsilon$, reported separately from the Monte Carlo SE $\sim n^{-1/2}$
- As an $O(\sqrt\epsilon)$ discretisation bias, as in discretely monitored exit times, absorbed into the Monte Carlo SE
- As the quadrature error of the Poisson-kernel reference, since that reference is the only approximate quantity in the comparison
<!-- YW5zOjE= -->
> Walk-on-spheres jumps exactly to uniform points on maximal spheres, but it stops in the shell and projects to the circle, which moves the exit point by at most $\epsilon$: an $O(\epsilon)$ bias for smooth data, deterministic and not visible in the sample SE. The rule file asks to report it separately (vary $\epsilon$) from the $n^{-1/2}$ Monte Carlo error. The $\sqrt h$ bias belongs to discretely monitored time-stepping schemes. The Poisson-kernel quadrature is accurate to near machine precision.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Code patterns and Common pitfalls (walk-on-spheres)

Q: Let $W$ be a Brownian motion from $x$ and $u(t,x)=\mathbb E_x\exp(-\tfrac12\int_0^tW_s^2ds)=(\cosh t)^{-1/2}e^{-x^2\tanh t/2}$. A Monte Carlo estimate approximates $\int_0^tW_s^2ds$ by a Riemann sum with step $h$ on $n$ paths. Which test of the estimator is sound?
- Compare with the closed form within 3 SE at one $h$; the Riemann sum is unbiased because $\mathbb E\int_0^tW_s^2ds$ is matched exactly
- Compare with the closed form at one large $n$ and declare agreement if the relative error is below $1\%$, whatever the SE
- Compare with the closed form within 3 SE, after halving $h$ to show the discretisation bias is below the SE
- Compare two Monte Carlo runs with independent seeds and accept if they agree within 3 SE of their difference
<!-- YW5zOjI= -->
> The exponential of a Riemann sum is biased at order $h$ even where the sum's mean is right (Jensen; the weight is nonlinear in the path), so a $z$-test at one $h$ can reject or pass for the wrong reason. Halving $h$ and seeing the estimate move by less than the SE separates bias from noise; then the closed form is a sharp reference. Two runs at the same $h$ share the bias, so their agreement tests nothing; a fixed relative tolerance ignores the sample size.
> Ref: rules/12_pde-feynman-kac-kolmogorov.md, Key concepts (A closed form to test against) and Common pitfalls
