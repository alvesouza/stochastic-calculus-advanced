# Unit 01 - Measure-theoretic probability and conditional expectation

> **Class** - 01 (deck: Aula/class-01/class-01-measure-conditional-expectation.pdf; lab: Labs/lab-01-measure-conditional-expectation/)
> **Main book** - Schilling, *Measures, Integrals and Martingales* 2nd ed. (SMIM) Ch. 3–6, 8–14, 20, 22, 27
> **Other refs** - Resnick (RE) Ch. 1–6, 10.1 "Prelude to Conditional Expectation: The Radon-Nikodym Theorem", 10.2–10.3 (+ RES solution manual, scan); Çinlar (CI) I.1–I.6, II.1–II.5, IV.1–IV.4; Le Gall (LG) App. A1 "The Monotone Class Lemma" (PDF p. 272); Øksendal (OK) App. B–C; free: Durrett *PTE* 5th ed. <https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf>, van Handel ACM 217 notes <https://web.math.princeton.edu/~rvan/acm217/ACM217.pdf>
> **Model course** - Columbia Math G4153 (Karatzas, schedule dated Spring 2004) L1 "conditional expectations and probabilities; least-squares prediction"; CMU 21-880 (Geng, Fall 2017) §3.1 review; Columbia STAT GR6302 (Nutz, Spring 2024) "conditional distributions and expectations"

---
## Learning goals
- Build measures from set functions (π–λ, Carathéodory) and know exactly which uniqueness statement each construction needs.
- Use the convergence theorems (monotone, Fatou, dominated, Vitali) with their hypotheses checked.
- Construct $\mathbb E[X\mid\mathcal G]$ twice (Radon–Nikodým; $L^2$ projection + extension) and prove its properties.
- Recognise uniform integrability as *the* condition for passing limits through expectations.
- State Kolmogorov's extension theorem and regular conditional distributions, and say where each is used later (Units 04, 11).

## Key concepts

**σ-algebras and generators.** A π-system is closed under finite intersections; a λ-system (Dynkin system) contains
$\Omega$, is closed under proper differences and increasing unions. **Dynkin's π–λ theorem:** if $\mathcal P$ is a
π-system contained in a λ-system $\mathcal L$, then $\sigma(\mathcal P)\subseteq\mathcal L$. *Consequence:* two
probability measures that agree on a π-system agree on the σ-algebra it generates (SMIM Ch. 5). The functional form
is the monotone class lemma (LG App. A1).

**Carathéodory extension (SMIM Ch. 6).** A pre-measure on a semiring (or ring) extends to a measure on the generated
σ-algebra; the extension is unique when the pre-measure is σ-finite. Lebesgue measure, product measures and Wiener
measure all come from this route.

**Integral and convergence (SMIM Ch. 9–12).**
- *Monotone convergence:* $0\le f_n\uparrow f$ ⇒ $\int f_n\uparrow\int f$.
- *Fatou:* $f_n\ge0$ ⇒ $\int\liminf f_n\le\liminf\int f_n$.
- *Dominated convergence:* $f_n\to f$ a.e., $|f_n|\le g\in L^1$ ⇒ $\int|f_n-f|\to0$.
- $L^p$ is a Banach space (Riesz–Fischer; SMIM Ch. 13); $L^2$ is a Hilbert space.

**Uniform integrability (SMIM Ch. 22).** $\{X_i\}$ is UI if $\lim_{K\to\infty}\sup_i\mathbb E[|X_i|\mathbf 1_{|X_i|>K}]=0$.
Sufficient: $\sup_i\mathbb E\,\phi(|X_i|)<\infty$ with $\phi(x)/x\to\infty$ (de la Vallée-Poussin), e.g. bounded in $L^p$, $p>1$.
**Vitali:** $X_n\to X$ in probability and $\{X_n\}$ UI ⇔ $X_n\to X$ in $L^1$ (with $X\in L^1$).
Key example of the converse failing: $X_n=n\mathbf 1_{(0,1/n)}$ on $([0,1],\text{Leb})$, $X_n\to0$ a.s., $\mathbb E X_n=1$.

