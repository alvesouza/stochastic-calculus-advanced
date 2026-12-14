# Unit 11 - Markov processes, generators and the martingale problem

> **Class** - 11 (deck: Aula/class-11/class-11-markov-generators-martingale-problem.pdf; lab: Labs/lab-11-markov-generators-martingale-problem/)
> **Main book** - Le Gall (LG) Ch. 6 "General Theory of Markov Processes" (6.1 "General Definitions and the Problem of Existence", 6.2 "Feller Semigroups", 6.3 "The Regularity of Sample Paths", 6.4 "The Strong Markov Property", 6.5 "Three Important Classes of Feller Processes") (PDF pp. 163–196) and 8.3 "Solutions of Stochastic Differential Equations as Markov Processes" (PDF pp. 232–236); Karatzas–Shreve (KS) 5.4 "The Martingale Problem of Stroock and Varadhan" (A–F) (PDF pp. 334–351)
> **Other refs** - Øksendal (OK) 7.1–7.5, 8.3–8.5 (PDF pp. 145–191); Çinlar (CI) IX.1–IX.2; Applebaum (AP) 3.1–3.3 (Lévy generators); Schilling–Partzsch (SP) Ch. 6–7, 19; Klebaner (KL) 6.1–6.9; KS 5.5.A–B (time change, removal of drift; scale and speed)
> **Model course** - CMU 21-880 (Iyer, Fall 2013) L21–L22 (diffusions, Dynkin, generators, recurrence); Columbia STAT GR6302 (Nutz, Spring 2024) "introduction to Markov processes, diffusions" (catalog); Oxford C8.2 (Oberhauser) synopsis: generators, Hille–Yosida, martingale problems, speed and scale (search only); MIT 18.676 (Le Gall Ch. 6)

---
## Learning goals
- Move between transition kernels, semigroups, generators and resolvents; know what Hille–Yosida says.
- Prove Dynkin's formula and use it for exit times and hitting probabilities.
- Show Feller processes have càdlàg modifications and the strong Markov property.
- Formulate the Stroock–Varadhan martingale problem, prove its equivalence with weak solutions, and use well-posedness ⇒ strong Markov.
- Compute scale functions, speed measures and boundary behaviour of one-dimensional diffusions.

## Key concepts

**Transition semigroups (LG 6.1).** A family of kernels $(Q_t)$ on $E$ with $Q_0=\mathrm{Id}$, $Q_{t+s}=Q_tQ_s$
(Chapman–Kolmogorov). $X$ is Markov with semigroup $Q$ if $\mathbb E[f(X_{t+s})\mid\mathcal F_s]=Q_tf(X_s)$. Existence of a
process from $(Q_t)$ and an initial law: Kolmogorov extension.

**Feller semigroups (LG 6.2).** On $C_0(E)$ ($E$ locally compact, separable): $Q_tf\in C_0$, $0\le Q_tf\le1$ for $0\le f\le1$,
$\|Q_tf-f\|\to0$ as $t\downarrow0$. **Generator** $Lf=\lim_{t\downarrow0}(Q_tf-f)/t$ on $D(L)=\{f:\text{limit exists in sup norm}\}$;
**resolvent** $R_\lambda f=\int_0^\infty e^{-\lambda t}Q_tf\,dt=(\lambda-L)^{-1}f$. Key identities:
$\frac{d}{dt}Q_tf=LQ_tf=Q_tLf$ for $f\in D(L)$; $Q_tf-f=\int_0^tQ_sLf\,ds$.
**Hille–Yosida (statement):** a densely defined operator $L$ on $C_0(E)$ generates a Feller semigroup iff it satisfies the
positive maximum principle and $\lambda-L$ has dense range for some $\lambda>0$.
Examples: BM, $L=\tfrac12\Delta$; OU, $Lf=-\kappa xf'+\tfrac12\sigma^2f''$; Poisson, $Lf(x)=\lambda(f(x+1)-f(x))$;
Lévy (Unit 14): Lévy–Khintchine integro-differential operator.

**Path regularity and strong Markov (LG 6.3–6.4).** A Feller process has a càdlàg modification (via the supermartingales
$e^{-\lambda t}R_\lambda f(X_t)$ and their regularity), and with the augmented filtration it is strong Markov.

**Martingales from the generator.** For $f\in D(L)$, $M^f_t=f(X_t)-f(X_0)-\int_0^tLf(X_s)\,ds$ is a martingale.
**Dynkin's formula:** for a stopping time $\tau$ with $\mathbb E_x\tau<\infty$, $\mathbb E_xf(X_\tau)=f(x)+\mathbb E_x\int_0^\tau Lf(X_s)ds$.
Example: exit time of BM from the ball $B(0,R)$ in $\mathbb R^d$: $f(x)=|x|^2$ gives $\mathbb E_x\tau=(R^2-|x|^2)/d$.

