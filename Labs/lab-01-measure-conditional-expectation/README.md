# Lab 01 - Conditional expectation as an $L^2$ projection on dyadic σ-algebras

> **Unit** - [rules/01_measure-conditional-expectation.md](../../rules/01_measure-conditional-expectation.md) · deck `Aula/class-01/class-01-measure-conditional-expectation.pdf`
> **Language** - Python · **Model course** - Karatzas G4153, L1 ("conditional expectations and probabilities; least-squares prediction"); CMU 21-880 (Geng 2017) §3.1; Columbia STAT GR6302 (Nutz 2024), "conditional distributions and expectations"

## Goal
Make the definition of $\mathbb E[X\mid\mathcal G]$ concrete. On $([0,1),\mathcal B,\text{Leb})$ with $U(\omega)=\omega$, let
$\mathcal F_n=\sigma\{[k2^{-n},(k+1)2^{-n}):0\le k<2^n\}$. For $X=f(U)$,
$$
\mathbb E[X\mid\mathcal F_n]=\sum_{k=0}^{2^n-1}\Bigl(2^n\!\int_{k2^{-n}}^{(k+1)2^{-n}}f(u)\,du\Bigr)\mathbf 1_{[k2^{-n},(k+1)2^{-n})}(U).
$$
Check the orthogonality that defines it, its $L^2$ rate of convergence (a preview of martingale convergence), and the Radon–Nikodým density of a Gaussian shift.

## Setup
- Notebook `Labs/lab-01-measure-conditional-expectation/lab-01-measure-conditional-expectation.ipynb` (`/lab-init` defaults to `Notebooks/<slug>/`; point it at this directory).
- Functions: Lipschitz $f_1(u)=\sin(2\pi u)$, $f_2(u)=u^2$; non-Lipschitz $f_3(u)=\sqrt u$ (for comparison only).
- Seeded `numpy.random.default_rng(seed)`; cell averages by `scipy.integrate.quad` or Gauss–Legendre per cell.

## Tasks
1. **Projection.** Implement `cond_exp(f, n)` returning the $2^n$ cell averages. Verify the tower property $\mathbb E[\mathbb E[X\mid\mathcal F_{n+1}]\mid\mathcal F_n]=\mathbb E[X\mid\mathcal F_n]$ exactly (to $10^{-12}$).
2. **Orthogonality (MC).** Draw 20 random $\mathcal F_n$-measurable $Z=\sum_k z_k\mathbf 1_{I_k}(U)$ ($z_k$ i.i.d. $N(0,1)$, fixed per $Z$), $n=6$. With $10^6$ draws of $U$ estimate $\mathbb E[(X-\mathbb E[X\mid\mathcal F_n])Z]$ and its standard error.
3. **$L^2$ rate (quadrature, no MC).** For $n=1,\dots,14$ compute $e_n=\|X-\mathbb E[X\mid\mathcal F_n]\|_2=\bigl(\sum_k\int_{I_k}(f-\bar f_k)^2du\bigr)^{1/2}$ by quadrature. Fit the slope of $\log e_n$ against $\log 2^{-n}$. For $C^1$ $f$ the heuristic is $e_n\approx 2^{-n}\|f'\|_2/\sqrt{12}$; compare.
4. **Radon–Nikodým.** With $P=N(0,1)$, $Q=N(\mu,1)$, $\frac{dQ}{dP}(x)=e^{\mu x-\mu^2/2}$. For $\mu\in\{0.5,1,2\}$ estimate $\mathbb E_P[dQ/dP]$ and $\mathbb E_P[\frac{dQ}{dP}g]$ vs $\mathbb E_Q[g]$ for $g(x)=x$ with $10^6$ draws.
5. **Variance warning.** Report $\operatorname{Var}_P(dQ/dP)=e^{\mu^2}-1$ and show the SE grows with $\mu$ (why importance weights degrade).

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| (a) orthogonality | $\lvert\widehat{\mathbb E}[(X-\mathbb E[X\mid\mathcal F_n])Z]\rvert\le 3$ SE for at least 19 of the 20 $Z$ (each test has a 0.27% false-alarm rate) | seed, $10^6$ draws |
| (b) $L^2$ rate | fitted slope of $\log e_n$ vs $\log 2^{-n}$ is $1\pm0.1$ for $f_1,f_2$ | quadrature accuracy, $n\le14$ |
| (c) RN density | $\lvert\widehat{\mathbb E}_P[dQ/dP]-1\rvert\le3$ SE for each $\mu$ | seed, $\mu$ |

## Deliverable
Notebook with the tower-property check, the orthogonality table, the log-log plot of $e_n$ (with $f_3$ shown for contrast) and the RN table.

## Readings
P: SMIM Ch. 3–6, 8–14, 20, 22, 27. S: RE Ch. 1–6, 10.1–10.3 (+ RES); CI I.1–I.6, II.1–II.5, IV.1–IV.4; LG App. A1 (monotone class lemma, PDF p. 272); OK App. B–C.
