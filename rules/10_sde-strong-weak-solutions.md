# Unit 10 - Stochastic differential equations: strong and weak solutions

> **Class** - 10 (deck: Aula/class-10/class-10-sde-strong-weak-solutions.pdf; lab: Labs/lab-10-sde-strong-weak-solutions/)
> **Main book** - Karatzas–Shreve (KS) Ch. 5 "Stochastic Differential Equations": 5.1 "Introduction", 5.2 "Strong Solutions" (A "Definitions", B "The Ito theory", C "Comparison results and other refinements", D "Approximations of stochastic differential equations"), 5.3 "Weak Solutions" (A "Two notions of uniqueness", B "Weak solutions by means of the Girsanov theorem", D "Results of Yamada and Watanabe on weak and strong solutions") (PDF pp. 304–333); 5.5 "A Study of the One-Dimensional Case" (C "Feller's test for explosions"), 5.6 "Linear Equations" (PDF pp. 352–385)
> **Other refs** - Le Gall (LG) 8.1 "Motivation and General Definitions", 8.2 "The Lipschitz Case", 8.4 "A Few Examples of Stochastic Differential Equations" (PDF pp. 221–231, 237–245); Øksendal (OK) 5.1–5.3 (PDF pp. 95–114); Klebaner (KL) 5.4, 5.7, 6.6; Kunita (KU) 3.4, Ch. 4 (image-only scan; stochastic flows); Arguin (AR) 7.5; Kloeden–Platen (KP) 4.5–4.7, 9.6–9.7, 10.2–10.3, 14.1 (scan with OCR layer); Glasserman (GL) 3.4 (CIR exact transition), 6.1 "Introduction" (Euler, convergence order)
> **Model course** - CMU 21-880 (Iyer, Fall 2013) L19–L20 (strong and weak solutions, Tanaka example, Girsanov weak existence); CMU 21-880 (Geng, Fall 2017) §3.6 (Yamada–Watanabe, comparison, Bessel); Princeton MAT 486 (Sly, Fall 2019) Nov 4–13; Karatzas G8263 ("Itô–Doeblin theory")

---
## Learning goals
- Prove existence and uniqueness of strong solutions under Lipschitz and linear-growth conditions, with moment bounds.
- Distinguish strong/weak existence and pathwise uniqueness/uniqueness in law; work through Tanaka's example.
- State and use Yamada–Watanabe (both the theorem and the Hölder-½ criterion), the comparison theorem and Feller's test.
- Solve linear SDEs explicitly; know the strong and weak orders of Euler–Maruyama and Milstein and how they are proved.

## Key concepts

**Setting.** $dX_t=b(t,X_t)\,dt+\sigma(t,X_t)\,dW_t$, $X_0=\xi$, $b:\mathbb R_+\times\mathbb R^d\to\mathbb R^d$,
$\sigma:\to\mathbb R^{d\times m}$. A **strong solution** is a process adapted to the augmented filtration of $(\xi,W)$ on a
given space; a **weak solution** is a triple (space, filtration, BM $W$, process $X$) chosen together.

**Itô's theorem (KS 5.2.B; LG 8.2).** If $|b(t,x)-b(t,y)|+|\sigma(t,x)-\sigma(t,y)|\le K|x-y|$ and
$|b(t,x)|^2+|\sigma(t,x)|^2\le K^2(1+|x|^2)$, and $\mathbb E|\xi|^2<\infty$, there is a unique (up to indistinguishability)
continuous strong solution, and $\mathbb E\sup_{t\le T}|X_t|^{2p}\le C(1+\mathbb E|\xi|^{2p})e^{CT}$. Proof: Picard iterates
$X^{(n+1)}=\xi+\int b(X^{(n)})ds+\int\sigma(X^{(n)})dW$; Doob/BDG + Cauchy–Schwarz give
$\mathbb E\sup_{s\le t}|X^{(n+1)}-X^{(n)}|^2\le C\int_0^t\mathbb E\sup_{u\le s}|X^{(n)}-X^{(n-1)}|^2ds\le\frac{(Ct)^n}{n!}C'$;
Borel–Cantelli gives uniform a.s. convergence. Uniqueness by **Gronwall**: $\phi(t)\le C\int_0^t\phi\Rightarrow\phi\equiv0$.
Locally Lipschitz coefficients: unique solution up to an explosion time.

**Two uniquenesses (KS 5.3.A).** *Pathwise uniqueness:* two solutions on the same space with the same $W$ and $\xi$ are
indistinguishable. *Uniqueness in law:* all weak solutions have the same law.

**Tanaka's example.** $dX=\mathrm{sgn}(X)\,dW$, $X_0=0$ ($\mathrm{sgn}(0)=-1$). Weak existence: take $X$ a BM, set
$W=\int\mathrm{sgn}(X)dX$ (a BM by Lévy). Uniqueness in law: every solution is a BM (Lévy). Pathwise uniqueness fails:
$-X$ solves the same equation with the same $W$ (up to the null set $\{X=0\}$, Lebesgue-null in time). No strong solution:
by Tanaka (Unit 13) $W=|X|-L^0(X)$, so $\mathcal F^W_t=\mathcal F^{|X|}_t$, which cannot carry the sign of $X$.

