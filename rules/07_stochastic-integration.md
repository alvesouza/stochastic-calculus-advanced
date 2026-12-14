# Unit 07 - Stochastic integration with respect to continuous semimartingales

> **Class** - 07 (deck: Aula/class-07/class-07-stochastic-integration.pdf; lab: Labs/lab-07-stochastic-integration/)
> **Main book** - Le Gall (LG) 5.1 "The Construction of Stochastic Integrals" (PDF pp. 109–124)
> **Other refs** - Karatzas–Shreve (KS) 3.2 "Construction of the Stochastic Integral" (PDF pp. 152–170); Schilling–Partzsch (SP) Ch. 14–15; Steele (ST) Ch. 6–7; Øksendal (OK) 3.1–3.3 (PDF pp. 52–73); Kunita (KU) 2.3 (image-only scan); Friz–Hairer (FH) 5.1–5.2 (rough-path view, optional)
> **Model course** - CMU 21-880 (Iyer, Fall 2013) L8–L10 (integral, isometry, local martingales), L12 (Stratonovich); Columbia Math G4153 (Karatzas) L22; Princeton MAT 486 (Sly, Fall 2019) Oct 6–16

---
## Learning goals
- Build $H\cdot M=\int H\,dM$ for $M\in\mathbb H^2$ and $H\in L^2(M)$ by isometry, then extend to local martingales and semimartingales by localisation.
- Characterise the integral by $\langle H\cdot M,N\rangle=H\cdot\langle M,N\rangle$ and use it to prove every algebraic rule.
- Use the stochastic dominated convergence theorem and left-point Riemann sums.
- Define the Stratonovich integral and convert between the two.

## Key concepts

**Spaces.** $\mathbb H^2$: continuous $L^2$-bounded martingales, $\|M\|_{\mathbb H^2}^2=\mathbb E\langle M\rangle_\infty$.
For $M\in\mathbb H^2$, $L^2(M)$ = progressive $H$ with $\|H\|_{L^2(M)}^2=\mathbb E\int_0^\infty H_s^2\,d\langle M\rangle_s<\infty$ (a Hilbert space).
$L^2_{\rm loc}(M)$: progressive with $\int_0^tH_s^2\,d\langle M\rangle_s<\infty$ a.s. for all $t$.

**Elementary integrands.** $H_s=\sum_{i}H_{(i)}\mathbf 1_{(t_i,t_{i+1}]}(s)$ with $H_{(i)}$ bounded and $\mathcal F_{t_i}$-measurable:
$(H\cdot M)_t=\sum_iH_{(i)}(M_{t_{i+1}\wedge t}-M_{t_i\wedge t})$. Then $H\cdot M\in\mathbb H^2$ and
$$\|H\cdot M\|_{\mathbb H^2}=\|H\|_{L^2(M)}\qquad(\text{Itô isometry}).$$
Elementary processes are dense in $L^2(M)$ (LG 5.1; KS 3.2 for the progressive case, using that $\langle M\rangle$ may be
singular w.r.t. Lebesgue), so $H\mapsto H\cdot M$ extends uniquely to an isometry $L^2(M)\to\mathbb H^2$.

**Characterisation (LG Thm. in 5.1).** $H\cdot M$ is the unique element of $\mathbb H^2$ with
$$\langle H\cdot M,N\rangle=H\cdot\langle M,N\rangle\qquad\text{for every }N\in\mathbb H^2 .$$
Uniqueness: if $X$ and $X'$ both qualify, $\langle X-X'\rangle=0$. Consequences, each in one line:
$\langle H\cdot M\rangle=H^2\cdot\langle M\rangle$; associativity $K\cdot(H\cdot M)=(KH)\cdot M$; stopping
$(H\cdot M)^T=H\cdot M^T=(H\mathbf 1_{[0,T]})\cdot M$; $\mathbb E[(H\cdot M)_t(K\cdot N)_t]=\mathbb E\int_0^tH_sK_s\,d\langle M,N\rangle_s$.

**Localisation.** For $M$ a continuous local martingale and $H\in L^2_{\rm loc}(M)$, with
$T_n=\inf\{t:\int_0^tH^2d\langle M\rangle+|M_t|\ge n\}$, set $H\cdot M=H\mathbf 1_{[0,T_n]}\cdot M^{T_n}$ on $[0,T_n]$
(consistent by the stopping rule). The result is a continuous local martingale, in general **not** a martingale; it is
an $\mathbb H^2$ martingale iff $\mathbb E\int_0^\infty H^2d\langle M\rangle<\infty$.
**Semimartingales:** $X=X_0+M+A$, $H$ locally bounded progressive: $H\cdot X=H\cdot M+H\cdot A$ (Stieltjes part pathwise).

**Stochastic dominated convergence (LG 5.1).** If $H^n\to H$ pointwise and $|H^n|\le K$ with $K$ locally bounded
progressive, then $\sup_{s\le t}|(H^n\cdot X)_s-(H\cdot X)_s|\to0$ in probability. **Riemann sums:** for $H$ adapted
and continuous (or left-continuous, locally bounded) and partitions with mesh $\to0$,
$$\sum_iH_{t_i}(X_{t_{i+1}}-X_{t_i})\ \xrightarrow{\ \mathbb P\ }\ \int_0^tH_s\,dX_s\quad(\text{left endpoint only}).$$

