# Unit 06 - Local martingales, quadratic variation and continuous semimartingales

> **Class** - 06 (deck: Aula/class-06/class-06-semimartingales-quadratic-variation.pdf; lab: Labs/lab-06-semimartingales-quadratic-variation/)
> **Main book** - Le Gall (LG) Ch. 4 "Continuous Semimartingales": 4.1 "Finite Variation Processes", 4.2 "Continuous Local Martingales", 4.3 "The Quadratic Variation of a Continuous Local Martingale", 4.4 "The Bracket of Two Continuous Local Martingales", 4.5 "Continuous Semimartingales" (PDF pp. 82–108)
> **Other refs** - Karatzas–Shreve (KS) 1.5 "Continuous, Square-Integrable Martingales" (PDF pp. 53–69; Thm. 1.5.8 QV as a limit); Kunita (KU) 2.1–2.2 (image-only scan, book pp. 43–56); Klebaner (KL) 7.5–7.6, 8.1, 8.5; Steele (ST) 7.4; free: van Handel ACM 217 notes
> **Model course** - CMU 21-880 (Iyer, Fall 2013) L5 (local martingales, completeness of $\mathcal M_2^c$, QV); Columbia Math G4153 (Karatzas) L19–L21; MIT 18.676 (Le Gall Ch. 4)

---
## Learning goals
- Integrate against finite-variation processes pathwise (Lebesgue–Stieltjes).
- Localise: define continuous local martingales and know exactly when a local martingale is a true martingale.
- Prove that a continuous FV local martingale is constant, and that $\langle M\rangle$ exists as a limit in probability of sums of squares.
- Use brackets $\langle M,N\rangle$, the Kunita–Watanabe inequality, and the unique decomposition of a continuous semimartingale.
- Recognise strict local martingales; derive $\mathbb E_x[1/|B_t|]$ in 3-d as the worked example.

## Key concepts

**Finite variation (LG 4.1).** $A$ is FV if each path has finite total variation on compacts; then $A=A^+-A^-$ and
$\int H_s\,dA_s$ is a pathwise Lebesgue–Stieltjes integral for locally bounded progressive $H$; $\int|H|\,|dA|<\infty$.

**Local martingales (LG 4.2).** An adapted continuous $M$ with $M_0=0$ is a continuous local martingale if there are
stopping times $T_n\uparrow\infty$ with $M^{T_n}=M_{\cdot\wedge T_n}$ a (UI) martingale; one can always take
$T_n=\inf\{t:|M_t|\ge n\}$. Facts:
- A local martingale that is bounded, or dominated by an integrable $\sup_{s\le t}|M_s|$, is a martingale.
- A nonnegative local martingale is a supermartingale (Fatou), so $\mathbb E M_t\le M_0$.
- A continuous local martingale is a true martingale iff it is of class DL; it is a UI martingale iff of class D.

**FV + local martingale ⇒ constant.** If $M$ is a continuous local martingale and FV, then $M\equiv M_0$. Proof: localise
so that $M$ and its variation $V$ are bounded by $K$; then
$\mathbb E M_t^2=\mathbb E\sum(\Delta M_i)^2\le\mathbb E[V_t\max_i|\Delta M_i|]\le K\,\mathbb E\max_i|\Delta M_i|\to0$ by uniform continuity and bounded convergence.

**Quadratic variation (LG Thm. in 4.3; KS Thm. 1.5.8).** For a continuous local martingale $M$ there is a unique
continuous increasing adapted $\langle M\rangle$, $\langle M\rangle_0=0$, with $M^2-\langle M\rangle$ a continuous local
martingale; and for any partitions $\pi_n$ of $[0,t]$ with mesh $\to0$,
$$\sum_{t_i\in\pi_n}(M_{t_{i+1}}-M_{t_i})^2\ \xrightarrow{\ \mathbb P\ }\ \langle M\rangle_t .$$
Uniqueness from "FV + local martingale ⇒ constant". Existence: for bounded $M$, $M_t^2-\sum(\Delta M)^2$ is a martingale
transform; show the discrete sums are Cauchy in $L^2$ (uses $\mathbb E[(\sum(\Delta M)^2)^2]\le C K^4$), then localise.
$\langle M\rangle$ is constant on exactly the intervals where $M$ is constant (a.s.). $\langle M^T\rangle=\langle M\rangle^T$.

**$L^2$-bounded martingales.** For a continuous local martingale with $M_0=0$: $M\in\mathbb H^2$ (L²-bounded martingale)
iff $\mathbb E\langle M\rangle_\infty<\infty$, and then $\mathbb E M_\infty^2=\mathbb E\langle M\rangle_\infty$. Also
$\mathbb E\langle M\rangle_t<\infty\ \forall t$ ⇒ $M$ is a square-integrable martingale. $\mathbb H^2$ with
$\|M\|=\mathbb E[M_\infty^2]^{1/2}$ is a Hilbert space — the target space of the stochastic integral (Unit 07).

**Brackets and Kunita–Watanabe (LG 4.4).** $\langle M,N\rangle=\tfrac14(\langle M+N\rangle-\langle M-N\rangle)$, the unique
continuous FV process with $MN-\langle M,N\rangle$ a local martingale; limit of $\sum\Delta M\Delta N$. **Kunita–Watanabe:**
for measurable $H,K$,
$$\int_0^\infty|H_s||K_s|\,|d\langle M,N\rangle_s|\le\Bigl(\int_0^\infty H_s^2\,d\langle M\rangle_s\Bigr)^{1/2}\Bigl(\int_0^\infty K_s^2\,d\langle N\rangle_s\Bigr)^{1/2}\ \text{a.s.}$$
Proof: Cauchy–Schwarz for $\langle M+\lambda N\rangle\ge0$ on each interval, then simple $H,K$, then monotone class.

