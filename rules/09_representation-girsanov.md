# Unit 09 - Martingale representation and Girsanov's theorem

> **Class** - 09 (deck: Aula/class-09/class-09-representation-girsanov.pdf; lab: Labs/lab-09-representation-girsanov/)
> **Main book** - Le Gall (LG) 5.4 "The Representation of Martingales as Stochastic Integrals", 5.5 "Girsanov's Theorem", 5.6 "A Few Applications of Girsanov's Theorem" (PDF pp. 139–162)
> **Other refs** - Karatzas–Shreve (KS) 3.4.D "Brownian martingales as stochastic integrals", 3.4.E "Brownian functionals as stochastic integrals", 3.5 "The Girsanov Theorem" (A–D, incl. "Brownian motion with drift", "The Novikov condition") (PDF pp. 203–223); Steele (ST) Ch. 12–13; Øksendal (OK) 4.3, 8.6; Arguin (AR) Ch. 9; Klebaner (KL) 10.1–10.4; Applebaum (AP) 5.1–5.3 (jump case, preview); exercises with solutions: Chin–Nel–Ólafsson (CON) Ch. 4 (change of measure)
> **Model course** - CMU 21-880 (Iyer, Fall 2013) L12–L13 (representation, orthogonal decomposition), L17–L18 (Girsanov, BM with drift, exponential martingales); Columbia Math G4153 (Karatzas) L24–L25; Karatzas G8263/G7260 (Clark–Ocone)

---
## Learning goals
- Prove that every square-integrable Brownian functional is a constant plus an Itô integral; extend to local martingales of the Brownian filtration.
- State Clark–Ocone (proof in Unit 15a) and compute integrands by hand for polynomial and exponential functionals.
- Prove Girsanov for continuous local martingales and apply Novikov/Kazamaki; recognise strict-local-martingale densities.
- Use Cameron–Martin, BM with drift and its passage times; obtain weak solutions by Girsanov (link to Unit 10).

## Key concepts

**Martingale representation (LG 5.4; KS 3.4.D).** Let $(\mathcal F_t)$ be the (completed) filtration of a $d$-dimensional BM
$B$. For every $Z\in L^2(\mathcal F_\infty)$ there is a unique progressive $H$ with $\mathbb E\int_0^\infty|H_s|^2ds<\infty$ and
$$Z=\mathbb E Z+\int_0^\infty H_s\cdot dB_s .$$
Proof: the set of $Z$ so representable is closed in $L^2$ (isometry); it contains
$\mathcal E(\int f\cdot dB)_\infty$ for deterministic step $f$; these are total in $L^2(\mathcal F_\infty)$ (if $Y\perp$ all of them,
then $\mathbb E[Y\,e^{\sum\langle u_j,B_{t_j}\rangle}]=0$, analytic continuation ⇒ $Y=0$). **Corollaries:** every
$(\mathcal F_t)$-local martingale is continuous and equals $M_0+\int H\cdot dB$ with $H\in L^2_{\rm loc}$; every
$(\mathcal F_t)$-stopping time is predictable. (Fails for filtrations larger than that of $B$ — e.g. with an independent
Poisson process.)

**Clark–Ocone (statement).** For $F\in\mathbb D^{1,2}$ (Malliavin-differentiable), $H_t=\mathbb E[D_tF\mid\mathcal F_t]$.
Example: $F=W_T^3$: $D_tF=3W_T^2$, $\mathbb E[3W_T^2\mid\mathcal F_t]=3(W_t^2+T-t)$; check via Itô on
$\mathbb E[W_T^3\mid\mathcal F_t]=W_t^3+3W_t(T-t)$.

**Girsanov (LG 5.5; KS 3.5).** Let $\mathbb Q\sim\mathbb P$ on $\mathcal F_\infty$ (or $\mathbb Q\ll\mathbb P$ on each $\mathcal F_t$)
with density process $D_t=\frac{d\mathbb Q}{d\mathbb P}\big|_{\mathcal F_t}$, assumed continuous, so $D=\mathcal E(L)$ with
$L=\int D^{-1}dD$. If $M$ is a continuous $\mathbb P$-local martingale, then
$$\widetilde M=M-\langle M,L\rangle=M-\int_0^\cdot D_s^{-1}\,d\langle M,D\rangle_s$$
is a continuous $\mathbb Q$-local martingale, with the same bracket $\langle\widetilde M\rangle=\langle M\rangle$ (QV is a pathwise
limit, invariant under equivalent change of measure). For BM and $L=\int\theta\cdot dB$: $\widetilde B=B-\int\theta\,ds$ is a
$\mathbb Q$-BM (Lévy). Proof: $D\widetilde M$ is a $\mathbb P$-local martingale by Itô's product rule; Bayes:
$X$ is a $\mathbb Q$-local martingale iff $XD$ is a $\mathbb P$-local martingale.

**When is $\mathcal E(L)$ a martingale?**
- **Novikov:** $\mathbb E\exp(\tfrac12\langle L\rangle_\infty)<\infty$ ⇒ $\mathcal E(L)$ is a UI martingale.
- **Kazamaki:** $\exp(\tfrac12L)$ is a UI submartingale ⇒ same (weaker hypothesis).
- **Beneš (linear growth):** for $L=\int\theta(s,B)\cdot dB$ with $|\theta(s,\omega)|\le K(1+\sup_{u\le s}|\omega(u)|)$,
  $\mathcal E(L)$ is a martingale on each $[0,T]$ (KS Cor. 3.5.16, after Beneš (1971); proved from the Novikov condition on short intervals).
