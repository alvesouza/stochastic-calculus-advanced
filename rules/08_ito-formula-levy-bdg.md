# Unit 08 - Itô's formula, Lévy's characterisation, Dambis–Dubins–Schwarz and BDG

> **Class** - 08 (deck: Aula/class-08/class-08-ito-formula-levy-bdg.pdf; lab: Labs/lab-08-ito-formula-levy-bdg/)
> **Main book** - Le Gall (LG) 5.2 "Itô's Formula", 5.3 "A Few Consequences of Itô's Formula" (PDF pp. 125–138)
> **Other refs** - Karatzas–Shreve (KS) 3.3 "The Change-of-Variable Formula", 3.4.A–C of "Representations of Continuous Martingales in Terms of Brownian Motion" (PDF pp. 171–202); Steele (ST) Ch. 8, 12.4–12.5; Klebaner (KL) 8.6; Arguin (AR) 5.4, 6.2–6.3; Schilling–Partzsch (SP) Ch. 16–17
> **Model course** - Columbia Math G4153 (Karatzas) L21 (Burkholder–Gundy, time-changed BM), L23 (exponential martingales, Lévy characterisation); CMU 21-880 (Geng, Fall 2017) §3.5 (BDG, Lévy, DDS); CMU 21-880 (Iyer, Fall 2013) L10–L11

---
## Learning goals
- Prove and apply the multidimensional Itô formula for continuous semimartingales.
- Use the stochastic exponential $\mathcal E(M)$ and know when it is a martingale (pointer to Unit 09).
- Prove Lévy's characterisation of BM and the Dambis–Dubins–Schwarz time change.
- State and prove BDG for all $p>0$ (continuous case); classify Bessel processes by recurrence/transience.

## Key concepts

**Itô's formula (LG 5.2).** Let $X=(X^1,\dots,X^d)$ be continuous semimartingales and $F\in C^2(\mathbb R^d)$. Then a.s. for all $t$,
$$F(X_t)=F(X_0)+\sum_i\int_0^t\partial_iF(X_s)\,dX^i_s+\frac12\sum_{i,j}\int_0^t\partial_{ij}F(X_s)\,d\langle X^i,X^j\rangle_s .$$
Time-dependent version for $F\in C^{1,2}$. Proof outline: (1) true for $F$ polynomial, by induction using the product
rule $XY=X_0Y_0+\int X\,dY+\int Y\,dX+\langle X,Y\rangle$ (itself from polarising $X^2=X_0^2+2\int X\,dX+\langle X\rangle$,
which follows from the left-Riemann-sum identity $X_t^2-X_0^2=2\sum X_{t_i}\Delta X+\sum(\Delta X)^2$); (2) localise so $X$
lives in a compact; (3) Weierstrass: polynomials approximate $F$ in $C^2$ on the compact; (4) stochastic DCT. Only
$C^2$ is needed; for convex $F$ without $C^2$ see Itô–Tanaka (Unit 13).

**Stochastic exponential.** For a continuous local martingale $M$, $\mathcal E(M)_t=\exp(M_t-\tfrac12\langle M\rangle_t)$
is the unique solution of $Z=1+\int Z\,dM$; it is a positive local martingale, hence a supermartingale, and a true
martingale iff $\mathbb E\,\mathcal E(M)_t=1$ for all $t$ (Novikov/Kazamaki in Unit 09). Complex version
$\exp(i\lambda M+\tfrac{\lambda^2}2\langle M\rangle)$ is used for Lévy.

**Lévy's characterisation (LG Thm. in 5.3).** If $X=(X^1,\dots,X^d)$ are continuous local martingales with $X_0=0$ and
$\langle X^i,X^j\rangle_t=\delta_{ij}t$, then $X$ is a $d$-dimensional $(\mathcal F_t)$-BM. Proof: for fixed $u$,
$Z_t=\exp(i\langle u,X_t\rangle+\tfrac12|u|^2t)$ is a bounded-on-compacts local martingale, hence a martingale, so
$\mathbb E[e^{i\langle u,X_t-X_s\rangle}\mid\mathcal F_s]=e^{-|u|^2(t-s)/2}$: Gaussian, independent increments.
Examples: $\int\mathrm{sgn}(W)\,dW$; $\int\frac{B\cdot dB}{|B|}$ (the driving BM of the Bessel process); rotations $\int O_s\,dB_s$ with $O$ orthogonal.

**Dambis–Dubins–Schwarz (LG 5.3; KS 3.4.B "Continuous local martingales as time-changed Brownian motions").** If $M$ is a continuous local martingale with $M_0=0$ and
$\langle M\rangle_\infty=\infty$ a.s., let $\tau_s=\inf\{t:\langle M\rangle_t>s\}$. Then $\beta_s=M_{\tau_s}$ is a BM
(w.r.t. $\mathcal F_{\tau_s}$) and $M_t=\beta_{\langle M\rangle_t}$. If $\langle M\rangle_\infty<\infty$ with positive
probability, enlarge the space with an independent BM. Consequences: $M$ converges a.s. on $\{\langle M\rangle_\infty<\infty\}$
and oscillates ($\limsup=+\infty$, $\liminf=-\infty$) on $\{\langle M\rangle_\infty=\infty\}$; continuous local martingales
inherit LIL-type behaviour in the clock $\langle M\rangle$. **Knight's theorem** (statement): for orthogonal $M^1,\dots,M^d$ the
separately time-changed processes are independent BMs.

