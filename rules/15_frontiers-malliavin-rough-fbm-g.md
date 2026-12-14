# Unit 15 - Frontiers: Malliavin calculus, rough paths, fractional BM, G-expectation

> **Class** - 15 (deck: Aula/class-15/class-15-frontiers-malliavin-rough-fbm-g.pdf; lab: Labs/lab-15-frontiers-malliavin-rough-fbm-g/)
> **Format** - Optional menu: pick **two** of (a)–(d) and spend half a unit on each.
> **Main books** - (a) Biagini–Hu–Øksendal–Zhang (BHOZ) App. A (A.1–A.3, classical Malliavin calculus, book pp. 273 ff.); (b) Friz–Hairer, *A Course on Rough Paths*, 1st ed. 2014 (FH) Ch. 1–5 ("Introduction", "The space of rough paths", "Brownian motion as a rough path", "Integration against rough paths", "Stochastic integration and Itô's formula"), Ch. 8 "Solutions to rough differential equations", Ch. 9 "Stochastic differential equations"; (c) BHOZ 1.1–1.9, 2.1, 5.1–5.3, 7.1–7.4, App. C (Hurst estimation); FH 10.3 "Fractional Brownian motion and beyond"; (d) Peng (PE) Ch. 1 "Sublinear Expectations and Risk Measures", Ch. 2 "Law of Large Numbers and Central Limit Theorem Under Probability Uncertainty", Ch. 3 "G-Brownian Motion and Itô's Calculus" (PDF pp. 16–99), Ch. 6 "Capacity and Quasi-surely Analysis for G-Brownian Paths", App. C "Solutions of Parabolic Partial Differential Equation"
> **Other refs** - FH 11.3 "Malliavin calculus for rough differential equations"; Friz–Victoir (FV) Ch. 1–10, 13–14, 17, 20; free: M. Hairer, *Advanced Stochastic Analysis* (Malliavin calculus notes) <https://www.hairer.org/notes/Malliavin.pdf>; Friz–Hairer **2nd ed.** (2020, author-hosted) <https://www.hairer.org/notes/RoughPaths.pdf>. Missing: Nualart (Malliavin).
> **Model course** - No Ivy course with a public schedule covers these. Karatzas G7260/G8263 list Clark–Ocone; Hairer's notes are course notes (course and term not verified).

---
## Learning goals
- (a) Define the Malliavin derivative and Skorokhod integral on Wiener space, prove Clark–Ocone, and use integration by parts for sensitivities.
- (b) Explain why Itô and Stratonovich are two different rough-path lifts; solve RDEs; see Wong–Zakai and Lévy-area numerics.
- (c) Know fBm's covariance, self-similarity and long memory, why it is not a semimartingale for $H\ne\tfrac12$, and how to integrate against it.
- (d) Work with sublinear expectations, the G-normal law and G-BM; read volatility uncertainty off the G-heat equation.

## Key concepts

### (a) Malliavin calculus
**Wiener chaos.** $L^2(\mathcal F^W_T)=\bigoplus_{n\ge0}\mathcal H_n$, $\mathcal H_n$ = closed span of $H_n(W(h))$, $\|h\|=1$ ($H_n$ Hermite);
equivalently multiple Wiener–Itô integrals $I_n(f_n)$, $f_n$ symmetric in $L^2([0,T]^n)$, $\mathbb E[I_n(f)^2]=n!\|f\|^2$.
**Derivative.** For smooth cylindrical $F=\varphi(W(h_1),\dots,W(h_k))$, $D_tF=\sum_i\partial_i\varphi\,h_i(t)$; closable; domain $\mathbb D^{1,2}$.
On chaos: $D_tI_n(f_n)=nI_{n-1}(f_n(\cdot,t))$, so $F\in\mathbb D^{1,2}$ iff $\sum n\,n!\|f_n\|^2<\infty$. Chain rule $D\varphi(F)=\varphi'(F)DF$.
**Skorokhod integral** $\delta$ = adjoint of $D$: $\mathbb E[F\delta(u)]=\mathbb E\int D_tF\,u_tdt$; on adapted $u$ it equals the Itô integral.
**Clark–Ocone.** $F\in\mathbb D^{1,2}$ ⇒ $F=\mathbb EF+\int_0^T\mathbb E[D_tF\mid\mathcal F_t]\,dW_t$ (proof: chaos expansion, or duality + representation of Unit 09).
**Integration by parts for sensitivities.** $\partial_x\mathbb E\,\phi(X^x_T)=\mathbb E[\phi(X^x_T)\,\pi]$ with a Malliavin weight $\pi$ not
involving $\phi'$; for GBM delta, $\pi=W_T/(x\sigma T)$. Works for discontinuous $\phi$ (digitals) where pathwise differentiation fails.

