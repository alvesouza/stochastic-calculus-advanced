# Lab 11 - Generators, speed measure and scale function from exact transitions

> **Unit** - [rules/11_markov-generators-martingale-problem.md](../../rules/11_markov-generators-martingale-problem.md) · deck `Aula/class-11/class-11-markov-generators-martingale-problem.pdf`
> **Language** - Python · **Model course** - CMU 21-880 (Iyer 2013) L21–L22; Columbia STAT GR6302 (Nutz 2024), "introduction to Markov processes, diffusions"; Oxford C8.2 2020-21 synopsis (generators, Hille–Yosida, martingale problems, speed and scale; search only); MIT 18.676 (Le Gall Ch. 6)

## Goal
Recover the generator $A f=\lim_{h\downarrow0}(P_hf-f)/h$ from exact transition kernels, and check the two one-dimensional diffusion tools: the speed measure (stationary law) and the scale function (exit probabilities).

## Setup
- Notebook `Labs/lab-11-markov-generators-martingale-problem/lab-11-markov-generators-martingale-problem.ipynb`.
- OU: $dX=-\kappa X\,dt+\sigma\,dW$, $\kappa=1$, $\sigma=0.5$; $X_{t+h}\mid X_t=x\sim N\bigl(xe^{-\kappa h},\,\sigma^2\frac{1-e^{-2\kappa h}}{2\kappa}\bigr)$; $Af=-\kappa xf'+\tfrac12\sigma^2f''$.
- CIR: $dX=\kappa(\theta-X)dt+\sigma\sqrt X\,dW$, $\kappa=2$, $\theta=0.04$, $\sigma=0.3$; exact scaled non-central $\chi^2$ transition (as in Lab 10, GL 3.4); $Af=\kappa(\theta-x)f'+\tfrac12\sigma^2xf''$.
- Seeded `numpy.random.default_rng(seed)`; `numpy.polynomial.hermite_e.hermegauss`, `scipy.stats.ncx2`, `scipy.integrate.quad`.

## Tasks
1. **(a) Generator by quadrature, not Monte Carlo.** For $f(x)=\sin x$ and $f(x)=e^{-x^2}$ (OU) and $f(x)=e^{-5x}$ (CIR), at 5 points $x$, compute $P_hf(x)$ exactly up to quadrature error: Gauss–Hermite with 60 nodes for OU; `scipy.stats.ncx2.expect` (or `quad` against the ncx2 density) for CIR. For $h=2^{-2},\dots,2^{-14}$ compute $e(h)=|(P_hf-f)/h-Af|$ and fit the slope of $\log e$ vs $\log h$. Check the quadrature is accurate enough that $e(h)$ is not dominated by rounding at the smallest $h$ (drop $h$ values where it is, and say so).
2. **Dynkin's formula.** For OU and $f(x)=x^2$, check $\mathbb E_x f(X_t)-f(x)=\mathbb E_x\int_0^tAf(X_s)ds$ in closed form.
3. **(b) Speed measure.** With scale density $s'(x)=\exp\bigl(-\int^x\frac{2b}{\sigma^2}\bigr)$ and speed density $m(x)=\frac{2}{\sigma^2(x)s'(x)}$, derive the stationary laws: OU $N(0,\sigma^2/2\kappa)$; CIR Gamma with shape $2\kappa\theta/\sigma^2$ and rate $2\kappa/\sigma^2$. Run one long exact-simulation chain of each, thin it to spacing $5/\kappa$ (near-independent draws), keep $10^4$ draws and KS-test against the speed-measure law.
4. **(c) Scale function.** For OU started at $x\in(a,b)=(-0.5,0.8)$, $\mathbb P_x(T_a<T_b)=\frac{s(b)-s(x)}{s(b)-s(a)}$ with $s(x)=\int_0^xe^{\kappa y^2/\sigma^2}dy$ (quadrature). Monte Carlo: exact OU steps of size $h=10^{-3}$ plus a Brownian-bridge crossing check between grid points (local volatility $\sigma$), $10^4$ paths per $x$, 5 starting points. Halve $h$ once to show the remaining bias is below the SE.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| (a) generator | fitted slope of $\log e(h)$ vs $\log h$ is $1\pm0.1$ for every $f$, both processes | quadrature accuracy, $h$ range |
| Dynkin | closed-form identity verified to $10^{-12}$ | — |
| (b) speed measure | KS $p>0.01$ against the stationary law, OU and CIR | thinning, $10^4$ draws |
| (c) scale function | MC exit probability within 3 SE of the scale-function value at all 5 starting points | $h$, $10^4$ paths |

## Deliverable
Notebook with the generator-error plots, the stationary-law QQ plots, and the exit-probability table (formula, MC, SE).

## Readings
P: LG Ch. 6 (PDF pp. 163–196), 8.3 (PDF pp. 232–236); KS 5.4 (PDF pp. 334–351). S: OK 7.1–7.5, 8.3–8.5 (PDF pp. 145–191); CI IX.1–IX.2; AP 3.1–3.3 (Lévy generators); SP Ch. 6–7, 19; KL 6.1–6.9.
