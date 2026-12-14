# Unit 14 - Lévy processes, Poisson random measures and SDEs with jumps

> **Class** - 14 (deck: Aula/class-14/class-14-levy-processes-jump-sdes.pdf; lab: Labs/lab-14-levy-processes-jump-sdes/)
> **Main book** - Applebaum, *Lévy Processes and Stochastic Calculus*, **1st ed.** 2004 (AP) 1.2 "Infinite divisibility", 1.3 "Lévy processes" (1.3.2 "Subordinators"), 1.4; 2.1–2.6 (2.3 "The jumps of a Lévy process – Poisson random measures", 2.4 "The Lévy–Itô decomposition", 2.5 "The interlacing construction", 2.6 "Semimartingales"); 4.1–4.4 (4.4 "Itô's formula"); 5.1 "Stochastic exponentials", 5.2 "Exponential martingales"; 6.2 "Stochastic differential equations – existence and uniqueness" (book p. *n* = PDF p. *n*+24)
> **Other refs** - Çinlar (CI) VI.1–VI.5 (Poisson random measures), VII.1–VII.7 (Lévy processes); Klebaner (KL) 8.8–8.14, 9.1–9.7, 10.5; Karatzas–Shreve (KS) 6.2.B–C (Poisson random measures, subordinators); AP 3.3 (generators); Chin–Nel–Ólafsson (CON) Ch. 5 (Poisson process problems, with solutions); outlook: Protter, Jacod–Shiryaev (not on disk; `rules/99_course_program.md`)
> **Model course** - Karatzas G7260 "Special Topics: Lévy processes" (topic only). **No verified Ivy weekly lecture**; the unit is book-driven (AP, CI).
> **Overlap** - The quant course (Unit 15) priced with jumps; here the structure theory.

---
## Learning goals
- Characterise infinitely divisible laws by the Lévy–Khintchine formula and Lévy processes by their triplet.
- Build Poisson random measures and their (compensated) integrals; prove the Lévy–Itô decomposition.
- Simulate subordinated and stable processes; understand small-jump behaviour (finite vs infinite activity and variation).
- Integrate against compensated Poisson random measures; use Itô's formula with jumps and the Doléans-Dade exponential.
- Change measure for Lévy processes (Esscher) and solve SDEs with jumps.

## Key concepts

**Lévy processes.** $X_0=0$, independent and stationary increments, stochastically continuous; a càdlàg modification
exists. Each $X_t$ is infinitely divisible, and $\mathbb E e^{iuX_t}=e^{t\psi(u)}$ with the **Lévy–Khintchine** exponent
$$\psi(u)=ibu-\tfrac12\sigma^2u^2+\int_{\mathbb R\setminus\{0\}}\bigl(e^{iuy}-1-iuy\mathbf 1_{\{|y|<1\}}\bigr)\nu(dy),\qquad\int(1\wedge y^2)\,\nu(dy)<\infty .$$
The triplet $(b,\sigma^2,\nu)$ determines the law; $b$ depends on the truncation function.

**Poisson random measures (CI VI; AP 2.3).** Given a σ-finite $\mu$ on $E$, a PRM $N$ has $N(A)\sim\mathrm{Poisson}(\mu(A))$,
independent on disjoint sets. **Campbell / exponential formula:** for $f\ge0$,
$\mathbb E e^{-\int f\,dN}=\exp(-\int(1-e^{-f})d\mu)$; $\int f\,dN$ is defined a.s. iff $\int(1\wedge|f|)d\mu<\infty$; the
compensated integral $\int f\,d\widetilde N$, $\widetilde N=N-\mu$, is an $L^2$ isometry: $\mathbb E(\int f\,d\widetilde N)^2=\int f^2d\mu$.