### (b) Rough paths
**$p$-variation and Young.** For $x\in C^{\alpha}$, $y\in C^{\beta}$ with $\alpha+\beta>1$, $\int y\,dx$ exists as a limit of Riemann sums
(Young). BM is only $C^{1/2-}$, so $\alpha+\beta<1$: Young fails.
**Rough path (FH Ch. 2).** For $\alpha\in(\tfrac13,\tfrac12]$, $\mathbf X=(X,\mathbb X)$ with $\mathbb X_{s,t}\in\mathbb R^{d\times d}$ satisfying Chen's relation
$\mathbb X_{s,t}=\mathbb X_{s,u}+\mathbb X_{u,t}+X_{s,u}\otimes X_{u,t}$ and $|\mathbb X_{s,t}|\lesssim|t-s|^{2\alpha}$. Geometric iff $\mathrm{Sym}(\mathbb X_{s,t})=\tfrac12X_{s,t}^{\otimes2}$.
**Brownian lifts (FH Ch. 3).** Itô: $\mathbb X^{\rm It\hat o}_{s,t}=\int_s^tW_{s,r}\otimes dW_r$; Stratonovich: $\mathbb X^{\rm Strat}=\mathbb X^{\rm It\hat o}+\tfrac12(t-s)I$ (geometric). The antisymmetric part is the **Lévy area**.
**Controlled paths and RDEs (FH Ch. 4, 8).** $Y$ is controlled by $X$ if $Y_{s,t}=Y'_sX_{s,t}+O(|t-s|^{2\alpha})$; then $\int Y\,d\mathbf X=\lim\sum(Y_sX_{s,t}+Y'_s\mathbb X_{s,t})$.
RDE $dY=f(Y)d\mathbf X$ has a unique solution for $f\in C^3_b$, and the Itô–Lyons map $\mathbf X\mapsto Y$ is locally Lipschitz in rough-path metric —
the continuity that fails for $W\mapsto$ SDE solution. **Wong–Zakai (FH 9.2):** piecewise-linear approximations of $W$ lift to the Stratonovich rough path, so ODE solutions converge to Stratonovich SDE solutions.
**Davie's scheme (FH 8.7):** $Y_{k+1}=Y_k+f(Y_k)X_{k,k+1}+Df(Y_k)f(Y_k)\mathbb X_{k,k+1}$ — Milstein with the Lévy area.

### (c) Fractional Brownian motion
$B^H$, $H\in(0,1)$: centred Gaussian, $\mathbb E B^H_sB^H_t=\tfrac12(s^{2H}+t^{2H}-|t-s|^{2H})$; self-similar of index $H$; stationary
increments; increments positively (negatively) correlated for $H>\tfrac12$ ($<\tfrac12$); long-range dependence for $H>\tfrac12$
($\sum\rho(n)=\infty$). Paths are $C^{H-}$. **Not a semimartingale** for $H\ne\tfrac12$: $\sum|\Delta B^H|^{2}$ over a grid of mesh $1/n$
behaves like $n^{1-2H}$ → 0 ($H>\tfrac12$, zero QV but infinite variation) or $\infty$ ($H<\tfrac12$); $\sum|\Delta B^H|^{1/H}\to\mathbb E|N|^{1/H}$.
Integration: Wiener integrals for deterministic integrands; pathwise Young integrals for $H>\tfrac12$; Wick–Itô–Skorokhod (BHOZ) for a zero-mean
integral. Finance: pathwise fBm models admit arbitrage (Rogers), unless transaction costs or the Wick integral are used. Exact simulation: Davies–Harte circulant embedding of fractional Gaussian noise.