**Martingale problem (KS 5.4).** Given $a=\sigma\sigma^\top$ and $b$, let $\mathcal A f=\tfrac12\sum a_{ij}\partial_{ij}f+\sum b_i\partial_if$.
A probability $\mathbb P$ on $C([0,\infty),\mathbb R^d)$ solves the martingale problem for $(\mathcal A,x)$ if
$\mathbb P(\omega_0=x)=1$ and $f(\omega_t)-f(\omega_0)-\int_0^t\mathcal Af(\omega_s)ds$ is a $\mathbb P$-martingale for every
$f\in C_c^\infty$ (equivalently $C^2$ with localisation). **Equivalence (KS 5.4.B):** solutions of the martingale problem
are exactly the laws of weak solutions of $dX=b(X)dt+\sigma(X)dW$. Proof of ⇐: Itô. Proof of ⇒: $f=x_i$ and $x_ix_j$
(localised) show $M=X-\int b$ is a continuous local martingale with $\langle M^i,M^j\rangle=\int a_{ij}$; then build $W$
by a martingale representation (enlarging the space if $\sigma$ is degenerate).
**Well-posedness ⇒ strong Markov (KS 5.4.C):** if the problem has exactly one solution for each starting point, the family
is strong Markov (via regular conditional probabilities of the shifted path, which again solve the problem).
**Stroock–Varadhan (statement):** $a$ bounded, continuous, uniformly positive definite and $b$ bounded measurable ⇒ well-posed.

**SDE solutions as Markov processes (LG 8.3).** Under Lipschitz coefficients, $x\mapsto X^x$ is continuous in probability and
the solution is a Feller (strong Markov) diffusion with generator $\mathcal A$ on $C^2_c$.

**One-dimensional diffusions (KS 5.5; OK 7–8).** For $dX=b(X)dt+\sigma(X)dW$ on $(l,r)$ with $\sigma>0$:
scale $p(x)=\int_c^x\exp\bigl(-\int_c^y\frac{2b}{\sigma^2}dz\bigr)dy$ (so $p(X)$ is a local martingale, $\mathcal Ap=0$),
speed density $m(x)=\frac{2}{\sigma^2(x)p'(x)}$. Exit probabilities: $\mathbb P_x(\tau_a<\tau_b)=\frac{p(b)-p(x)}{p(b)-p(a)}$.
If $\int_l^rm<\infty$ the normalised speed measure is the stationary law. Examples: OU, stationary $N(0,\sigma^2/2\kappa)$;
CIR, stationary Gamma with shape $2\kappa\theta/\sigma^2$ and rate $2\kappa/\sigma^2$. Boundaries: Feller classification
(regular, exit, entrance, natural) from integrability of $p$ and $m$ near the endpoint.

**Proofs to write out.** Dynkin's formula; martingale-problem solution ⇔ weak solution (KS 5.4.B); Feller ⇒ càdlàg
modification and strong Markov (LG 6.3–6.4).

## Common pitfalls
- Treating every $C^2$ function as in $D(L)$ of a Feller semigroup on $C_0$: compact support or decay is needed.
- Dynkin's formula with $\mathbb E_x\tau=\infty$ (BM hitting a level): apply it to $\tau\wedge n$ and justify the limit.
- Forgetting the factor $\tfrac12$ in $a=\sigma\sigma^\top$ vs $\mathcal A$; it changes speed measures by 2.
- Assuming the martingale problem determines $\sigma$: only $a=\sigma\sigma^\top$ is identified.
- Concluding stationarity from $\int m<\infty$ without checking boundaries are not exit/regular-absorbing.

## Code patterns

Generator of OU by exact transition and Gauss–Hermite quadrature: $(Q_hf-f)/h\to\mathcal Af$, error $O(h)$.
```python
import numpy as np
kap, sig, x = 1.5, 0.7, 0.8
f   = lambda y: np.sin(y)
Af  = lambda y: -kap*y*np.cos(y) - 0.5*sig**2*np.sin(y)
gh_x, gh_w = np.polynomial.hermite_e.hermegauss(60)                 # weight e^{-z^2/2}
def Qh_f(h):
    m, v = x*np.exp(-kap*h), sig**2*(1 - np.exp(-2*kap*h))/(2*kap)
    return np.sum(gh_w * f(m + np.sqrt(v)*gh_x)) / np.sqrt(2*np.pi)
hs = 2.0 ** -np.arange(3, 10)
err = [abs((Qh_f(h) - f(x))/h - Af(x)) for h in hs]
slope = np.polyfit(np.log(hs), np.log(err), 1)[0]                   # ~1
```
CIR: same with `scipy.stats.ncx2` (scaled) and `scipy.integrate.quad`.

## Self-check questions
1. Show $\frac{d}{dt}Q_tf=Q_tLf$ for $f\in D(L)$ and deduce $R_\lambda=(\lambda-L)^{-1}$.
2. Prove Dynkin's formula and compute $\mathbb E_x\tau$ for BM leaving a ball.
3. Prove that a weak solution's law solves the martingale problem, and sketch the converse.
4. Why does well-posedness imply the strong Markov property? What object carries the proof?
5. Compute the scale function and speed measure of CIR; verify the stationary Gamma law and the role of $2\kappa\theta\ge\sigma^2$ at $0$.
6. Give the generator of BM killed at rate $V(x)$ and connect it to Feynman–Kac (Unit 12).
7. State Hille–Yosida and check its hypotheses for $\tfrac12\Delta$ on $C_0(\mathbb R)$.