**Continuous semimartingales (LG 4.5).** $X=X_0+M+A$ with $M$ a continuous local martingale and $A$ continuous FV,
both null at 0; the decomposition is unique. $\langle X\rangle:=\langle M\rangle$, again the limit of sums of squares.

**Strict local martingales — the inverse Bessel(3) process.** Let $B$ be a 3-d BM started at $x\neq0$ and $X_t=1/|B_t|$.
$1/|y|$ is harmonic on $\mathbb R^3\setminus\{0\}$ and $B$ never hits $0$, so by Itô (Unit 08) $dX_t=-B_t\cdot dB_t/|B_t|^3$:
$X$ is a continuous local martingale with $d\langle X\rangle_t=|B_t|^{-4}dt=X_t^4\,dt$. It is **not** a martingale:
$$\mathbb E_x\Bigl[\frac1{|B_t|}\Bigr]=\frac{1}{|x|}\Bigl(2\Phi\Bigl(\frac{|x|}{\sqrt t}\Bigr)-1\Bigr)\ \downarrow0\ (t\to\infty).$$
*Derivation.* Write $B_t=x+\sqrt t\,Z$ and $R=|B_t-x|$ ($R/\sqrt t\sim\chi_3$, density $\sqrt{2/\pi}\,\rho^2t^{-3/2}e^{-\rho^2/2t}$).
By Newton's theorem, the average of $1/|y|$ over the sphere $\{|y-x|=\rho\}$ is $1/\max(|x|,\rho)$. With $a=|x|$,
$$\mathbb E_x\tfrac1{|B_t|}=\tfrac1a\mathbb P(R\le a)+\mathbb E[\tfrac1R;R>a],\quad
\mathbb E[\tfrac1R;R>a]=\sqrt{\tfrac2\pi}\,t^{-1/2}e^{-a^2/2t},\quad
\mathbb P(R\le a)=2\Phi(\tfrac a{\sqrt t})-1-\sqrt{\tfrac2\pi}\tfrac a{\sqrt t}e^{-a^2/2t},$$
and the Gaussian terms cancel. (Checked by simulation at $|x|=1$, $t\in\{0.5,1,2,5\}$ with $10^6$ draws: agreement within
3 SE; see Lab 06.) Note what fails: $\{X_t:t\le T\}$ is bounded in $L^2$ ($\mathbb E|B_t|^{-p}<\infty$ iff $p<3$), yet $X$ is
not of class DL (it cannot be, since a class-DL local martingale is a martingale): the family $\{X_\tau\}$ over bounded
stopping times is not UI. Also $\mathbb E\langle X\rangle_t=\infty$, so $X\notin\mathbb H^2$ on any $[0,t]$. It reappears as a non-martingale density (Unit 09) and a bubble (Unit 16).

**Proofs to write out.** FV ∩ continuous local martingale ⇒ constant; existence and uniqueness of $\langle M\rangle$; Kunita–Watanabe.

## Common pitfalls
- "Local martingale + integrable ⇒ martingale" is false (inverse Bessel(3): $X_t\in L^2$ for every $t$).
- Forgetting that the QV limit is in probability for general partitions; a.s. needs extra summability.
- Writing $\langle M\rangle$ for a semimartingale with jumps; for càdlàg processes $[M]\neq\langle M\rangle$ (Units 03, 14).
- Treating the semimartingale decomposition as unique when the FV part is allowed to be discontinuous or non-predictable.
- Applying Kunita–Watanabe without measurability of $H,K$ in $(s,\omega)$.

## Code patterns

Inverse Bessel(3): closed form vs Monte Carlo (exact sampling of $B_t$; no time stepping needed).
```python
import numpy as np
from scipy.stats import norm
rng, a = np.random.default_rng(1), 1.0
for t in (0.5, 1.0, 2.0, 5.0):
    B = np.array([a, 0, 0]) + np.sqrt(t) * rng.standard_normal((1_000_000, 3))
    X = 1 / np.linalg.norm(B, axis=1)
    exact = (2 * norm.cdf(a / np.sqrt(t)) - 1) / a
    print(t, X.mean(), X.std() / np.sqrt(X.size), exact)     # within 3 SE and 1%
```
Bracket check on a path: simulate $B$ on a fine grid, $X=1/|B|$; compare `np.cumsum(np.diff(X)**2)` on coarser
sub-grids with the trapezoid integral of `X**4`.

## Self-check questions
1. Prove that a nonnegative continuous local martingale is a supermartingale, and that it is a martingale iff $\mathbb E M_t=M_0$ for all $t$.
2. Prove that a continuous FV local martingale is constant. Where is continuity used, and what fails for $N_t-\lambda t$?
3. Show that $\langle M^T\rangle=\langle M\rangle^T$ and that $\langle M\rangle_\infty=0$ implies $M\equiv0$.
4. Prove the Kunita–Watanabe inequality for simple $H,K$.
5. Derive $\mathbb E_x[1/|B_t|]$ in 3-d without looking, and show it is strictly decreasing in $t$.
6. Show $\mathbb E\langle X\rangle_t=\infty$ for $X=1/|B|$ started away from $0$ (hint: the density of $|B_s|$ near $0$ behaves like $r^2$ and $\int r^{-4}r^2dr$ diverges).
7. Why is the semimartingale decomposition $X=X_0+M+A$ unique? Give the argument in two lines.
