# Unit 02 - Discrete-time martingales

> **Class** - 02 (deck: Aula/class-02/class-02-discrete-martingales.pdf; lab: Labs/lab-02-discrete-martingales/)
> **Main book** - Resnick (RE) 10.4–10.15 (PDF pp. 365–427): 10.4 "Martingales" … 10.13 "Stopping Theorems", 10.14 "Wald's Identity and Random Walks", 10.15 "Reversed Martingales"
> **Other refs** - Çinlar (CI) V.1–V.4; SMIM Ch. 23 "Martingales", 24 "Martingale Convergence Theorems", 25 "Martingales in Action"; Le Gall (LG) App. A2 "Discrete Martingales" (PDF p. 274); Steele (ST) Ch. 2, 4.1–4.3; Klebaner (KL) 7.1–7.4; free: Durrett *PTE* 5th ed. (martingale chapter) <https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf>
> **Model course** - Columbia Math G4153 (Karatzas) L6–L13 (martingales, optional sampling, upcrossings, Burkholder–Gundy, Davis); Princeton MAT 486 (Sly, Fall 2019) Sep 18 (Azuma–Hoeffding)

---
## Learning goals
- Work with filtrations, stopping times and the stopped σ-algebra $\mathcal F_\tau$ in discrete time.
- Prove optional stopping, the upcrossing inequality, a.s. and $L^p$ convergence, and Doob's maximal inequalities.
- Characterise UI martingales as closed martingales $M_n=\mathbb E[M_\infty\mid\mathcal F_n]$.
- Use backward martingales (SLLN), Azuma–Hoeffding, and state Burkholder's square-function inequality.

## Key concepts

**Setting.** $(\Omega,\mathcal F,(\mathcal F_n)_{n\ge0},\mathbb P)$. $M$ is a martingale if adapted, integrable and
$\mathbb E[M_{n+1}\mid\mathcal F_n]=M_n$ (sub-: $\ge$; super-: $\le$). $\tau$ is a stopping time if
$\{\tau\le n\}\in\mathcal F_n$; $\mathcal F_\tau=\{A:\ A\cap\{\tau\le n\}\in\mathcal F_n\ \forall n\}$.

**Martingale transform (discrete stochastic integral).** For predictable $H$ ($H_n\in\mathcal F_{n-1}$),
$(H\cdot M)_n=\sum_{k=1}^nH_k(M_k-M_{k-1})$. If $H$ is bounded, $H\cdot M$ is a martingale. *You cannot beat a fair
game with a bounded predictable strategy* — the discrete prototype of Units 07 and 16.

**Doob decomposition.** Every adapted integrable $X$ is uniquely $X=X_0+M+A$ with $M$ a martingale, $M_0=0$, and $A$
predictable, $A_0=0$: $A_n=\sum_{k\le n}\mathbb E[X_k-X_{k-1}\mid\mathcal F_{k-1}]$. $X$ is a submartingale iff $A$ is
nondecreasing. For $X=M^2$: $A=\langle M\rangle$, $\langle M\rangle_n=\sum\mathbb E[(\Delta M_k)^2\mid\mathcal F_{k-1}]$
(continuous-time version: Doob–Meyer, Unit 03).

**Optional stopping.** (i) If $\tau\le N$ is bounded, $\mathbb E M_\tau=\mathbb E M_0$; more generally
$\mathbb E[M_\tau\mid\mathcal F_\sigma]=M_\sigma$ for $\sigma\le\tau\le N$. (ii) If $M$ is UI, this holds for all
stopping times, with $M_\infty$ on $\{\tau=\infty\}$. (iii) Without UI or boundedness it fails: the doubling strategy
and SRW hitting 1 give $\mathbb E M_\tau=1\neq0$. Proof idea of (i): $M_\tau-M_0=(\mathbf 1_{\{\tau\ge\cdot\}}\cdot M)_N$.

**Upcrossing inequality.** With $U_N[a,b]$ the number of upcrossings of $[a,b]$ by a submartingale up to $N$,
$$(b-a)\,\mathbb E\,U_N[a,b]\le\mathbb E(X_N-a)^+-\mathbb E(X_0-a)^+ .$$
Proof: the "buy below $a$, sell above $b$" predictable strategy $H$ gives $(b-a)U_N\le(H\cdot X)_N+(X_N-a)^+$, and
$\mathbb E(1-H)\cdot X\ge0$. **Convergence theorem:** an $L^1$-bounded submartingale converges a.s. to an integrable limit
(finite upcrossings for all rational $a<b$). Nonnegative supermartingales always converge a.s.

**Doob's maximal inequalities.** For a nonnegative submartingale and $\lambda>0$:
$$\lambda\,\mathbb P\bigl(\max_{k\le n}X_k\ge\lambda\bigr)\le\mathbb E\bigl[X_n\mathbf 1_{\{\max_{k\le n}X_k\ge\lambda\}}\bigr],\qquad
\Bigl\|\max_{k\le n}X_k\Bigr\|_p\le\frac{p}{p-1}\|X_n\|_p\quad(p>1).$$
For $p=2$: $\mathbb E\max_{k\le n}M_k^2\le4\,\mathbb E M_n^2$. Fails at $p=1$ (need $L\log L$).

