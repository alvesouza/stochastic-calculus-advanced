---
quiz: "Class 15 — Frontiers: Malliavin, Rough Paths, fBm, G-Expectation: foundations"
tags:
  foundations: "Foundations: what each frontier changes in Itô theory"
  formal-setup: "Formal setup: rough paths and the Malliavin derivative"
  conditions: "Conditions: Young integration and sublinear expectations"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal statements: Clark–Ocone and fBm"
  empirics: "Numerical verification by simulation and testing"
---

## foundations

Q: Itô calculus rests on a Brownian motion $W$, one probability measure $\mathbb P$, adapted integrands, and integrals defined as $L^2(\mathbb P)$ limits. Which statement correctly says which of these each frontier relaxes?
- (a) Malliavin drops the Brownian driver $W$; (b) rough paths drop adaptedness; (c) fBm drops the single measure $\mathbb P$; (d) G-expectation drops the $L^2(\mathbb P)$ definition of integrals
- (a) Malliavin drops the single measure $\mathbb P$; (b) rough paths drop the semimartingale driver; (c) fBm drops adaptedness; (d) G-expectation drops the $L^2(\mathbb P)$ definition of integrals
- (a) Malliavin drops the $L^2(\mathbb P)$ limits; (b) rough paths drop the single measure $\mathbb P$; (c) fBm drops adaptedness; (d) G-expectation drops the Brownian driver, keeping $\mathbb P$
- (a) Malliavin drops adaptedness; (b) rough paths drop $L^2(\mathbb P)$ limits for pathwise ones; (c) fBm drops the semimartingale driver; (d) G-expectation drops the single $\mathbb P$
<!-- YW5zOjM= -->
> The Skorokhod integral $\delta=D^*$ integrates anticipating processes and reduces to Itô on adapted ones; rough paths define $\int Y\,d\mathbf X$ path by path once $\mathbb X$ is given; $B^H$ for $H\ne\tfrac12$ is not a semimartingale; $\hat{\mathbb E}=\sup_\theta E_\theta$ replaces one prior by a family. The other matchings swap these roles; Malliavin calculus still lives on Wiener space with one $\mathbb P$.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Learning goals, Key concepts (a)–(d), Self-check question 7 (deck: "Motivation 3: beyond semimartingales and beyond one probability")

Q: In Itô theory the isometry $\mathbb E(\int u\,dW)^2=\mathbb E\int u^2dt$ is the tool that makes the integral exist. Which list correctly names the tool that does this job in each frontier?
- (a) the $L^2$ isometry for adapted $u$ only; (b) Chen's relation alone; (c) the Itô isometry with $d\langle B^H\rangle$; (d) the isometry under each prior $E_\theta$ separately
- (a) duality $\mathbb E[F\delta(u)]=\mathbb E\int D_tF\,u_tdt$, chaos isometry $n!\|f\|^2$; (b) the sewing lemma; (c) Young's estimate for $H>\tfrac12$; (d) the G-heat equation
- (a) duality $\mathbb E[F\delta(u)]=\mathbb E\int D_tF\,u_tdt$, chaos isometry $\|f\|^2$; (b) Young's estimate for all $\alpha$; (c) the sewing lemma for all $H$; (d) linearity of $\hat{\mathbb E}$
- (a) the chain rule $D\varphi(F)=\varphi'(F)DF$ alone; (b) the sewing lemma with $|\mathbb X_{s,t}|\lesssim|t-s|^{\alpha}$; (c) the Itô isometry with $d\langle B^H\rangle$; (d) the G-heat equation
<!-- YW5zOjE= -->
> Duality defines $\delta$ and the chaos isometry carries the factor $n!$; the sewing lemma turns the local expansion $Y_sX_{s,t}+Y'_s\mathbb X_{s,t}$ into an integral because of the $2\alpha$ bound; for fBm with $H>\tfrac12$ Young integration works pathwise; under uncertainty the sup over priors is computed by the G-heat PDE. fBm has no useful $\langle B^H\rangle$ (zero or infinite), and $\hat{\mathbb E}$ is not linear.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (a)–(d), Self-check question 7 (deck: "The sewing lemma (FH Lemma 4.2)", "$D$ and $\delta$ in chaos coordinates")

## formal-setup

