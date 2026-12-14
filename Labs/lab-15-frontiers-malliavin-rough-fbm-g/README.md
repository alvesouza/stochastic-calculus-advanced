# Lab 15 - Frontiers: Malliavin weights, rough-path lifts, fractional BM, G-heat equation

> **Unit** - [rules/15_frontiers-malliavin-rough-fbm-g.md](../../rules/15_frontiers-malliavin-rough-fbm-g.md) · deck `Aula/class-15/class-15-frontiers-malliavin-rough-fbm-g.pdf`
> **Language** - Python · **Model course** - no Ivy course with a public schedule covers these; Karatzas G7260/G8263 list Clark–Ocone; Hairer's notes are course notes (course and term not verified)

## Goal
The unit is a menu: **pick two of (a)–(d)**, matching the two topics chosen for the unit, and do only their tasks. Each sub-lab ends in a pass/fail row.

## Setup
- Notebook `Labs/lab-15-frontiers-malliavin-rough-fbm-g/lab-15-frontiers-malliavin-rough-fbm-g.ipynb` (one section per chosen sub-lab).
- Seeded `numpy.random.default_rng(seed)`; `scipy.fft` for (c); `scipy.linalg.solve_banded` for (d).

## (a) Malliavin calculus: a digital-option Delta
GBM $S_T=S_0e^{(r-\sigma^2/2)T+\sigma W_T}$, payoff $\mathbf 1_{\{S_T>K\}}$, $S_0=100$, $K=100$, $r=0$, $\sigma=0.2$, $T=1$. Exact Delta $=\varphi(d_2)/(S_0\sigma\sqrt T)$.
1. **Malliavin weight** (integration by parts, $D_tS_T=\sigma S_T$): $\Delta=\mathbb E\bigl[\mathbf 1_{\{S_T>K\}}\frac{W_T}{S_0\sigma T}\bigr]$. Derive it in the notebook from $\partial_{S_0}\mathbb E f(S_T)=\mathbb E[f(S_T)\,\delta(u)]$.
2. **Pathwise on a smoothed payoff**: replace the indicator by a logistic of width $\eta\in\{2,1,0.5\}$ and differentiate pathwise.
3. **Central finite difference** with common random numbers, bump $h\in\{5,1,0.2\}$.
$10^6$ paths each; report estimate, SE and bias vs exact.

| Check | Pass if |
|---|---|
| (a) agreement | Malliavin, smoothed-pathwise (smallest $\eta$) and FD (smallest $h$) all within 3 SE of the exact Delta |
| (a) no bump bias | Malliavin within 3 SE of exact, while FD at $h=5$ shows a bias $>3$ SE |

## (b) Rough paths: Wong–Zakai and the Lévy area
1. **Wong–Zakai.** For $dX=\sin(X)\circ dW$ (Stratonovich), solve the ODE driven by the piecewise-linear interpolation of $W$ on $n$ points (fine RK4 sub-steps) and compare with the Stratonovich solution computed on a $2^{16}$-step reference (Heun scheme); fit the strong rate for $n=2^4,\dots,2^{10}$.
2. **Non-commutative 2-d example.** $dX^1=dW^1$, $dX^2=X^1\,dW^2$ (Itô). Milstein needs $\int\!\!\int dW^1dW^2$, i.e. the Lévy area $A_{01}=\tfrac12\int(W^1dW^2-W^2dW^1)$. Simulate the area on each coarse step from 64 fine sub-steps; compare Milstein with and without the area against the fine-grid solution.

| Check | Pass if |
|---|---|
| (b) Wong–Zakai | fitted strong rate $\approx0.5$ (in $[0.4,0.6]$) to the Stratonovich solution; the Itô solution of $dX=\sin X\,dW$ is not the limit (the Stratonovich correction $\tfrac12\sin X\cos X\,dt$ separates them; show the gap does not shrink with $n$) |
| (b) Lévy area | Milstein with area: strong order $1.0\pm0.1$; without area: $0.5\pm0.1$ |

## (c) Fractional Brownian motion
1. **Davies–Harte** circulant embedding of fGn with covariance $\rho(k)=\tfrac12(|k+1|^{2H}-2|k|^{2H}+|k-1|^{2H})$; check all eigenvalues $\ge0$; $n=2^{12}$ on $[0,1]$.
2. Covariance check: $\operatorname{Cov}(B^H_s,B^H_t)=\tfrac12(s^{2H}+t^{2H}-|t-s|^{2H})$ on a grid, $10^4$ paths.
3. Hurst by discrete variations: $\hat H=\tfrac12\log_2(V_2/V_1)$ with $V_k=\sum(B^H_{(i+k)/n}-B^H_{i/n})^2$.
4. Realised quadratic variation $\sum(\Delta B^H)^2=n^{1-2H}\cdot(\ldots)\to0$ for $H>\tfrac12$, $\to\infty$ for $H<\tfrac12$: plot vs $n$.

| Check | Pass if |
|---|---|
| (c) exactness | max covariance error $<10^{-2}$ |
| (c) Hurst | $\lvert\hat H-H\rvert\le0.02$ (mean over 100 paths) for $H\in\{0.3,0.5,0.7\}$ |
| (c) QV | fitted log-log slope of realised QV vs $n$ within $\pm0.05$ of $1-2H$ |

## (d) G-expectation: the G-heat equation
$u_t=G(u_{xx})$, $G(a)=\tfrac12(\bar\sigma^2a^+-\underline\sigma^2a^-)$, $\bar\sigma=0.3$, $\underline\sigma=0.1$, $u(0,x)=\varphi(x)$, $t=1$. Implicit scheme with the policy $\sigma^2\in\{\underline\sigma^2,\bar\sigma^2\}$ chosen pointwise by the sign of the discrete $u_{xx}$ (policy iteration until the policy is stable). Estimate the discretisation error by grid halving.
1. Convex $\varphi(x)=x^2$ (or $(x-0.1)^+$): compare with the constant-$\bar\sigma$ heat equation.
2. Non-convex $\varphi(x)=\mathbf 1_{[-0.2,0.2]}(x)$ smoothed, or $\varphi(x)=\sin(5x)$: compare with both constant-$\sigma$ solutions.

| Check | Pass if |
|---|---|
| (d) convex | $\max\lvert u-u^{\bar\sigma}\rvert$ below the discretisation error estimate |
| (d) non-convex | $u-\max(u^{\bar\sigma},u^{\underline\sigma})>10\times$ discretisation error at some $x$ (and $u\ge$ both everywhere up to that error) |

## Deliverable
Notebook sections for the two chosen sub-labs, each with its table and one figure.

## Readings
(a) BHOZ App. A (A.1–A.3, book pp. 273 ff.); Hairer, *Advanced Stochastic Analysis* notes (free, §5 ff.); FH 11.3; FV Ch. 20. (b) FH Ch. 1–5, 8–9 (on disk, 1st ed.; 2nd ed. free); FV Ch. 1–10, 13–14, 17. (c) BHOZ 1.1–1.9, 2.1, 5.1–5.3, 7.1–7.4, App. C (Hurst estimation); FH 10.3. (d) PE Ch. 1–3 (PDF pp. 16–99), Ch. 6, App. C (viscosity solutions).