**Lévy–Itô decomposition (AP 2.4).** With $N$ the jump measure of $X$ on $[0,\infty)\times\mathbb R$ (intensity $dt\otimes\nu$),
$$X_t=bt+\sigma B_t+\int_0^t\!\!\int_{|y|<1}y\,\widetilde N(ds,dy)+\int_0^t\!\!\int_{|y|\ge1}y\,N(ds,dy),$$
with $B$ a BM independent of $N$. Proof idea: the big-jump part is compound Poisson; the compensated small-jump sums over
$\{\epsilon\le|y|<1\}$ are $L^2$ martingales, Cauchy in $\mathbb H^2$ as $\epsilon\downarrow0$ by Doob ($\int_{|y|<1}y^2\nu<\infty$);
the remainder is a continuous Lévy process, hence Gaussian with drift.
**Path classes:** finite activity iff $\nu(\mathbb R)<\infty$; finite variation iff $\sigma=0$ and $\int(1\wedge|y|)\nu<\infty$.

**Subordinators and subordination (AP 1.3.2).** Nondecreasing Lévy processes: $\sigma=0$, $\nu(-\infty,0)=0$,
$\int(1\wedge y)\nu<\infty$; Laplace exponent $\mathbb Ee^{-\lambda T_t}=e^{-t\phi(\lambda)}$, $\phi(\lambda)=\gamma\lambda+\int(1-e^{-\lambda y})\nu(dy)$.
Examples: gamma process; inverse Gaussian (first passage of BM with drift, Unit 09); $\tfrac12$-stable ($\tau_a$, Unit 05).
If $T$ is a subordinator independent of a Lévy $X$, $X_{T_t}$ is Lévy with $\psi_{X\circ T}(u)=-\phi(-\psi_X(u))$.
**Variance gamma:** $\theta G_t+\sigma W_{G_t}$, $G$ gamma with mean $t$, variance $\kappa t$:
$\mathbb Ee^{iuX_t}=(1-iu\theta\kappa+\tfrac12\sigma^2\kappa u^2)^{-t/\kappa}$. **NIG:** BM with drift subordinated by an inverse-Gaussian subordinator.

**Stable processes.** $\alpha\in(0,2)$, $\nu(dy)=(c_+\mathbf 1_{y>0}+c_-\mathbf 1_{y<0})|y|^{-1-\alpha}dy$; self-similar,
$X_{ct}\overset d=c^{1/\alpha}X_t$ (strictly stable case); infinite variance; finite variation iff $\alpha<1$. Tempered stable /
CGMY: $\nu(dy)=C\frac{e^{-G|y|}\mathbf 1_{y<0}+e^{-My}\mathbf 1_{y>0}}{|y|^{1+Y}}dy$.

**Markov and semimartingale structure (AP 3.3).** Generator on $C^2_c$:
$Af(x)=bf'(x)+\tfrac12\sigma^2f''(x)+\int\bigl(f(x+y)-f(x)-yf'(x)\mathbf 1_{|y|<1}\bigr)\nu(dy)$. Every Lévy process is a
semimartingale (Lévy–Itô gives the decomposition).