Q: Fix $\alpha\in(\tfrac13,\tfrac12]$ and a path $X:[0,T]\to\mathbb R^d$ with $X_{s,t}=X_t-X_s$. Which is the definition of an $\alpha$-Hölder rough path $\mathbf X=(X,\mathbb X)$, $\mathbb X_{s,t}\in\mathbb R^{d\times d}$?
- $|X_{s,t}|\lesssim|t-s|^\alpha$, $|\mathbb X_{s,t}|\lesssim|t-s|^{2\alpha}$, and Chen's relation $\mathbb X_{s,t}=\mathbb X_{s,u}+\mathbb X_{u,t}+X_{s,u}\otimes X_{u,t}$ for $s\le u\le t$
- $|X_{s,t}|\lesssim|t-s|^\alpha$, $|\mathbb X_{s,t}|\lesssim|t-s|^{\alpha}$, and Chen's relation $\mathbb X_{s,t}=\mathbb X_{s,u}+\mathbb X_{u,t}+X_{s,u}\otimes X_{u,t}$ for $s\le u\le t$
- $|X_{s,t}|\lesssim|t-s|^\alpha$, $|\mathbb X_{s,t}|\lesssim|t-s|^{2\alpha}$, and additivity $\mathbb X_{s,t}=\mathbb X_{s,u}+\mathbb X_{u,t}$ for $s\le u\le t$, as for an integral
- $|X_{s,t}|\lesssim|t-s|^\alpha$, $|\mathbb X_{s,t}|\lesssim|t-s|^{2\alpha}$, Chen's relation, and $\mathrm{Sym}(\mathbb X_{s,t})=\tfrac12X_{s,t}^{\otimes2}$ for every $s\le t$
<!-- YW5zOjA= -->
> $\mathbb X$ plays the role of $\int_s^tX_{s,r}\otimes dX_r$; Chen's relation is what that iterated integral satisfies (it is not additive: the cross term $X_{s,u}\otimes X_{u,t}$ appears), and the $2\alpha$ bound is what makes the sewing lemma work for $3\alpha>1$. The symmetric-part condition defines the smaller class of geometric rough paths; the Itô lift violates it and is still a rough path.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (b) Rough path; Friz–Hairer (FH) Ch. 2 "The space of rough paths" (deck: "Rough paths and Chen's relation (FH Def.~2.1)")

Q: On Wiener space over $[0,T]$, with $W(h)=\int_0^Th\,dW$ for $h\in L^2[0,T]$, which is the correct definition of the Malliavin derivative and its domain $\mathbb D^{1,2}$, including the chaos criterion for $F=\sum_nI_n(f_n)$?
- For every $F\in L^2$, $D_tF=\partial F/\partial W_t$ pathwise; $\mathbb D^{1,2}$ is all of $L^2(\mathcal F_T)$, and on chaos $D_tI_n(f_n)=I_{n-1}(f_n(\cdot,t))$
- For $F=\varphi(W(h_1),\dots,W(h_k))$ smooth, $D_tF=\sum_i\partial_i\varphi\,h_i(t)$; $\mathbb D^{1,2}$ is the closure, and $F\in\mathbb D^{1,2}$ iff $\sum_nn!\|f_n\|^2<\infty$
- For $F=\varphi(W(h_1),\dots,W(h_k))$ smooth, $D_tF=\sum_i\partial_i\varphi\,h_i(t)$; $\mathbb D^{1,2}$ is the closure, and $F\in\mathbb D^{1,2}$ iff $\sum_nn\,n!\|f_n\|^2<\infty$
- For $F=\varphi(W(h_1),\dots,W(h_k))$ adapted, $D_tF=\sum_i\partial_i\varphi\,h_i(t)\mathbf 1_{t\le s}$; $\mathbb D^{1,2}$ is the closure, and $F\in\mathbb D^{1,2}$ iff $\sum_nn\,n!\|f_n\|^2<\infty$
<!-- YW5zOjI= -->
> $D$ is defined on smooth cylindrical functionals and extended by closability; since $D_tI_n(f_n)=nI_{n-1}(f_n(\cdot,t))$, $\mathbb E\|DF\|^2=\sum n\,n!\|f_n\|^2$, which must be finite. $\sum n!\|f_n\|^2<\infty$ is just $F\in L^2$, a strictly larger set (e.g. $\mathbf 1_{\{W_T>0\}}\notin\mathbb D^{1,2}$). $D_tF$ is not a pointwise partial derivative, and no adaptedness is required.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (a) Derivative, Common pitfalls; BHOZ App. A (deck: "The Malliavin derivative on $\mathcal S$", "Consequences: product rule, closability, $\D^{1,2}$")

## conditions