- Otherwise $\mathcal E(L)$ is a positive supermartingale with $\mathbb E\,\mathcal E(L)_T<1$ possible: in 3-d,
  $Z_t=|x|/|B_t|=\mathcal E(-\int|B|^{-2}B\cdot dB)_t$ has $\mathbb E Z_T=2\Phi(|x|/\sqrt T)-1<1$ (Unit 06). Then $Z_T\cdot\mathbb P$ has total
  mass $<1$ — not a probability measure; this is where Girsanov breaks and where bubbles live (Unit 16).

**Cameron–Martin.** For $h(t)=\int_0^t\dot h$, $\dot h\in L^2$, the law of $B+h$ is equivalent to Wiener measure with
density $\exp(\int\dot h\,dB-\tfrac12\int\dot h^2)$; for $h\notin H^1$ the laws are mutually singular.

**BM with drift (KS 3.5.C).** For $X_t=W_t+\mu t$, $\tau_a=\inf\{t:X_t=a\}$, $a>0$:
$\mathbb P(\tau_a\le t)$ from Girsanov + reflection; $\mathbb P(\tau_a<\infty)=1$ if $\mu\ge0$, $=e^{2\mu a}$ if $\mu<0$; density
$\frac{a}{\sqrt{2\pi t^3}}e^{-(a-\mu t)^2/2t}$ (inverse Gaussian). **Importance sampling:** under $\mathbb Q$ with drift $a$,
$\mathbb P(\max_{t\le1}W_t\ge a)=\mathbb E_{\mathbb Q}[\mathbf 1_{\tau_a\le1}\,e^{-aW_{\tau_a}+a^2\tau_a/2}]=\mathbb E_{\mathbb Q}[\mathbf 1_{\tau_a\le1}e^{-a^2+a^2\tau_a/2}]$
(optional stopping of the density at $\tau_a\wedge1$).

**Weak existence by Girsanov (KS 5.3.B).** For bounded measurable (or linear-growth) $b$, start from a BM $X$ and change
measure with $\mathcal E(\int b(s,X)dX)$: under $\mathbb Q$, $X$ solves $dX=b(t,X)dt+d\widetilde W$ weakly — no regularity on
$b$ needed.

**A moment trap.** $\mathcal E(\int W\,dW)_T=\exp(\tfrac12(W_T^2-T)-\tfrac12\int_0^TW^2)$ has mean 1 (Beneš), but
$\mathbb E_{\mathbb P}[\mathcal E_T^2]=e^{-T}(\cosh\sqrt2T-\sqrt2\sinh\sqrt2T)^{-1/2}$ (from
$\mathbb E\exp(\alpha W_T^2-\tfrac{\beta^2}2\int_0^TW^2)=(\cosh\beta T-\tfrac{2\alpha}\beta\sinh\beta T)^{-1/2}$), which is infinite once
$T\ge\operatorname{atanh}(1/\sqrt2)/\sqrt2\approx0.623$: a Monte Carlo check of $\mathbb E\,\mathcal E_T=1$ then has infinite variance.

**Proofs to write out.** Girsanov; Novikov ⇒ $\mathcal E$ is a UI martingale; representation via density of exponentials in $L^2$.

## Common pitfalls
- Changing measure with a density that is only a local martingale; check $\mathbb E D_T=1$ first.
- Girsanov on $[0,\infty)$: $\mathbb Q$ and $\mathbb P$ are typically singular on $\mathcal F_\infty$ (BM with drift: $W_t/t\to\mu$ vs $0$) even when equivalent on each $\mathcal F_T$.
- Applying the representation theorem in a filtration not generated by the BM.
- Getting the sign of the drift wrong: under $\mathbb Q=\mathcal E(\int\theta dB)\cdot\mathbb P$, $B=\widetilde B+\int\theta\,ds$ — $B$ *gains* drift $\theta$.
- Monte Carlo of a density with heavy tails: always check $\mathbb E D^2<\infty$ (see the moment trap).

## Code patterns

Exact importance sampling for $\mathbb P(\max_{t\le1}W_t\ge a)$: sample $\tau_a$ under drift $a$ as an inverse Gaussian.
```python
import numpy as np
from scipy.stats import norm, invgauss
rng, a, P = np.random.default_rng(29), 4.0, 1_000_000
# hitting time of level a by BM with drift mu=a: IG(mean a/mu=1, shape a^2)
tau = invgauss.rvs(mu=1.0 / a**2, scale=a**2, size=P, random_state=rng)   # scipy: mean = mu*scale
w = np.where(tau <= 1.0, np.exp(-a**2 + 0.5 * a**2 * tau), 0.0)
est, se, exact = w.mean(), w.std() / np.sqrt(P), 2 * norm.sf(a)
vr = exact * (1 - exact) / w.var()                                         # variance-reduction factor
```

## Self-check questions
1. Prove the totality of $\{\mathcal E(\int f\,dB)_\infty:f\text{ deterministic step}\}$ in $L^2(\mathcal F_\infty)$.
2. Find the integrand $H$ for $F=\int_0^TW_s\,ds$ and for $F=e^{W_T}$.
3. Prove Girsanov via Bayes' formula for conditional expectations under $\mathbb Q$.
4. Show Novikov holds for bounded $\theta$ and deduce weak existence for $dX=b(X)dt+dW$ with bounded measurable $b$.
5. Compute $\mathbb P(\tau_a<\infty)$ for BM with drift $\mu<0$ by Girsanov.
6. Why is $|x|/|B_t|$ (3-d) not a valid density process? What does $\mathbb E Z_T<1$ mean for the would-be $\mathbb Q$?
7. Verify the moment-trap formula at $\alpha=\tfrac12,\beta=1$ (it must give $e^{T/2}$) and find where $\mathbb E\,\mathcal E_T^2$ blows up.
