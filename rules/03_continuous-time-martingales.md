# Unit 03 - Continuous-time martingales, stopping times and the Doob–Meyer decomposition

> **Class** - 03 (deck: Aula/class-03/class-03-continuous-time-martingales.pdf; lab: Labs/lab-03-continuous-time-martingales/)
> **Main book** - Karatzas–Shreve 2nd ed. (KS) Ch. 1 "Martingales, Stopping Times, and Filtrations": 1.1 "Stochastic Processes and σ-Fields", 1.2 "Stopping Times", 1.3 "Continuous-Time Martingales", 1.4 "The Doob-Meyer Decomposition" (PDF pp. 24–52), 1.5 "Continuous, Square-Integrable Martingales" (PDF p. 53)
> **Other refs** - Le Gall (LG) Ch. 3 "Filtrations and Martingales", 3.1–3.4 (PDF pp. 54–81); Çinlar (CI) V.5, V.7; Klebaner (KL) 7.1–7.4, 8.2–8.3, 8.9; Schilling–Partzsch (SP) Ch. 5; free: van Handel ACM 217 notes <https://web.math.princeton.edu/~rvan/acm217/ACM217.pdf>
> **Model course** - CMU 21-880 (Iyer, Fall 2013) L1–L5; Columbia Math G4153 (Karatzas) L17–L19 (continuous-parameter processes, optional sampling, Doob–Meyer, brackets)

---
## Learning goals
- Handle the measurability layer of continuous time: modifications vs indistinguishability, progressive measurability, usual conditions.
- Work with optional and stopping times, hitting times, and $\mathcal F_\tau$.
- Pass discrete results (convergence, optional sampling, Doob inequalities) to right-continuous martingales.
- State and understand the Doob–Meyer decomposition for class D submartingales; compute compensators.
- Know $\mathcal M_2$ and $\mathcal M_2^c$ as Hilbert spaces (the stage for the stochastic integral).

## Key concepts

**Processes and versions.** $Y$ is a *modification* of $X$ if $\mathbb P(X_t=Y_t)=1$ for each $t$; *indistinguishable*
if $\mathbb P(X_t=Y_t\ \forall t)=1$. For right-continuous processes the two coincide. $X$ is *progressively measurable*
if $(s,\omega)\mapsto X_s(\omega)$ on $[0,t]\times\Omega$ is $\mathcal B[0,t]\otimes\mathcal F_t$-measurable for each $t$;
adapted + right- (or left-) continuous ⇒ progressive (KS 1.1). Progressivity makes $X_\tau$ $\mathcal F_\tau$-measurable
and $\int_0^tX_s\,ds$ adapted.

**Usual conditions.** $\mathcal F_0$ contains all $\mathbb P$-null sets of $\mathcal F$, and $\mathcal F_t=\mathcal F_{t+}=\bigcap_{s>t}\mathcal F_s$.
The augmented Brownian filtration satisfies them (KS 2.7). Under them every martingale has a càdlàg modification.

**Stopping and optional times.** $\tau$ is a stopping time if $\{\tau\le t\}\in\mathcal F_t$; optional if $\{\tau<t\}\in\mathcal F_t$.
With right-continuous filtrations they coincide. Hitting times: for $X$ continuous adapted and $F$ closed,
$\tau_F=\inf\{t:X_t\in F\}$ is a stopping time; for $G$ open and $X$ right-continuous, $\tau_G$ is optional.
(General Borel sets need the début theorem and the usual conditions.) Approximation from above:
$\tau_n=\lceil2^n\tau\rceil/2^n\downarrow\tau$ are stopping times with finitely many values — the bridge to discrete theorems.

**Regularity (KS 1.3).** If $(\mathcal F_t)$ satisfies the usual conditions and $X$ is a submartingale with $t\mapsto\mathbb E X_t$
right-continuous, then $X$ has a càdlàg modification that is still a submartingale. Proof idea: upcrossings over dyadic
rationals are a.s. finite ⇒ limits along rationals exist.

**Convergence, inequalities.** Right-continuous submartingale with $\sup_t\mathbb E X_t^+<\infty$ converges a.s. Doob:
$\lambda\,\mathbb P(\sup_{s\le t}X_s\ge\lambda)\le\mathbb E X_t^+$; $\|\sup_{s\le t}|M_s|\|_p\le\frac p{p-1}\|M_t\|_p$, $p>1$.

**Optional sampling (KS 1.3.22; LG 3.4).** If $X$ is a right-continuous submartingale with a last element $X_\infty$
(e.g. $X$ UI) and $\sigma\le\tau$ are stopping times, then $\mathbb E[X_\tau\mid\mathcal F_\sigma]\ge X_\sigma$ a.s. Proof:
apply the discrete theorem to $\sigma_n\le\tau_n$ on the dyadic grid, then pass $n\to\infty$ using right-continuity and
UI of the backward martingale $(X_{\tau_n})$.