Q: Let $x\in C^\alpha$ and $y\in C^\beta$ on $[0,T]$ (Hölder exponents $\alpha,\beta\in(0,1]$). Which is the condition for the Young integral $\int y\,dx$ to exist as a limit of Riemann sums, and what does it say about Brownian motion?
- $\alpha+\beta\ge1$; for $W\in C^{1/2-}$ the sum of exponents can be taken equal to $1$, so $\int W\,dW$ exists pathwise as a Young integral
- $\alpha+\beta>1$; for $W\in C^{1/2-}$ the sum of exponents is below $1$, so $\int W\,dW$ is not a Young integral and needs extra data (a lift)
- $\alpha\beta>\tfrac14$; for $W\in C^{1/2-}$ the product of exponents is below $\tfrac14$, so $\int W\,dW$ is not a Young integral and needs a lift
- $\max(\alpha,\beta)>\tfrac12$; for $W\in C^{1/2-}$ neither exponent exceeds $\tfrac12$, so $\int W\,dW$ is not a Young integral and needs a lift
<!-- YW5zOjE= -->
> Young's condition is strict, $\alpha+\beta>1$; Brownian paths are $\alpha$-Hölder only for $\alpha<\tfrac12$, so $\int W\,dW$ has $\alpha+\beta<1$ and Riemann sums depend on the evaluation point (Itô vs Stratonovich), which is why the second level $\mathbb X$ must be supplied. The boundary case $\alpha+\beta=1$ fails, and neither a product nor a max condition is the theorem.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (b) $p$-variation and Young; Friz–Hairer (FH) Ch. 4 "Integration against rough paths" (deck: "H\"older regularity and Young integration (FH \S4.1)")

Q: Which list of properties defines a sublinear expectation $\hat{\mathbb E}$ on a space of random variables (Peng), and which representation follows?
- Monotone, constant-preserving, additive, positively homogeneous; representable as $\hat{\mathbb E}=E_\theta$ for a single prior $\theta$
- Monotone, constant-preserving, subadditive, positively homogeneous; representable as $\hat{\mathbb E}=\inf_{\theta\in\Theta}E_\theta$ for priors $\Theta$
- Monotone, constant-preserving, subadditive, positively homogeneous; representable as $\hat{\mathbb E}=\sup_{\theta\in\Theta}E_\theta$ for priors $\Theta$
- Monotone, constant-preserving, convex, translation-invariant; representable as $\hat{\mathbb E}=\sup_{\theta\in\Theta}(E_\theta-c(\theta))$ with a penalty $c$
<!-- YW5zOjI= -->
> Subadditivity and positive homogeneity make $\hat{\mathbb E}$ a supremum of linear expectations over a family of priors, the worst-case (upper) expectation; the infimum would be superadditive. Additivity gives back ordinary expectation; the penalised form describes convex (not sublinear) risk measures, which drop positive homogeneity.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (d) Sublinear expectation; Peng (PE) Ch. 1 "Sublinear Expectations and Risk Measures" (deck: "Sublinear expectations (Peng Def.~1.1.1, Thm.~1.2.1)")

## assumptions

Q: The rough differential equation $dY=f(Y)\,d\mathbf X$ is posed for an $\alpha$-Hölder rough path $\mathbf X$, $\alpha\in(\tfrac13,\tfrac12]$. What does the assumption $f\in C^3_b$ buy, and what fails when one instead tries to solve $dY=f(Y)\,dW$ continuously in $W$ alone?
- A unique solution and a locally Lipschitz map $\mathbf X\mapsto Y$ in rough-path metric; $W\mapsto Y$ is not uniformly continuous (piecewise-linear $W^n$ give Stratonovich)
- A unique solution and global Lipschitz continuity of $\mathbf X\mapsto Y$ in the uniform metric; $W\mapsto Y$ is continuous in the uniform topology, so smooth approximations give the Itô solution
- A unique solution and local Lipschitz continuity of $\mathbf X\mapsto Y$ in rough-path metric; $W\mapsto Y$ is also continuous in the uniform topology, so the lift adds no information
- Existence only, without uniqueness; $W\mapsto Y$ is not continuous in the uniform topology, so the Itô–Lyons map must be defined by a Monte Carlo limit
<!-- YW5zOjA= -->
> With $f\in C^3_b$ the Itô–Lyons map is well defined and locally Lipschitz in the rough-path metric, which includes $\mathbb X$. Without the lift, two sequences converging uniformly to the same $W$ can give different limits; Wong–Zakai shows piecewise-linear approximations lift to the Stratonovich rough path, so the ODE solutions converge to the Stratonovich solution, not the Itô one.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (b) Controlled paths and RDEs, Wong–Zakai, Self-check question 4; Friz–Hairer (FH) Ch. 8, 9.2 (deck: "Rough differential equations and Wong--Zakai")