**Product measures and Fubini–Tonelli (SMIM Ch. 14).** Tonelli for $f\ge0$ measurable on $\sigma$-finite products;
Fubini for $f\in L^1(\mu\otimes\nu)$. Used constantly as $\mathbb E\int_0^T|H_s|\,ds=\int_0^T\mathbb E|H_s|\,ds$ —
which needs **joint measurability** of $(s,\omega)\mapsto H_s(\omega)$ (progressive measurability, Unit 03).

**Radon–Nikodým (SMIM Ch. 20; RE 10.1).** If $\nu\ll\mu$, both σ-finite, there is $f\ge0$ with $\nu(A)=\int_Af\,d\mu$,
unique $\mu$-a.e. The density $d\mathbb Q/d\mathbb P$ is the start of Girsanov (Unit 09).

**Conditional expectation.** For $X\in L^1(\Omega,\mathcal F,\mathbb P)$ and a sub-σ-algebra $\mathcal G$,
$Y=\mathbb E[X\mid\mathcal G]$ is the a.s.-unique $\mathcal G$-measurable integrable $Y$ with
$$\mathbb E[X\mathbf 1_G]=\mathbb E[Y\mathbf 1_G]\qquad\forall G\in\mathcal G .$$
- *Route 1 (RN):* for $X\ge0$, $\nu(G)=\mathbb E[X\mathbf 1_G]$ is $\ll\mathbb P|_{\mathcal G}$; $Y=d\nu/d\mathbb P|_{\mathcal G}$.
- *Route 2 (projection; SMIM Ch. 27):* on $L^2$, $Y$ is the orthogonal projection onto the closed subspace
  $L^2(\mathcal G)$: $\mathbb E[(X-Y)Z]=0$ for all $Z\in L^2(\mathcal G)$; it minimises $\mathbb E(X-Z)^2$
  (least-squares prediction). Extend to $L^1$ by monotone limits of $X\wedge n$ and density of $L^2$ in $L^1$, using
  $\|\mathbb E[X\mid\mathcal G]\|_1\le\|X\|_1$.

**Properties** (all a.s.): linearity; positivity; tower $\mathbb E[\mathbb E[X\mid\mathcal G]\mid\mathcal H]=\mathbb E[X\mid\mathcal H]$
for $\mathcal H\subseteq\mathcal G$; pulling out what is known, $\mathbb E[ZX\mid\mathcal G]=Z\,\mathbb E[X\mid\mathcal G]$
for $\mathcal G$-measurable $Z$ with $ZX\in L^1$; independence, $\mathbb E[X\mid\mathcal G]=\mathbb E X$ if
$\sigma(X)\perp\mathcal G$; conditional monotone/Fatou/dominated convergence; **conditional Jensen**
$\varphi(\mathbb E[X\mid\mathcal G])\le\mathbb E[\varphi(X)\mid\mathcal G]$ for convex $\varphi$ with $\varphi(X)\in L^1$
(proof: $\varphi=\sup$ of countably many affine functions). **The family $\{\mathbb E[X\mid\mathcal G]:\mathcal G\subseteq\mathcal F\}$
is UI** — the fact behind closure of martingales (Unit 02).

**Freezing lemma.** If $X$ is $\mathcal G$-measurable, $Y\perp\mathcal G$, $\phi$ measurable with $\phi(X,Y)\in L^1$, then
$\mathbb E[\phi(X,Y)\mid\mathcal G]=\Phi(X)$ with $\Phi(x)=\mathbb E\phi(x,Y)$. This is how every Markov computation
for BM is done (Unit 05).

**Regular conditional distributions and Kolmogorov extension (statements).** On a Polish space, $\mathbb P(X\in\cdot\mid\mathcal G)$
has a version that is a probability kernel. A consistent family of finite-dimensional laws on $\mathbb R^{[0,\infty)}$
is the law of a process (Kolmogorov) — but events like "the path is continuous" are not in the product σ-algebra, so
continuity needs Kolmogorov–Čentsov (Unit 04).

