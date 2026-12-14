# Lab 13 - Brownian local time three ways; Lévy's theorem; the occupation-times formula

> **Unit** - [rules/13_local-time-tanaka.md](../../rules/13_local-time-tanaka.md) · deck `Aula/class-13/class-13-local-time-tanaka.pdf`
> **Language** - Python · **Model course** - Princeton MAT 486, Nov 11 ("Local times and Tanaka's formula", KS 3.7); CMU 21-880 (Geng 2017) §3.5 (local times; Lévy's theorem for Brownian local time); Karatzas G7260 (Ray–Knight); Stanford MATH 237 catalog

## Goal
Estimate the local time $L^0_t$ of a Brownian motion by three approximations that the unit proves converge, check Lévy's identity $(|W|,L^0)\stackrel d=(M-W,M)$, and verify the occupation-times formula $\int_0^tf(W_s)\,ds=\int_{\mathbb R}f(a)L^a_t\,da$.

## Setup
- Notebook `Labs/lab-13-local-time-tanaka/lab-13-local-time-tanaka.ipynb`.
- $t=1$; paths with $2^{16}$ steps (subsample for coarser grids); $10^4$ paths unless stated. Seeded `numpy.random.default_rng(seed)`.
- Convention: $L^a$ is the semimartingale local time normalised so that Tanaka reads $|W_t-a|=|a|+\int_0^t\operatorname{sgn}(W_s-a)\,dW_s+L^a_t$ (density of occupation w.r.t. $da$, LG Ch. 9).

## Tasks
1. **Three estimators of $L^0_1$.**
   - $\varepsilon$-occupation: $L^{(1)}=\frac1{2\varepsilon}\int_0^1\mathbf 1_{\{|W_s|<\varepsilon\}}ds$.
   - Downcrossings: $L^{(2)}=2\varepsilon\,D_\varepsilon$, with $D_\varepsilon$ the number of downcrossings of $[0,\varepsilon]$ by $W$ on $[0,1]$ (equivalently $\varepsilon\times$ crossings of the band; state the constant you use and check it against $\mathbb E L^0_1=\sqrt{2/\pi}$).
   - Tanaka: $L^{(3)}=|W_1|-\sum_j\operatorname{sgn}(W_{t_j})\Delta W_j$.
   For $\varepsilon\in\{2^{-3},\dots,2^{-7}\}$ with $\varepsilon\gg\sqrt{\Delta t}$, compare means (vs $\sqrt{2/\pi}$) and pairwise mean $L^1$ differences. For the Tanaka estimator, refine the grid $2^{8},\dots,2^{16}$ and fit the convergence rate of its $L^2$ difference from the finest-grid value.
2. **Lévy's theorem.** With $M_t=\max_{s\le t}W_s$: compare the law of $L^{(3)}_1$ (finest grid) with that of $M_1\stackrel d=|N(0,1)|$ (KS), and the joint law $(|W_1|,L_1)$ vs $(M_1-W_1,M_1)$ through a 2-d binned chi-square or by KS on several linear combinations.
3. **Occupation-times formula.** For $f(x)=\mathbf 1_{[0,0.5]}(x)$, $f(x)=e^{-x^2}$, $f(x)=x^2\mathbf 1_{|x|\le1}$: compute the left side on the path; build $a\mapsto L^a_1$ on a grid of $a$ (spacing $0.01$) with the Tanaka estimator at each level; integrate $\int f(a)L^a_1da$; report the relative error path by path.
4. **Skorokhod reflection (short).** For $Y=-W$, $L_t=\max(0,\max_{s\le t}W_s)$ makes $Y+L\ge0$ and $L$ increases only when $Y+L=0$; check both properties on the grid.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| (a) agreement | the three estimators' means agree pairwise within 2% at the chosen $\varepsilon$, and each mean is within 3 SE of $\sqrt{2/\pi}$ | $\varepsilon$, grid $2^{16}$ |
| (a) convergence | fitted rate of the Tanaka estimator's $L^2$ error reported, and the error decreases monotonically with refinement | grid range |
| (b) Lévy | KS $p>0.01$ for $L_1$ vs $M_1$ | $10^4$ paths |
| (c) occupation formula | mean relative error $<1\%$ for all 3 test functions | level spacing, grid |

## Deliverable
Notebook with the estimator table, the convergence plot, the Lévy QQ plot, the occupation-formula table and a plot of $a\mapsto L^a_1$ for one path.

## Readings
P: LG Ch. 9 (PDF pp. 246–270). S: KS 3.6–3.7 (PDF pp. 224–261), 6.2–6.4 (survey, PDF pp. 423–459); AR 5.6; KL 8.7; CI VIII.5–VIII.6.