Q: The Malliavin-weight formula $\partial_x\mathbb E\phi(X^x_T)=\mathbb E[\phi(X^x_T)\pi]$ is used for Black–Scholes digitals, $X^x_T=x\exp((r-\tfrac12\sigma^2)T+\sigma W_T)$. Which assumptions does it use, and what do they buy over pathwise differentiation?
- $\phi$ Lipschitz and $\sigma>0$; this buys an unbiased estimator, while pathwise differentiation $\mathbb E[\phi'(X_T)X_T/x]$ is biased for Lipschitz $\phi$
- $\phi\in C^1_b$ and $X_T\in\mathbb D^{1,2}$; this buys a lower-variance estimator, while pathwise differentiation fails for $\phi\in C^1_b$
- $\phi$ bounded measurable, $X_T\in\mathbb D^{1,2}$, $\sigma=0$; this buys a weight with no $\phi'$, while pathwise differentiation needs $\phi'$ to exist
- $\phi$ bounded measurable, $X_T\in\mathbb D^{1,2}$ and $\int_0^TD_tX_T\,dt\ne0$ ($\sigma>0$); this buys a weight with no $\phi'$, so digitals are allowed
<!-- YW5zOjM= -->
> Integration by parts moves the derivative from $\phi$ to the weight $\pi=W_T/(x\sigma T)$; this needs $X_T$ Malliavin-differentiable and non-degenerate ($\int D_tX_Tdt=\sigma TX_T\ne0$), but only boundedness and measurability of $\phi$. For smooth or Lipschitz $\phi$ pathwise differentiation is fine (and usually has lower variance); the gain is for discontinuous payoffs. With $\sigma=0$ the weight is undefined.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (a) Integration by parts for sensitivities (deck: "Sensitivity by integration by parts", "Example 1 (a): a digital sensitivity by Malliavin weight")

## formal-results

Q: Let $W$ be a standard Brownian motion on $[0,T]$ with filtration $(\mathcal F_t)$. Which is the correct statement of the Clark–Ocone theorem?
- For every $F\in L^2(\mathcal F_T)$, $F=\mathbb EF+\int_0^T\mathbb E[D_tF\mid\mathcal F_t]\,dW_t$, the Malliavin derivative existing for every square-integrable functional
- For every $F\in\mathbb D^{1,2}$, $F=\mathbb EF+\int_0^TD_tF\,dW_t$, the integrand being the Malliavin derivative itself, read as a Skorokhod integral
- For every $F\in\mathbb D^{1,2}$ measurable w.r.t. $\mathcal F_T$, $F=\mathbb EF+\int_0^T\mathbb E[D_tF\mid\mathcal F_t]\,dW_t$, an Itô integral of the predictable projection
- For every $F\in\mathbb D^{1,2}$ measurable w.r.t. $\mathcal F_T$, $F=\mathbb EF+\int_0^T\mathbb E[D_tF\mid\mathcal F_t]\circ dW_t$, a Stratonovich integral of the projection
<!-- YW5zOjI= -->
> The hypothesis is $F\in\mathbb D^{1,2}$; then the integrand of the representation theorem is identified as the predictable projection of $DF$, and the integral is Itô's. For $F\in L^2$ only, the representation still exists (Class 09) but the formula is not available; $\int D_tF\,dW_t$ as a Skorokhod integral is a different object (for $F=W_T^3$ it would not even have the right mean structure); the Stratonovich version adds a spurious correction.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (a) Clark–Ocone; BHOZ App. A (deck: "Clark--Ocone theorem")

Q: Let $B^H$ be a fractional Brownian motion with $H\in(0,1)$ and $V^p_n=\sum_{k<n}|B^H_{(k+1)/n}-B^H_{k/n}|^p$ on $[0,1]$. Which is the correct statement about the semimartingale property, with the reason?
- For $H\ne\tfrac12$, $B^H$ is not a semimartingale: $V^{1/H}_n\to\mathbb E|N|^{1/H}$, so $V^2_n\to0$ with infinite variation if $H>\tfrac12$ and $V^2_n\to\infty$ if $H<\tfrac12$
- For $H>\tfrac12$ only, $B^H$ is not a semimartingale: $V^{1/H}_n\to\mathbb E|N|^{1/H}$, so $V^2_n\to0$; for $H<\tfrac12$, $V^2_n\to\infty$, which a semimartingale can have
- For $H\ne\tfrac12$, $B^H$ is not a semimartingale: $V^{2}_n\to\mathbb E|N|^{2}$, so its quadratic variation is $1$ while its covariance is not that of Brownian motion
- For $H<\tfrac12$ only, $B^H$ is not a semimartingale: $V^{1/H}_n\to\mathbb E|N|^{1/H}$, so $V^2_n\to\infty$; for $H>\tfrac12$, zero QV makes it of finite variation
<!-- YW5zOjA= -->
> The $1/H$-variation is finite and nonzero; a continuous semimartingale has finite QV and, if its QV vanishes, finite variation. For $H>\tfrac12$ zero QV coexists with infinite variation (paths only $C^{H-}$), and for $H<\tfrac12$ the QV is infinite; both are impossible. Zero QV does not imply finite variation, which is the flaw in the last option; $V^2_n$ converges to $1$ only at $H=\tfrac12$.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (c), Self-check question 5; BHOZ 1.8 (deck: "Consequence: fBm is not a semimartingale for $H\ne\frac12$")

## empirics

Q: Fractional Gaussian noise is simulated by Davies–Harte circulant embedding and the Hurst index is estimated by discrete variations. Which verification design is the course's?
- Check that the sample mean of increments is $0$; regress $\log\frac1N\sum|B^H_{t+m}-B^H_t|^2$ on $\log m$ and read $H$ from the slope; threat: Monte Carlo noise only
- Check the embedding eigenvalues are $\ge0$; regress $\log\frac1N\sum|B^H_{t+m}-B^H_t|^2$ on $\log m$ and read $2H-1$ from the slope; threats: trends and short samples
- Check the embedding eigenvalues are $\ge0$; estimate $H$ from the realised quadratic variation, which is $1$ for every $H$; threats: trends and short samples
- Check eigenvalues $\ge0$ and covariance $z$-scores; regress $\log\frac1N\sum|B^H_{t+m}-B^H_t|^2$ on $\log m$, slope $2H$; threats: short samples, trends
<!-- YW5zOjM= -->
> Nonnegative circulant eigenvalues make the method exact, which is then confirmed by $z$-scores of empirical covariances; $\mathbb E|B^H_{t+m}-B^H_t|^2=m^{2H}$ makes the log–log slope $2H$. The usual biases are short samples, trends and discretised continuous-time data. The QV is not $1$ for $H\ne\tfrac12$ (it scales like $n^{1-2H}$), and a zero mean checks nothing about $H$.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Code patterns (Davies–Harte; Hurst by discrete variations) (deck: "Code 2: exact fBm by Davies--Harte, Hurst by discrete variations", "Numerical verification (c): fractional BM")

Q: The G-heat equation $u_t=G(u_{xx})$, $G(a)=\tfrac12(\overline\sigma^2a^+-\underline\sigma^2a^-)$, is solved numerically for a payoff $\varphi$ that is neither convex nor concave. Which verification approach is valid?
- Run Monte Carlo under constant volatilities $\underline\sigma$ and $\overline\sigma$ and take the larger price; for any $\varphi$ this equals $u$ since the worst case is a constant volatility
- Use a monotone explicit finite-difference scheme, halve the grid to estimate grid error, and only then claim $u$ lies strictly above both constant-$\sigma$ prices
- Use any consistent finite-difference scheme, monotone or not, since consistency and stability imply convergence to the viscosity solution of every fully nonlinear PDE
- Use a monotone explicit finite-difference scheme on a single fine grid and compare with the larger constant-$\sigma$ Monte Carlo price, which bounds $u$ from above
<!-- YW5zOjE= -->
> A sup over infinitely many volatility paths is a PDE, not a Monte Carlo average; for non-convex, non-concave $\varphi$ the optimal volatility switches with the sign of $u_{xx}$, so $u$ is strictly above both constant-$\sigma$ prices, which are lower bounds, not upper ones. Monotone schemes converge to the viscosity solution (non-monotone ones can converge to a wrong one), and halving the grid is how grid error is separated from a real gap.
> Ref: rules/15_frontiers-malliavin-rough-fbm-g.md, Key concepts (d) G-normal (deck: "Code 3: the $G$-heat equation by explicit finite differences", "Numerical verification: how each frontier is tested, and the threats")
