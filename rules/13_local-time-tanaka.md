# Unit 13 - Local time, Tanaka's formula and reflected Brownian motion

> **Class** - 13 (deck: Aula/class-13/class-13-local-time-tanaka.pdf; lab: Labs/lab-13-local-time-tanaka/)
> **Main book** - Le Gall (LG) Ch. 9 "Local Times": 9.1 "Tanaka's Formula and the Definition of Local Times", 9.2 "Continuity of Local Times and the Generalized Itô Formula", 9.3 "Approximations of Local Times", 9.4 "The Local Time of Linear Brownian Motion", 9.5 "The Kallianpur–Robbins Law" (PDF pp. 246–270)
> **Other refs** - Karatzas–Shreve (KS) 3.6 "Local Time and a Generalized Itô Rule for Brownian Motion" (A "Definition of local time and the Tanaka formula", B "The Trotter existence theorem", C "Reflected Brownian motion and the Skorohod equation", D "A generalized Ito rule for convex functions", E "The Engelbert-Schmidt zero-one law"), 3.7 "Local Time for Continuous Semimartingales" (PDF pp. 224–261); KS Ch. 6 "P. Lévy's Theory of Brownian Local Time" 6.2–6.4 (survey, PDF pp. 423–459); Arguin (AR) 5.6; Klebaner (KL) 8.7; Çinlar (CI) VIII.5–VIII.6
> **Model course** - Princeton MAT 486 (Sly, Fall 2019) Nov 11 "Local times and Tanaka's formula" (KS 3.7); CMU 21-880 (Geng, Fall 2017) §3.5 (local times, Lévy's theorem for Brownian local time); Karatzas G7260 (Ray–Knight); Stanford MATH 237 catalog ("local time for semi-martingales and the theory of Brownian local time")

---
## Learning goals
- Define semimartingale local time through Tanaka's formula and prove its basic properties.
- Prove the occupation-times formula and state the bicontinuity of Brownian local time.
- Apply the Itô–Tanaka (Meyer) formula to convex functions and differences of convex functions.
- Solve the Skorokhod problem, construct reflected BM, and prove Lévy's theorem $(|W|,L)\overset d=(M-W,M)$.
- Approximate local time by $\epsilon$-occupation and by down-crossings.

## Key concepts

**Tanaka's formula (LG 9.1).** For a continuous semimartingale $X$ and $a\in\mathbb R$ there is a continuous increasing
process $L^a$ (the local time at $a$) with
$$|X_t-a|=|X_0-a|+\int_0^t\mathrm{sgn}(X_s-a)\,dX_s+L^a_t,\qquad \mathrm{sgn}(x)=\mathbf 1_{x>0}-\mathbf 1_{x\le0},$$
and equivalently $(X_t-a)^+=(X_0-a)^++\int\mathbf 1_{\{X_s>a\}}dX_s+\tfrac12L^a_t$. Proof: apply Itô to convex $C^2$
approximations $f_\epsilon$ of $|x-a|$; $\tfrac12\int f_\epsilon''(X)d\langle X\rangle$ converges to an increasing limit.
**Support:** $dL^a$ is carried by $\{t:X_t=a\}$, i.e. $\int\mathbf 1_{\{X_s\ne a\}}dL^a_s=0$.

**Occupation-times formula (LG 9.2).** A.s., for every nonnegative Borel $\varphi$ and $t\ge0$,
$$\int_0^t\varphi(X_s)\,d\langle X\rangle_s=\int_{\mathbb R}\varphi(a)\,L^a_t\,da .$$
For BM: $\int_0^t\varphi(W_s)ds=\int\varphi(a)L^a_tda$, so $L^a_t$ is the density of occupation measure.
Corollary: $\mathrm{Leb}\{s\le t:X_s=a\}=0$ when $\langle X\rangle$ is strictly increasing.

**Regularity in $a$ (LG 9.2; KS 3.6.B Trotter).** $L^a_t$ has a modification that is jointly continuous in $t$ and càdlàg in $a$
for semimartingales, continuous in $(a,t)$ for continuous local martingales (in particular BM; Hölder $<\tfrac12$ in $a$).
Jumps in $a$ come from the FV part: $L^a_t-L^{a-}_t=2\int_0^t\mathbf 1_{\{X_s=a\}}dA_s$.

**Itô–Tanaka / Meyer formula (LG 9.2; KS 3.6.D).** If $f$ is a difference of convex functions with left derivative $f'_-$ and
second-derivative measure $f''(da)$,
$$f(X_t)=f(X_0)+\int_0^tf'_-(X_s)\,dX_s+\tfrac12\int_{\mathbb R}L^a_t\,f''(da).$$
Itô's formula is the case $f''(da)=f''(a)da$ (by the occupation formula).

**Skorokhod problem and reflected BM (KS 3.6.C).** Given continuous $y$ with $y(0)\ge0$, there is a unique pair $(z,k)$ with
$z=y+k\ge0$, $k$ continuous nondecreasing, $k(0)=0$, $\int\mathbf 1_{\{z>0\}}dk=0$: namely $k(t)=\max_{s\le t}(-y(s))^+$.
Apply to $y=\beta$ where $\beta=\int\mathrm{sgn}(W)dW$ (a BM by Lévy): Tanaka says $|W|=\beta+L^0$, so
$(|W|,L^0)=(\beta+\max(-\beta),\max(-\beta))$. **Lévy's theorem:** with $M_t=\max_{s\le t}W_s$,
$$(|W_t|,L^0_t)_{t\ge0}\overset d=(M_t-W_t,M_t)_{t\ge0}.$$
Consequences: $L^0_t\overset d=M_t\overset d=|W_t|$; $\mathbb EL^0_t=\sqrt{2t/\pi}$; the zero set of $W$ is the support of $dL^0$.

**Approximations (LG 9.3).** For BM, a.s. uniformly on compacts:
$L^a_t=\lim_{\epsilon\downarrow0}\frac1{2\epsilon}\int_0^t\mathbf 1_{\{|W_s-a|<\epsilon\}}ds$ ($\epsilon$-occupation) and
$L^a_t=\lim_{\epsilon\downarrow0}2\epsilon\,D^\epsilon_t$, where $D^\epsilon_t$ is the number of down-crossings of $[a,a+\epsilon]$ before $t$
(LG states the down-crossing normalisation; check the constant against the convention $|W|=\beta+L$ before coding).

**Survey items.** Engelbert–Schmidt: $dX=\sigma(X)dW$ has a weak solution unique in law for every $x$ iff
$\{\sigma=0\}\subseteq\{\text{points where }\sigma^{-2}\text{ is not locally integrable}\}$ — local time is the tool.
Ray–Knight: $(L^{a}_{\tau_1})_{a}$ is a squared Bessel process in the space variable. Excursion theory: Itô's Poisson point process of excursions indexed by $L^0$.

**Proofs to write out.** Tanaka's formula; the occupation-times formula; Lévy's theorem via the Skorokhod lemma.

## Common pitfalls
- Using two conventions at once: LG's $|X-a|=\dots+L^a$ vs a "half local time" $(X-a)^+=\dots+\tfrac12L^a$ (some books define $\Lambda=\tfrac12L$). Fix one and check $\mathbb EL^0_t=\sqrt{2t/\pi}$.
- Applying Itô's formula to $|x|$ and getting $\int\mathrm{sgn}(W)dW$ only: the missing term is $L^0$.
- Expecting $L^a$ to be continuous in $a$ for a semimartingale with nonzero drift on $\{X=a\}$.
- $\epsilon$-occupation on a coarse grid: the time step must be $\ll\epsilon^2$, or the estimator is biased low.
- Confusing $\mathrm{sgn}(0)=-1$ (LG) with $\mathrm{sgn}(0)=0$; irrelevant for BM (Lebesgue-null zero set), relevant for general semimartingales.

## Code patterns

Three estimators of $L^0_1$ on one fine path.
```python
import numpy as np
rng, n, t = np.random.default_rng(37), 2**16, 1.0
dt = t / n
W = np.concatenate([[0.0], np.cumsum(rng.standard_normal(n) * np.sqrt(dt))])
eps = 0.01                                                        # dt << eps^2
L_occ = (np.abs(W[:-1]) < eps).sum() * dt / (2 * eps)
sgn = np.where(W[:-1] > 0, 1.0, -1.0)
L_tan = np.abs(W[-1]) - np.sum(sgn * np.diff(W))                 # Tanaka: |W_t| - ∫ sgn(W) dW
def downcrossings(x, a, b):                                       # crossings from >= b down to <= a
    cnt, up = 0, x[0] >= b
    for v in x:
        if up and v <= a: cnt, up = cnt + 1, False
        elif not up and v >= b: up = True
    return cnt
L_dc = 2 * eps * downcrossings(W, 0.0, eps)
```

## Self-check questions
1. Prove Tanaka's formula from Itô's formula applied to $C^2$ convex approximations of $|x|$.
2. Prove the occupation-times formula for $\varphi$ continuous with compact support.
3. Solve the Skorokhod problem and prove uniqueness of $(z,k)$.
4. Deduce Lévy's theorem and compute $\mathbb E L^0_t$ two ways.
5. Use the Meyer formula to write $(W_t-K)^+$ as a stochastic integral plus local time; what is $\mathbb E\,\tfrac12L^K_T$?
6. Why does $X_t=|W_t|$ have a jump in $a\mapsto L^a_t(X)$ at $a=0$, and of what size?
7. Explain how Tanaka's formula shows that Tanaka's SDE (Unit 10) has no strong solution.