**Burkholder–Davis–Gundy (LG 5.3; KS 3.3.D "Martingale moment inequalities").** For every $p>0$ there are $0<c_p\le C_p<\infty$ such that for every
continuous local martingale with $M_0=0$ and every stopping time $T$,
$$c_p\,\mathbb E\bigl[\langle M\rangle_T^{p/2}\bigr]\le\mathbb E\Bigl[\sup_{t\le T}|M_t|^p\Bigr]\le C_p\,\mathbb E\bigl[\langle M\rangle_T^{p/2}\bigr].$$
For $p=2$: $\mathbb E\langle M\rangle_T\le\mathbb E\sup M^2\le4\,\mathbb E\langle M\rangle_T$ (isometry + Doob).
Proof sketch for $p\ge2$: Itô on $|x|^p$ gives $\mathbb E|M_T|^p=\frac{p(p-1)}2\mathbb E\int|M|^{p-2}d\langle M\rangle\le
c\,\mathbb E[\sup|M|^{p-2}\langle M\rangle_T]$, then Hölder and Doob. For $0<p<2$: Lenglart's domination inequality
(or a good-λ argument) — the moment comparison is distribution-free in $M$ (by DDS, it is a statement about BM run to a random time).

**Bessel processes.** For a $d$-dimensional BM from $x\neq0$, $R=|B|$ satisfies $dR=d\beta+\frac{d-1}{2R}dt$ (with $\beta$
a BM by Lévy). $\log R$ ($d=2$) and $R^{2-d}$ ($d\ge3$) are local martingales; with exit-from-annulus probabilities this
gives: $d=1,2$ recurrent (points polar in $d=2$), $d\ge3$ transient, $|B_t|\to\infty$. Squared Bessel $\mathrm{BESQ}^\delta$:
$dZ=2\sqrt Z\,d\beta+\delta\,dt$ (Yamada–Watanabe applies, Unit 10).

**Proofs to write out.** Itô's formula; Lévy's characterisation via exponential martingales; BDG ($p\ge2$ via Itô + Doob, $p<2$ via Lenglart / good-λ).

## Common pitfalls
- Forgetting the cross terms $\partial_{ij}F\,d\langle X^i,X^j\rangle$ for correlated components.
- Applying Itô to $F$ that is $C^2$ only on an open set the process may leave (e.g. $\log|x|$ at $0$): stop before the exit, then pass to the limit.
- Claiming $\mathcal E(M)$ is a martingale because it solves $dZ=Z\,dM$.
- DDS with $\langle M\rangle_\infty<\infty$ without enlarging the probability space.
- Assuming BDG holds with the *terminal* value $|M_T|^p$ on the left for $p<1$ — the maximal function is essential.

## Code patterns

Pathwise Itô check: $f(X_T)-f(X_0)-\int f'(X)dX-\tfrac12\int f''(X)d\langle X\rangle\to0$.
```python
import numpy as np
rng, P, T = np.random.default_rng(23), 20_000, 1.0
f, fp, fpp = np.cos, lambda x: -np.sin(x), lambda x: -np.cos(x)
for n in (32, 64, 128, 256, 512):
    dW = rng.standard_normal((P, n)) * np.sqrt(T / n)
    sig = lambda x: 1 + 0.5*np.sin(x)                      # dX = sig(X) dW
    X = np.zeros((P, n + 1))
    for k in range(n): X[:, k+1] = X[:, k] + sig(X[:, k]) * dW[:, k]
    dX = np.diff(X, axis=1)
    resid = f(X[:, -1]) - f(X[:, 0]) - (fp(X[:, :-1])*dX).sum(1) - 0.5*(fpp(X[:, :-1])*dX**2).sum(1)
    print(n, np.sqrt(np.mean(resid**2)))                    # L2 residual ~ n^{-1/2}
```
(Using the realised $\sum(\Delta X)^2$ as $\langle X\rangle$ makes the residual a pure Taylor remainder; using $\sum\sigma^2\Delta t$ adds the QV error, same order.)

## Self-check questions
1. Prove Itô's formula for $F(x)=x^n$ by induction from the product rule.
2. Show $\mathcal E(\lambda W)$ is a martingale and use it to compute $\mathbb E e^{-\mu\tau_a}$.
3. Use Lévy's theorem to show that $\beta_t=\int_0^t\frac{B_s\cdot dB_s}{|B_s|}$ is a BM, and derive the Bessel SDE.
4. Prove DDS when $\langle M\rangle$ is strictly increasing and $\langle M\rangle_\infty=\infty$.
5. Prove BDG for $p=4$ with an explicit constant.
6. Show that planar BM does not hit a fixed point $x\neq0$ but comes arbitrarily close to it.
7. If $M$ is a continuous local martingale with $\mathbb E\langle M\rangle_\infty^{1/2}<\infty$, is $M$ a UI martingale? (BDG with $p=1$.)