### (d) G-expectation
**Sublinear expectation (PE Ch. 1)** $\hat{\mathbb E}$: monotone, constant-preserving, subadditive, positively homogeneous; representable as
$\sup_{\theta\in\Theta}E_\theta$ (a family of priors). **G-normal (PE Ch. 2):** for $\underline\sigma\le\overline\sigma$,
$G(a)=\tfrac12(\overline\sigma^2a^+-\underline\sigma^2a^-)$; $X$ is G-normal iff $u(t,x)=\hat{\mathbb E}\varphi(x+\sqrt tX)$ solves the
**G-heat equation** $u_t=G(u_{xx})$ (viscosity sense, PE App. C). For convex $\varphi$, $u$ equals the classical heat solution with $\overline\sigma$;
for concave, with $\underline\sigma$; otherwise strictly above both. **Robust CLT (PE 2.4):** normalised sums of iid-under-uncertainty variables converge to G-normal.
**G-BM and G-Itô (PE Ch. 3):** $\langle B\rangle$ is itself uncertain, with $\underline\sigma^2t\le\langle B\rangle_t\le\overline\sigma^2t$ quasi-surely; Itô's formula
holds with $d\langle B\rangle$ in place of $\sigma^2dt$. Interpretation: superhedging price under volatility uncertainty (Avellaneda–Levy–Parás, Lyons).

**Proofs to write out (pick per chosen half-units).** Clark–Ocone via chaos; $\mathbb X^{\rm Strat}-\mathbb X^{\rm It\hat o}=\tfrac12(t-s)I$; the $n^{1-2H}$ scaling of fBm's QV; monotonicity of $G$ and the convex-payoff reduction.

## Common pitfalls
- Malliavin: $D_tF$ is not $\partial F/\partial W_t$ pointwise; adapted ≠ required for $\delta$ (Skorokhod integrals anticipate).
- Rough paths: forgetting that the lift $\mathbb X$ is extra data; the same $X$ carries many lifts (Itô, Stratonovich, "magnetic").
- Simulating 2-d non-commutative SDEs with Milstein without Lévy area and expecting order 1.
- fBm: applying Itô's formula with $\tfrac12f''\,d\langle B^H\rangle$; for $H>\tfrac12$ the pathwise formula has no second-order term.
- G-expectation: treating $\hat{\mathbb E}$ as linear ($\hat{\mathbb E}[-X]\ne-\hat{\mathbb E}[X]$ in general).

## Code patterns

Davies–Harte exact fractional Gaussian noise.
```python
import numpy as np
def fgn_davies_harte(n, H, rng):
    """n steps of fractional Gaussian noise (unit spacing); scale by n**-H for B^H on [0,1]."""
    k = np.arange(n + 1)
    r = 0.5 * ((k + 1.0)**(2*H) - 2.0*k**(2*H) + np.abs(k - 1.0)**(2*H))
    c = np.concatenate([r, r[-2:0:-1]])                         # circulant first row, length 2n
    lam = np.fft.fft(c).real
    if lam.min() < -1e-10: raise ValueError("embedding not nonnegative definite")
    z = rng.standard_normal(2*n) + 1j * rng.standard_normal(2*n)
    return np.fft.fft(np.sqrt(np.maximum(lam, 0) / (2*n)) * z).real[:n]
```
Hurst by discrete variations: regress $\log$ of the mean of $|B^H_{t+m}-B^H_t|^2$ on $\log m$ for lags $m=1,2,4,\dots$ (slope $2H$).

## Self-check questions
1. Compute the chaos expansion of $e^{W_T}$ and its Malliavin derivative; verify Clark–Ocone.
2. Derive the Malliavin weight for the Black–Scholes digital delta.
3. Verify Chen's relation for $\mathbb X^{\rm It\hat o}$ and compute $\mathbb X^{\rm Strat}-\mathbb X^{\rm It\hat o}$.
4. Why is the SDE solution map not continuous in $W$ for the uniform topology, while the Itô–Lyons map is continuous in rough-path metric?
5. Show that fBm with $H\ne\tfrac12$ is not a semimartingale (use $p$-variation).
6. Solve the G-heat equation for $\varphi(x)=x^2$ and for $\varphi(x)=x^3$; which one is not a constant-$\sigma$ solution?
7. Compare the four frontiers by what replaces Itô's isometry in each.
