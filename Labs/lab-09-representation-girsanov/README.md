# Lab 09 - Girsanov in practice: exact importance sampling, true vs strict-local-martingale densities, representation

> **Unit** - [rules/09_representation-girsanov.md](../../rules/09_representation-girsanov.md) · deck `Aula/class-09/class-09-representation-girsanov.pdf`
> **Language** - Python · **Model course** - CMU 21-880 (Iyer 2013) L12–L13, L17–L18; Karatzas G4153 L24–L25; Karatzas G8263/G7260 (Clark–Ocone)

## Goal
(a) Use a Girsanov drift to estimate a rare Brownian event with no discretisation error. (b) Separate a density process that is a true martingale (Beneš condition) from one that is only a local martingale, and see why the time horizon matters for the Monte Carlo variance. (c) Compute an explicit martingale-representation integrand and check it numerically.

## Setup
- Notebook `Labs/lab-09-representation-girsanov/lab-09-representation-girsanov.ipynb`.
- Seeded `numpy.random.default_rng(seed)`; `scipy.stats.invgauss`, `scipy.stats.norm`.

## Tasks
1. **(a) Exact importance sampling.** Target $p(a)=\mathbb P(\max_{t\le1}W_t>a)=2(1-\Phi(a))$. Under $\mathbb Q$ with $d\mathbb Q/d\mathbb P|_{\mathcal F_t}=e^{aW_t-a^2t/2}$, $W$ is a BM with drift $a$, and the hitting time $\tau_a$ is inverse Gaussian with mean $1$ and shape $a^2$ (in SciPy: `invgauss(mu=1/a**2, scale=a**2)`). Optional stopping on $\mathcal F_{\tau_a\wedge1}$ gives
   $$p(a)=\mathbb E_{\mathbb Q}\bigl[\mathbf 1_{\{\tau_a\le1\}}e^{-aW_{\tau_a}+a^2\tau_a/2}\bigr]=\mathbb E_{\mathbb Q}\bigl[\mathbf 1_{\{\tau_a\le1\}}e^{-a^2+a^2\tau_a/2}\bigr],$$
   which needs only draws of $\tau_a$: no path, no discretisation bias. With $10^6$ draws for $a\in\{1,2,3,4\}$ report the estimate, SE, and the variance-reduction factor $p(1-p)/\widehat{\operatorname{Var}}_{\mathbb Q}$.
2. **(b1) Beneš density, finite variance.** $\theta(x)=x$ has linear growth, so $Z_t=\exp\bigl(\int_0^tW\,dW-\tfrac12\int_0^tW^2ds\bigr)=\exp\bigl(\tfrac12(W_t^2-t)-\tfrac12\int_0^tW^2ds\bigr)$ is a true martingale (Beneš), $\mathbb E Z_T=1$. Use the Cameron–Martin-type formula
   $$\mathbb E\Bigl[\exp\Bigl(\alpha W_T^2-\tfrac{\beta^2}2\int_0^TW_s^2ds\Bigr)\Bigr]=\bigl(\cosh\beta T-\tfrac{2\alpha}\beta\sinh\beta T\bigr)^{-1/2}$$
   (valid while the bracket is positive): $\alpha=\tfrac12,\beta=1$ gives $\mathbb E Z_T=e^{-T/2}(\cosh T-\sinh T)^{-1/2}=1$; $\alpha=1,\beta=\sqrt2$ gives
   $$\mathbb E_{\mathbb P}[Z_T^2]=e^{-T}\bigl(\cosh\sqrt2T-\sqrt2\sinh\sqrt2T\bigr)^{-1/2},$$
   which is infinite once $\tanh(\sqrt2T)\ge1/\sqrt2$, i.e. $T\ge\operatorname{artanh}(1/\sqrt2)/\sqrt2\approx0.623$. **So use $T=0.5$** ($\mathbb E Z_T^2\approx1.449$); at $T=1$ the MC estimator of $\mathbb E Z_T$ has infinite variance and its SE is meaningless (show this: the running SE does not settle). Simulate $10^5$ paths with $2^{10}$ steps, trapezoid rule for $\int W^2$.
3. **(b2) Strict-local-martingale density.** In 3-d with $|x|=1$, $Z_T=|x|/|B_T|$ is a positive local martingale with $Z_0=1$ and (Lab 06) $\mathbb E Z_T=2\Phi(|x|/\sqrt T)-1<1$. Estimate it at $T\in\{0.5,1,2\}$; explain why "$d\mathbb Q=Z_T\,d\mathbb P$" does not define a probability measure.
4. **(c) Representation of $F=W_T^3$.** $\mathbb E[W_T^3\mid\mathcal F_t]=W_t^3+3W_t(T-t)$, and Itô gives $d\bigl(W_t^3+3W_t(T-t)\bigr)=3(W_t^2+T-t)\,dW_t$, so $H_t=3(W_t^2+T-t)$ and $F=\int_0^TH_t\,dW_t$. With $T=1$, compute $F-\sum_jH_{t_j}\Delta W_j$ on grids $n=2^4,\dots,2^{14}$ and fit its $L^2$ slope.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| (a) IS estimate | within 3 SE of $2(1-\Phi(a))$ for every $a\in\{1,2,3,4\}$ | $10^6$ draws |
| (a) variance reduction | factor $>100$ at $a=4$ | $a$ |
| (b1) Beneš, $T=0.5$ | $\lvert\widehat{\mathbb E}Z_T-1\rvert\le3$ SE, with the SE taken from the closed form $\operatorname{Var}Z_T\approx0.449$ (the sample second moment is only reported: $\mathbb E Z_T^4=\infty$ for $T\ge\operatorname{artanh}(\tfrac12)/2\approx0.275$, so its own SE is meaningless) | $T$, grid |
| (b2) strict local martingale | $\widehat{\mathbb E}Z_T$ within 3 SE of $2\Phi(1/\sqrt T)-1$ at each $T$, all $<1$ | $10^6$ draws |
| (c) representation | $L^2$ error slope $-0.5\pm0.1$ in $n$ | grid range |

## Deliverable
Notebook with the IS table, the $T=0.5$ vs $T=1$ running-SE plot for the Beneš density, the 3-d table and the representation-error plot.

## Readings
P: LG 5.4–5.6 (PDF pp. 139–162). S: KS 3.4.D–E, 3.5 (PDF pp. 203–223); ST Ch. 12–13; OK 4.3, 8.6; AR Ch. 9; KL 10.1–10.4; AP 5.1–5.3 (jump case, preview). Exercises: CON Ch. 4 (change of measure, with solutions).