**$L^p$ convergence and UI.** For $p>1$, an $L^p$-bounded martingale converges a.s. and in $L^p$. For $p=1$, the
following are equivalent: $M$ is UI; $M$ converges in $L^1$; $M_n=\mathbb E[M_\infty\mid\mathcal F_n]$ for some
$M_\infty\in L^1$. **Lévy upward:** $\mathbb E[X\mid\mathcal F_n]\to\mathbb E[X\mid\mathcal F_\infty]$ a.s. and in $L^1$.
**Lévy 0-1 law:** $\mathbb P(A\mid\mathcal F_n)\to\mathbf 1_A$ for $A\in\mathcal F_\infty$.

**Backward (reversed) martingales (RE 10.15).** $M_{-n}=\mathbb E[X\mid\mathcal G_{-n}]$ with $\mathcal G$ decreasing
converges a.s. and in $L^1$ to $\mathbb E[X\mid\bigcap\mathcal G_{-n}]$ — no UI condition needed. SLLN: $S_n/n=\mathbb E[X_1\mid\sigma(S_n,S_{n+1},\dots)]$.

**Azuma–Hoeffding.** If $|M_k-M_{k-1}|\le c_k$, then $\mathbb P(|M_n-M_0|\ge\lambda)\le2\exp\bigl(-\lambda^2/(2\sum_{k\le n}c_k^2)\bigr)$.
Proof: Hoeffding's lemma $\mathbb E[e^{\theta\Delta M}\mid\mathcal F_{k-1}]\le e^{\theta^2c_k^2/2}$, iterate, Chernoff.

**Burkholder's square-function inequality (statement).** For $1<p<\infty$ there are $c_p,C_p$ with
$c_p\|S(M)\|_p\le\|M^*_n\|_p\le C_p\|S(M)\|_p$, $S(M)=(\sum(\Delta M_k)^2)^{1/2}$, $M^*_n=\max_{k\le n}|M_k|$; Davis
extends it to $p=1$. Continuous version (BDG, all $p>0$): Unit 08.

**Pólya urn.** Start with one red and one black ball, add one of the drawn colour. The red fraction is a bounded
martingale, so it converges a.s. and in $L^1$; the limit is Uniform$[0,1]$ = Beta(1,1) (after $n$ draws the number of
red additions is uniform on $\{0,\dots,n\}$).

**Proofs to write out.** Upcrossing inequality and a.s. convergence; Doob's $L^p$ inequality (from the weak-type bound
and the layer-cake formula $\mathbb E Y^p=\int_0^\infty p\lambda^{p-1}\mathbb P(Y\ge\lambda)d\lambda$); optional stopping for UI martingales.

## Common pitfalls
- Applying optional stopping to unbounded $\tau$ without UI (or $\mathbb E\tau<\infty$ with bounded increments).
- Using Doob's $L^p$ inequality at $p=1$.
- Concluding UI from a.s. convergence; the critical-branching martingale $Z_n/m^n$ with $m=1$ converges to 0 a.s. but $\mathbb E Z_n=1$.
- Forgetting predictability of $H$ in $H\cdot M$: an adapted (non-predictable) $H_k$ allows "peeking" and breaks the martingale property.
- Confusing $\langle M\rangle$ (predictable compensator) with $[M]_n=\sum(\Delta M_k)^2$ (realised square function).

## Code patterns

Doubling strategy: unbounded $\tau$ vs every truncation $\tau\wedge N$.
```python
import numpy as np
rng = np.random.default_rng(7)
P, N = 1_000_000, 10                            # SE grows like 2^(N/2)/sqrt(P): keep N small
xi = rng.choice([-1.0, 1.0], size=(P, N))       # stake 2^k until the first win
won = (xi > 0).any(axis=1)
gain = np.where(won, 1.0, -(2.0**N - 1))         # M_{tau ∧ N}
print(gain.mean(), gain.std() / np.sqrt(P))      # ~ 0 within 3 SE
print((gain[won]).mean())                        # = 1 on {tau <= N}: E M_tau = 1
```

Doob $L^2$ check: `M = np.cumsum(steps, axis=1)`; compare `np.mean(np.max(M**2, axis=1))` with `4*np.mean(M[:, -1]**2)`, with standard errors for both.

## Self-check questions
1. Prove the Doob decomposition and identify $A$ for $X=M^2$ and for $X=|M|$.
2. Prove the upcrossing inequality. Why does it imply convergence only for $L^1$-bounded submartingales?
3. Show that $\mathbb E\max_{k\le n}|M_k|\le\frac{e}{e-1}(1+\mathbb E|M_n|\log^+|M_n|)$, or explain why some such $L\log L$ condition is needed at $p=1$.
4. Give a martingale that converges a.s. but not in $L^1$; which equivalence of the UI theorem fails?
5. Derive the SLLN from the backward martingale convergence theorem.
6. Prove Azuma–Hoeffding and apply it to the bounded-difference function $f(\xi_1,\dots,\xi_n)$ via the Doob martingale.
7. For SRW, compute $\mathbb E\tau$ for $\tau=\inf\{n:|S_n|=a\}$ using $S_n^2-n$ and optional stopping; justify the limit.