**Endpoints matter.** On $[0,t]$ with $W$ a BM: left sums $\to\tfrac12(W_t^2-t)$; midpoint-average sums
$\sum\tfrac12(W_{t_i}+W_{t_{i+1}})\Delta W\to\tfrac12W_t^2$ (exactly $\tfrac12W_t^2$ for every partition); right sums
$\to\tfrac12(W_t^2+t)$. The left-sum $L^2$ error is $\tfrac12\|\sum(\Delta W)^2-t\|_2=\tfrac12\sqrt{2\sum(\Delta t_i)^2}=t/\sqrt{2n}$ on a uniform grid.

**Stratonovich integral.** For continuous semimartingales $X,Y$: $\int_0^tY\circ dX=\int_0^tY\,dX+\tfrac12\langle Y,X\rangle_t$,
the limit of $\sum\tfrac12(Y_{t_i}+Y_{t_{i+1}})\Delta X$. It obeys the ordinary chain rule ($f\in C^3$):
$f(X_t)=f(X_0)+\int f'(X)\circ dX$, is not a local martingale in general, and is the limit of ODEs driven by smooth
approximations of $W$ (Wong–Zakai; rough-path view in FH Ch. 5 and Unit 15b).

**Wiener integral as special case.** For deterministic $f\in L^2[0,t]$, $\int_0^tf\,dW\sim N(0,\int_0^tf^2)$ — the white-noise isometry of Unit 04.

**Proofs to write out.** Isometry and extension (density of elementary processes); the bracket characterisation;
stochastic DCT.

## Common pitfalls
- Using $\mathbb E[(H\cdot M)_t]=0$ for a local martingale integral without checking $\mathbb E\int H^2d\langle M\rangle<\infty$ (counterexample: $1/|B_t|=1/|B_0|-\int_0^tB_s\cdot dB_s/|B_s|^3$ in 3-d is a stochastic integral and a strict local martingale, Unit 06).
- Integrands that are adapted but not progressive (or not predictable when $M$ has jumps — Unit 14).
- Approximating with right-endpoint sums and calling the limit Itô.
- Converting Itô ↔ Stratonovich when $Y$ is not a semimartingale: $\int Y\circ dX$ needs $\langle Y,X\rangle$, so $Y=f'(X)$ requires $f\in C^2$ at least (and $C^3$ for the clean chain rule).
- Forgetting that $\langle M\rangle$ need not be absolutely continuous: $L^2(M)$ is weighted by $d\langle M\rangle$, not $dt$.

## Code patterns

Left / midpoint-average / right sums and the $n^{-1/2}$ rate.
```python
import numpy as np
rng, P, t = np.random.default_rng(17), 20_000, 1.0
ns = np.array([16, 32, 64, 128, 256, 512])
err = {k: [] for k in ("left", "mid", "right")}
for n in ns:
    dW = rng.standard_normal((P, n)) * np.sqrt(t / n)
    W = np.concatenate([np.zeros((P, 1)), np.cumsum(dW, 1)], 1)
    WT = W[:, -1]
    sums = {"left": (W[:, :-1] * dW).sum(1), "right": (W[:, 1:] * dW).sum(1),
            "mid": (0.5 * (W[:, :-1] + W[:, 1:]) * dW).sum(1)}
    lim = {"left": 0.5*(WT**2 - t), "right": 0.5*(WT**2 + t), "mid": 0.5*WT**2}
    for k in err: err[k].append(np.sqrt(np.mean((sums[k] - lim[k])**2)))
slope = np.polyfit(np.log(1/ns), np.log(err["left"]), 1)[0]     # ~0.5; "mid" error ~ machine eps
```

Itô isometry with a stopped integrand $H_t=\sin(W_t)\mathbf 1_{t\le\tau}$: compute both sides on the same paths; report the difference with its standard error.

## Self-check questions
1. Prove the isometry for elementary integrands. Which step uses $\mathcal F_{t_i}$-measurability of $H_{(i)}$?
2. Show that the characterisation $\langle H\cdot M,N\rangle=H\cdot\langle M,N\rangle$ implies associativity.
3. Why does the midpoint-average sum give $\tfrac12W_t^2$ for every partition, while the true midpoint sum $\sum W_{(t_i+t_{i+1})/2}\Delta W$ only converges to it?
4. Give $H\in L^2_{\rm loc}(W)\setminus L^2(W)$ on $[0,1]$ such that $\int_0^1H\,dW$ is well defined.
5. State the stochastic DCT and use it to prove the Riemann-sum approximation for continuous adapted $H$.
6. Convert $\int_0^tW_s^2\circ dW_s$ to Itô form and compute its expectation.
7. Why does the construction for general $\langle M\rangle$ need progressive, not just adapted, integrands (KS 3.2)?