**Stochastic integrals and Itô's formula with jumps (AP 4.1–4.4).** For a Lévy-type integral
$dY=G\,dt+F\,dB+\int_{|y|<1}H(t,y)\widetilde N(dt,dy)+\int_{|y|\ge1}K(t,y)N(dt,dy)$ with predictable integrands and
$f\in C^2$:
$$df(Y_t)=f'(Y_{t-})(G\,dt+F\,dB)+\tfrac12f''(Y_{t-})F^2dt+\int_{|y|\ge1}[f(Y_{t-}+K)-f(Y_{t-})]N(dt,dy)$$
$$\qquad+\int_{|y|<1}[f(Y_{t-}+H)-f(Y_{t-})]\widetilde N(dt,dy)+\int_{|y|<1}[f(Y_{t-}+H)-f(Y_{t-})-Hf'(Y_{t-})]\nu(dy)dt .$$
Integrands must be **predictable** (left limits $Y_{t-}$). Brackets: $[Y]=\int F^2dt+\sum(\Delta Y)^2$ vs $\langle Y\rangle$ with $\nu$.

**Doléans-Dade exponential (AP 5.1 "Stochastic exponentials").** $Z=1+\int Z_{-}dY$ has $Z_t=\exp(Y_t-\tfrac12[Y]^c_t)\prod_{s\le t}(1+\Delta Y_s)e^{-\Delta Y_s}$;
positive iff all $\Delta Y>-1$.

**Change of measure (AP 5.2 "Exponential martingales").** Esscher transform: $\frac{d\mathbb Q}{d\mathbb P}\big|_{\mathcal F_t}=e^{\theta X_t-t\kappa(\theta)}$,
$\kappa(\theta)=\log\mathbb Ee^{\theta X_1}$; under $\mathbb Q$, $X$ is Lévy with $\nu_\theta(dy)=e^{\theta y}\nu(dy)$ and the Gaussian
drift shifted by $\theta\sigma^2$. Two Lévy laws with different $\sigma$ are singular on every $\mathcal F_t$.

**SDEs with jumps (AP 6.2).** $dX=b(X_{-})dt+\sigma(X_{-})dB+\int_{|y|<c}F(X_{-},y)\widetilde N(dt,dy)+\int_{|y|\ge c}G(X_-,y)N(dt,dy)$:
existence and uniqueness under Lipschitz conditions in the $L^2(\nu)$ sense for $F$ (interlacing handles the big jumps).

**Proofs to write out.** Lévy–Itô decomposition ($L^2$-martingale argument); Itô's formula for Lévy-type integrals.

## Common pitfalls
- Mixing truncation conventions: the drift $b$ in $(b,\sigma^2,\nu)$ changes with the cut-off.
- Non-predictable integrands ($Y_t$ instead of $Y_{t-}$): the integral against $\widetilde N$ is no longer a martingale.
- Dropping small jumps in simulation without compensation or Gaussian replacement (Asmussen–Rosiński) — biases variance and skew.
- Using $\langle\cdot\rangle$ where $[\cdot]$ is required (Itô's formula uses $[Y]^c$ plus jump sums).
- Assuming a stable process has a variance or a finite mean when $\alpha\le1$.

## Code patterns

Variance gamma by gamma subordination and the empirical characteristic function.
```python
import numpy as np
rng, P, t = np.random.default_rng(41), 400_000, 1.0
theta, sig, kap = -0.15, 0.25, 0.3
G = rng.gamma(shape=t / kap, scale=kap, size=P)                  # E G = t, Var G = kap t
X = theta * G + sig * np.sqrt(G) * rng.standard_normal(P)
us = np.linspace(-10, 10, 20)
ecf = np.exp(1j * np.outer(us, X)).mean(1)
cf = (1 - 1j*us*theta*kap + 0.5*sig**2*kap*us**2) ** (-t / kap)
se = np.sqrt((1 - np.abs(cf)**2) / P)                             # per-component scale of the ECF error
ok = np.abs(ecf - cf) <= 3 * np.sqrt(2) * se
```

## Self-check questions
1. Derive the Lévy–Khintchine exponent of a compound Poisson process and of the gamma process.
2. Prove Campbell's formula for simple $f$ and the $L^2$ isometry for $\widetilde N$.
3. Prove the $\mathbb H^2$-Cauchy property of compensated small-jump sums in the Lévy–Itô proof.
4. Compute the characteristic exponent of $W_{T_t}$ for an inverse-Gaussian subordinator $T$.
5. Apply the jump Itô formula to $e^{X_t}$ for a Lévy $X$ and find the condition for $e^{X_t}$ to be a martingale.
6. Show that the Doléans-Dade exponential of a compensated Poisson process $N_t-\lambda t$ is $2^{N_t}e^{-\lambda t}$, using the product formula with $\Delta Y=1$.
7. Why are two Lévy laws with different Gaussian coefficients mutually singular on $\mathcal F_t$?
