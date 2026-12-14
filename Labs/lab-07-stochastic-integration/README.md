# Lab 07 - Riemann sums for $\int W\,dW$ and the isometry for a stopped integrand

> **Unit** - [rules/07_stochastic-integration.md](../../rules/07_stochastic-integration.md) · deck `Aula/class-07/class-07-stochastic-integration.pdf`
> **Language** - Python · **Model course** - CMU 21-880 (Iyer 2013) L8–L10, L12 (Stratonovich); Karatzas G4153 L22; Princeton MAT 486, Oct 6–16

## Goal
The value of a stochastic integral depends on where the integrand is evaluated: left (Itô), midpoint (Stratonovich) and right sums of $\int_0^1W\,dW$ converge to three different limits. Then check the Itô isometry for a progressive integrand that is stopped at a hitting time.

## Setup
- Notebook `Labs/lab-07-stochastic-integration/lab-07-stochastic-integration.ipynb`.
- Seeded `numpy.random.default_rng(seed)`; $T=1$; grids $n=2^m$, $m=4,\dots,14$, all sums computed on the same paths by subsampling a $2^{14}$-step path. "Midpoint" means $\tfrac12(W_{t_j}+W_{t_{j+1}})$ (trapezoid); the true midpoint $W_{(t_j+t_{j+1})/2}$ gives the same limit; try both.

## Tasks
1. **Three limits.** For $10^4$ paths compute
   $L_n=\sum W_{t_j}\Delta_j$, $C_n=\sum\tfrac12(W_{t_j}+W_{t_{j+1}})\Delta_j$, $R_n=\sum W_{t_{j+1}}\Delta_j$, $\Delta_j=W_{t_{j+1}}-W_{t_j}$.
   Algebra: $C_n=\tfrac12W_1^2$ exactly; $L_n=\tfrac12(W_1^2-Q_n)$, $R_n=\tfrac12(W_1^2+Q_n)$ with $Q_n=\sum\Delta_j^2$. Hence $\|L_n-\tfrac12(W_1^2-1)\|_2=\tfrac12\sqrt{2/n}$. Measure the $L^2$ errors against $(W_1^2-1)/2$, $W_1^2/2$, $(W_1^2+1)/2$ and fit slopes in $n$. (For the true-midpoint sum the error is not zero; report its slope too.)
2. **Martingale or not.** Show $\mathbb E L_n=0$ while $\mathbb E R_n=1$ (within 3 SE); explain which sum is a martingale transform.
3. **Isometry with stopping.** Let $\tau=\inf\{t:W_t=0.5\}\wedge1$ and $H_t=\sin(W_t)\mathbf 1_{\{t\le\tau\}}$ (progressive, bounded). With $n=2^{12}$ steps and $10^5$ paths (monitor $\tau$ on the grid), estimate $\mathbb E[(H\cdot W)_1^2]$ and $\mathbb E\int_0^1H_t^2dt$, and the SE of their difference (use the paired differences on the same paths).
4. **Stratonovich conversion.** For $f(x)=\sin x$, check pathwise $\int f(W)\circ dW=\int f(W)\,dW+\tfrac12\int f'(W)\,dt$ and $\int f(W)\circ dW=F(W_1)$ with $F=-\cos+1$ ($L^2$ error vs $n$).

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| (a) left sum | $L^2$ error vs $(W_1^2-1)/2$: fitted slope $-0.5\pm0.05$ in $n$ | $m$ range, $10^4$ paths |
| (a) right sum | $L^2$ error vs $(W_1^2+1)/2$: slope $-0.5\pm0.05$ | same |
| (a) midpoint | trapezoid sum equals $W_1^2/2$ to $10^{-12}$; true-midpoint $L^2$ error slope $-0.5\pm0.05$ | same |
| (c) isometry | $\lvert\widehat{\mathbb E}[(H\cdot W)_1^2]-\widehat{\mathbb E}\int H^2dt\rvert\le3$ SE (paired) | seed, $n$ |

## Deliverable
Notebook with the convergence plot of the three sums, the mean table, the isometry table and the Stratonovich conversion check.

## Readings
P: LG 5.1 (PDF pp. 109–124). S: KS 3.2 (PDF pp. 152–170); SP Ch. 14–15; ST Ch. 6–7; OK 3.1–3.3 (PDF pp. 52–73); KU 2.3 (scan); FH 5.1–5.2 (rough-path view, optional).