**Conditional independence.** $\mathcal A\perp\mathcal B\mid\mathcal G$ iff $\mathbb P(A\cap B\mid\mathcal G)=\mathbb P(A\mid\mathcal G)\mathbb P(B\mid\mathcal G)$;
equivalently $\mathbb E[\mathbf 1_A\mid\mathcal B\vee\mathcal G]=\mathbb E[\mathbf 1_A\mid\mathcal G]$. The Markov property is a conditional independence of past and future given the present.

**Proofs to write out.** Existence and uniqueness of $\mathbb E[X\mid\mathcal G]$ (both routes); conditional dominated
convergence and conditional Jensen; Vitali (UI + convergence in probability ⇔ $L^1$ convergence).

## Common pitfalls
- Treating $\mathbb E[X\mid\mathcal G]$ as a number, or as defined pointwise: it is an equivalence class; statements hold a.s.
- Conditioning on a null event $\{Y=y\}$ by the elementary formula: use a regular conditional distribution (Borel–Kolmogorov paradox).
- Using DCT without a dominating function; a.s. convergence does **not** give $L^1$ convergence (need UI).
- Applying Fubini to a process that is only measurable in $\omega$ for each fixed $t$.
- Assuming $\mathcal G$-measurability of $\mathbb E[X\mid\mathcal G]$ for an augmented vs non-augmented σ-algebra interchangeably; null sets matter in continuous time (usual conditions, Unit 03).
- Uniqueness of measures from agreement on a class that is not a π-system.

## Code patterns

Conditional expectation on the dyadic σ-algebra $\mathcal F_n=\sigma([k2^{-n},(k+1)2^{-n}))$ is a cell average.
```python
import numpy as np
from scipy.integrate import quad

def cond_exp_dyadic(f, n):
    """E[f(U) | F_n] for U ~ Unif[0,1]: value on each dyadic cell (exact, by quadrature)."""
    edges = np.linspace(0.0, 1.0, 2**n + 1)
    return np.array([quad(f, a, b)[0] / (b - a) for a, b in zip(edges[:-1], edges[1:])])

def l2_error(f, n):
    """|| f(U) - E[f(U)|F_n] ||_2 by quadrature on each cell."""
    edges, m = np.linspace(0.0, 1.0, 2**n + 1), cond_exp_dyadic(f, n)
    return np.sqrt(sum(quad(lambda u: (f(u) - mk)**2, a, b)[0]
                       for a, b, mk in zip(edges[:-1], edges[1:], m)))

ns = np.arange(2, 9)
err = [l2_error(np.sin, n) for n in ns]                  # Lipschitz f
slope = np.polyfit(np.log(2.0**-ns), np.log(err), 1)[0]   # expect ~1
```

Orthogonality check with a seeded MC: draw $U$, form $X-\mathbb E[X\mid\mathcal F_n]$ and test against random
$\mathcal F_n$-measurable $Z=g(\lfloor 2^nU\rfloor)$; report mean and standard error (3-SE rule, `Labs/README.md`).

## Self-check questions
1. Show that $\mathbb E[X\mid\mathcal G]$ is the $L^2$ projection, and that projection minimises mean squared error over $L^2(\mathcal G)$.
2. Prove conditional Jensen. Where is the countable representation of a convex function used?
3. Give an a.s.-convergent sequence that does not converge in $L^1$, and identify which part of Vitali fails.
4. Prove that $\{\mathbb E[X\mid\mathcal G]\}_{\mathcal G\subseteq\mathcal F}$ is uniformly integrable for fixed $X\in L^1$.
5. Why does agreement of two laws on cylinder sets $\{X_{t_1}\in A_1,\dots,X_{t_n}\in A_n\}$ identify the law of a process, but not decide whether its paths are continuous?
6. State and prove the freezing lemma; use it to compute $\mathbb E[e^{W_t}\mid\mathcal F_s]$ for a BM $W$.
7. If $\mathbb Q\ll\mathbb P$ with density $Z$, express $\mathbb E_{\mathbb Q}[X\mid\mathcal G]$ through $\mathbb P$-conditional expectations (Bayes formula).