**Yamada–Watanabe (KS 5.3.D).** Weak existence + pathwise uniqueness ⇒ strong existence, and uniqueness in law.
**Pathwise-uniqueness criterion (1-d):** if $b$ is Lipschitz and $|\sigma(x)-\sigma(y)|\le h(|x-y|)$ with $h$ increasing,
$h(0)=0$ and $\int_{0+}h(u)^{-2}du=\infty$ (e.g. $h(u)=u^{1/2}$), pathwise uniqueness holds. Proof: Yamada–Watanabe
functions $\psi_n(x)\uparrow|x|$ with $\psi_n''(x)\le\frac{2}{n\,h(|x|)^2}$ on a shrinking band; Itô on $\psi_n(X-Y)$ kills the
$\tfrac12\psi_n''(\sigma(X)-\sigma(Y))^2$ term. Applies to **CIR** $dr=\kappa(\theta-r)dt+\sigma\sqrt r\,dW$ and to squared Bessel processes.

**Comparison (KS 5.2.C).** In 1-d, same $\sigma$ satisfying the Hölder-½ condition, $b_1\le b_2$, one of them Lipschitz,
$X^1_0\le X^2_0$ ⇒ $X^1_t\le X^2_t$ for all $t$ a.s.

**Feller's test (KS 5.5.C).** For a regular 1-d diffusion on $(l,r)$ with scale $p$ and speed $m$, explosion to $r$ in finite
time is possible iff $v(r-)<\infty$, $v(x)=\int_c^x p'(y)\int_c^y\frac{2\,dz}{p'(z)\sigma^2(z)}dy$. (Feller condition for CIR,
$2\kappa\theta\ge\sigma^2$: $0$ is not attained.)

**Linear SDEs (KS 5.6).** $dX=(a(t)X+b(t))dt+(c(t)X+d(t))dW$ has an explicit solution via the fundamental solution
$\Phi_t=\exp(\int_0^t(a-\tfrac12c^2)ds+\int_0^tc\,dW)$; with $c\equiv0$ the solution is Gaussian (Gauss–Markov; OU, Brownian bridge).

**Numerical orders (KP 9.6–9.7, 10.2–10.3, 14.1).** Euler–Maruyama $X_{n+1}=X_n+b\Delta+\sigma\Delta W$: strong order ½,
weak order 1 (smooth coefficients and test functions). Milstein adds $\tfrac12\sigma\sigma'((\Delta W)^2-\Delta)$: strong order 1
in 1-d (in $d$ dims needs commutativity or Lévy areas — Unit 15b). Strong error $\mathbb E|X_T-X^\Delta_T|$; weak error $|\mathbb Ef(X_T)-\mathbb Ef(X^\Delta_T)|$.
CIR exact transition: $r_t\mid r_s$ is $\frac{\sigma^2(1-e^{-\kappa(t-s)})}{4\kappa}\times$ non-central $\chi^2$ with
$4\kappa\theta/\sigma^2$ degrees of freedom and non-centrality $\frac{4\kappa e^{-\kappa(t-s)}}{\sigma^2(1-e^{-\kappa(t-s)})}r_s$ (GL 3.4).

**Proofs to write out.** Itô existence and uniqueness; Yamada–Watanabe pathwise uniqueness for Hölder-½ diffusion
coefficients; non-existence of a strong solution in Tanaka's example.

## Common pitfalls
- Gronwall applied to a function not known to be finite (localise first).
- "Unique in law ⇒ pathwise unique": Tanaka is the counterexample. The converse direction is Yamada–Watanabe.
- Euler for CIR producing negative values and taking $\sqrt{r}$: use full truncation $\sqrt{r^+}$ or the exact transition.
- Measuring a "strong order" against a reference computed on an independent Brownian path (it must be the *same* path, refined).
- Quoting Milstein order 1 for multidimensional non-commutative noise without Lévy areas.

## Code patterns

Strong order on a common Brownian path (GBM with exact solution).
```python
import numpy as np
rng, P, T, mu, sig, x0 = np.random.default_rng(31), 20_000, 1.0, 0.05, 0.4, 1.0
nf = 2**10
dWf = rng.standard_normal((P, nf)) * np.sqrt(T / nf)
XT = x0 * np.exp((mu - 0.5*sig**2) * T + sig * dWf.sum(1))             # exact, same path
errs, hs = {"euler": [], "milstein": []}, []
for n in (2**k for k in range(3, 9)):
    dW, h = dWf.reshape(P, n, -1).sum(2), T / n
    e = m = np.full(P, x0)
    for k in range(n):
        e = e + mu*e*h + sig*e*dW[:, k]
        m = m + mu*m*h + sig*m*dW[:, k] + 0.5*sig**2*m*(dW[:, k]**2 - h)
    errs["euler"].append(np.mean(np.abs(e - XT))); errs["milstein"].append(np.mean(np.abs(m - XT))); hs.append(h)
orders = {k: np.polyfit(np.log(hs), np.log(v), 1)[0] for k, v in errs.items()}   # ~0.5, ~1.0
```

## Self-check questions
1. Prove uniqueness of strong solutions under Lipschitz conditions, including the localisation step.
2. Derive the moment bound $\mathbb E\sup_{t\le T}|X_t|^2\le C(1+\mathbb E|\xi|^2)$.
3. Show that in Tanaka's example every weak solution is a BM, and that $X$ is not $\mathcal F^W$-adapted.
4. Prove pathwise uniqueness for $dX=\sqrt{|X|}\,dW$; why does uniqueness of the zero solution from $X_0=0$ not contradict $\sigma(0)=0$?
5. State Yamada–Watanabe; why does it need *both* hypotheses?
6. Solve $dX=-\kappa X\,dt+\sigma\,dW$ and $dX=\frac{b-X}{1-t}dt+dW$ on $[0,1)$; identify the second as a Brownian bridge.
7. Explain why Euler's weak order (1) exceeds its strong order (½).