**Class D and Doob–Meyer.** $X$ is of *class D* if $\{X_\tau:\tau\text{ finite stopping time}\}$ is UI (class DL: for
$\tau\le a$, every $a$). **Doob–Meyer (KS Thm. 1.4.10):** under the usual conditions, a right-continuous submartingale of
class DL decomposes uniquely as $X=M+A$, $M$ a right-continuous martingale and $A$ a *natural* (equivalently,
predictable) increasing process with $A_0=0$. For class D, $M$ is UI and $\mathbb E A_\infty<\infty$. If $X$ is
continuous, $A$ is continuous ("regular" submartingales, KS 1.4).

**Compensators — the Poisson example.** For a Poisson process $N$ with intensity $\lambda(t)$ and $\Lambda_t=\int_0^t\lambda$:
$M_t=N_t-\Lambda_t$ is a martingale ($\Lambda$ is the compensator of $N$); $M_t^2-\Lambda_t$ is a martingale, so the
predictable bracket is $\langle M\rangle=\Lambda$, while the optional bracket is $[M]_t=\sum_{s\le t}(\Delta N_s)^2=N_t$,
and $M^2-[M]$ is also a martingale. For continuous martingales $\langle M\rangle=[M]$ (Unit 06); with jumps they differ.

**$\mathcal M_2$ and $\mathcal M_2^c$ (KS 1.5).** Right-continuous (continuous) square-integrable martingales with $M_0=0$,
metric $\|M\|=\sum_n2^{-n}(\|M_n\|_{L^2}\wedge1)$. $\mathcal M_2$ is complete and $\mathcal M_2^c$ is a closed subspace
(KS Prop. 1.5.23) — via Doob's $L^2$ inequality, $L^2$ limits are uniform limits on compacts along a subsequence.

**Proofs to write out.** Optional sampling for right-continuous UI martingales (via the discrete case); Doob–Meyer for
class D submartingales (KS Thm. 1.4.10: discretise on dyadic grids, use Doob's discrete decomposition, show
$A^{(n)}_\infty$ is UI via class D, extract a weak-$L^1$ limit by Dunford–Pettis, prove naturality).

## Common pitfalls
- Taking $\sup_{t\le T}X_t$ of an arbitrary process as a random variable: measurability needs separability or path regularity.
- Calling $\tau_G$ for an open $G$ a stopping time without right-continuity of the filtration.
- Forgetting "class D/DL": $1/|B_t|$ in 3-d (Unit 06) is a local martingale, a supermartingale, and **not** class D.
- Writing $\langle N-\Lambda\rangle=N$: that is $[\cdot]$; the predictable compensator is $\Lambda$.
- Assuming optional sampling for a non-UI martingale and unbounded $\tau$ (e.g. BM and $\tau_1=\inf\{t:W_t=1\}$: $\mathbb E W_{\tau_1}=1$).

## Code patterns

Poisson compensator checks with exact event times (no time grid needed).
```python
import numpy as np
rng = np.random.default_rng(3)
lam, T, P = 2.0, 5.0, 400_000
N_T = rng.poisson(lam * T, size=P)
M_T = N_T - lam * T
for name, x in {"M": M_T, "M^2 - Lambda": M_T**2 - lam*T, "M^2 - N": M_T**2 - N_T}.items():
    print(name, x.mean(), 3 * x.std() / np.sqrt(P))      # each mean within 3 SE of 0

# inhomogeneous intensity lambda(t) <= lam_max: thinning (Lewis–Shedler)
def thinning(lam_fn, lam_max, T, rng):
    t = np.cumsum(rng.exponential(1/lam_max, size=int(3*lam_max*T) + 50))
    t = t[t < T]
    return t[rng.uniform(size=t.size) < lam_fn(t) / lam_max]
```

## Self-check questions
1. Show that two right-continuous modifications of each other are indistinguishable. Where does right-continuity enter?
2. Prove that $\tau_n=\lceil2^n\tau\rceil2^{-n}$ is a stopping time and $\tau_n\downarrow\tau$.
3. Why is $\mathcal F_\tau$ a σ-algebra, and why is $X_\tau$ $\mathcal F_\tau$-measurable for progressive $X$?
4. Compute the Doob–Meyer decomposition of $W_t^2$ and of $N_t^2$ ($N$ Poisson).
5. Give a continuous local martingale that is a supermartingale but not of class D, and explain why Doob–Meyer still applies to it locally.
6. Prove that $\mathcal M_2^c$ is closed in $\mathcal M_2$.
7. For $N$ Poisson and $\tau=\inf\{t:N_t=k\}\wedge T$, show $\mathbb E[N_\tau-\lambda\tau]=0$. Which theorem, which hypothesis?
