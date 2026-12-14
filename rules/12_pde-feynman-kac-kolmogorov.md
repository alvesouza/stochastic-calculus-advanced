# Unit 12 - Brownian motion and PDEs: Dirichlet problem, Kolmogorov equations, Feynman–Kac

> **Class** - 12 (deck: Aula/class-12/class-12-pde-feynman-kac-kolmogorov.pdf; lab: Labs/lab-12-pde-feynman-kac-kolmogorov/)
> **Main book** - Karatzas–Shreve (KS) Ch. 4 "Brownian Motion and Partial Differential Equations": 4.2 "Harmonic Functions and the Dirichlet Problem" (A "The mean-value property", B "The Dirichlet problem", C "Conditions for regularity", D "Integral formulas of Poisson"), 4.3 "The One-Dimensional Heat Equation" (A "The Tychonoff uniqueness theorem"), 4.4 "The Formulas of Feynman and Kac" (A "The multidimensional formula", B "The one-dimensional formula") (PDF pp. 262–303); 5.7 "Connections with Partial Differential Equations" (A "The Dirichlet problem", B "The Cauchy problem and a Feynman-Kac representation") (PDF pp. 386–393)
> **Other refs** - Le Gall (LG) Ch. 7 "Brownian Motion and Partial Differential Equations" (7.1–7.4) (PDF pp. 197–220); Øksendal (OK) 8.1–8.2, 9.1–9.3 (PDF pp. 171–178, 211–241); Schilling–Partzsch (SP) Ch. 8; Steele (ST) Ch. 11, 15; Arguin (AR) 6.4, 8.3–8.4; Klebaner (KL) 5.8, 6.2
> **Model course** - CMU 21-880 (Iyer, Fall 2013) L23–L24 (Kolmogorov backward, Feynman–Kac, forward equation, Dirichlet–Poisson); Columbia Math G4153 (Karatzas) L27 (Dirichlet problem), L28 (Feynman–Kac, arcsine law); Princeton MAT 486 (Sly, Fall 2019) Nov 23 (Dirichlet problem, Durrett 9.5)
> **Overlap** - The quant course (Unit 05) used Feynman–Kac to price; here existence, uniqueness and boundary regularity are the point.

---
## Learning goals
- Solve the heat equation probabilistically and know why uniqueness needs a growth condition (Tychonoff).
- Solve the Dirichlet problem by $u(x)=\mathbb E_x f(W_{\tau_D})$ and characterise regular boundary points.
- Derive Kolmogorov backward and forward equations for diffusions.
- Prove Feynman–Kac with potential and killing, and use the one-dimensional form to derive the arcsine law.
- Relate recurrence/transience of BM to harmonic functions.

## Key concepts

**Heat equation (KS 4.3; LG 7.1).** For $f$ continuous with $|f(x)|\le Ce^{a|x|^2}$, $u(t,x)=\mathbb E_xf(W_t)=\int p_t(x,y)f(y)dy$
solves $u_t=\tfrac12\Delta u$, $u(0,\cdot)=f$, for $t<1/(2a)$. **Tychonoff:** uniqueness holds in the class
$|u(t,x)|\le Ke^{a|x|^2}$; without a growth bound there are nonzero solutions with zero initial data. Nonnegative solutions
are unique (Widder; KS 4.3.B).

**Harmonic functions (LG 7.2; KS 4.2.A).** $u\in C^2(D)$ is harmonic iff it has the mean-value property on spheres; for
$u$ harmonic and $\tau$ the exit time of a ball $\bar B(x,r)\subset D$, $u(W_{t\wedge\tau})$ is a bounded martingale.

**Dirichlet problem (KS 4.2.B; LG 7.2).** $D$ bounded open, $f\in C(\partial D)$. $u(x)=\mathbb E_x[f(W_{\tau_D})]$ is harmonic
in $D$. A point $z\in\partial D$ is **regular** if $\mathbb P_z(\sigma_D=0)=1$, $\sigma_D=\inf\{t>0:W_t\notin D\}$
(Blumenthal: probability 0 or 1). Theorem: $u$ is continuous at every regular $z$ with $u(z)=f(z)$; if all boundary points
are regular, $u$ is the unique solution in $C^2(D)\cap C(\bar D)$ (uniqueness by the maximum principle or by optional
stopping). **Poincaré cone condition** (KS 4.2.C): a point is regular if a truncated cone with vertex there lies outside $D$.
Irregular examples: the centre of a punctured disk ($d\ge2$), the tip of Lebesgue's thorn ($d\ge3$).
**Poisson kernel** in the ball $B(0,R)$: $u(x)=\int_{|y|=R}\frac{R^{d-2}(R^2-|x|^2)}{|x-y|^d}f(y)\,\sigma_R(dy)$ with $\sigma_R$ the normalised surface measure ($d=2$: $\frac{R^2-|x|^2}{|x-y|^2}$ against $d\theta/2\pi$).

**Recurrence/transience (LG 7.4).** Exit from an annulus $\{r<|x|<R\}$: $\mathbb P_x(\tau_r<\tau_R)=\frac{u(R)-u(|x|)}{u(R)-u(r)}$
with $u(\rho)=\rho$ ($d=1$), $\log\rho$ ($d=2$), $\rho^{2-d}$ ($d\ge3$). Let $R\to\infty$: neighbourhood-recurrent in $d\le2$, transient in $d\ge3$.

**Kolmogorov equations.** For a diffusion with generator $\mathcal A$ (Unit 11) and transition density $p(t,x,y)$:
backward $\partial_tp=\mathcal A_xp$; forward (Fokker–Planck) $\partial_tp=\mathcal A^*_yp$,
$\mathcal A^*g=\tfrac12\sum\partial_{ij}(a_{ij}g)-\sum\partial_i(b_ig)$, under smoothness and growth hypotheses
(e.g. KS 5.7 under uniform ellipticity and Hölder coefficients). Backward: $u(t,x)=\mathbb E_xf(X_t)$ solves $u_t=\mathcal Au$.

**Feynman–Kac (KS 4.4.A, 5.7.B).** Suppose $u\in C^{1,2}([0,T)\times\mathbb R^d)\cap C([0,T]\times\mathbb R^d)$ solves
$$-\partial_tu+ku=\mathcal Au+g\ \text{on }[0,T)\times\mathbb R^d,\qquad u(T,\cdot)=f,$$
with $k\ge0$ continuous and $u,f,g$ of polynomial growth (and coefficients satisfying the Itô conditions). Then
$$u(t,x)=\mathbb E_{t,x}\Bigl[f(X_T)e^{-\int_t^Tk(X_s)ds}+\int_t^Tg(X_s)e^{-\int_t^sk(X_r)dr}ds\Bigr].$$
Proof: Itô on $u(s,X_s)e^{-\int_t^sk}$, stop at exit from a ball $\wedge\,(T-\epsilon)$, take expectations; pass to the limit
using polynomial moments of $\sup|X|$ (Unit 10) and dominated convergence. This is a **uniqueness** statement; existence
of a classical solution needs PDE hypotheses (KS 5.7.B). Killing interpretation: $k$ is the rate at which the process is
killed; $e^{-\int k}$ is the survival probability.

**One-dimensional form and the arcsine law (KS 4.4.B).** For $\alpha,\beta>0$ and $k\ge0$ piecewise continuous, the
Laplace transform $z(x)=\mathbb E_x\int_0^\infty e^{-\alpha t-\beta\int_0^tk(W_s)ds}dt$ solves
$(\alpha+\beta k)z=\tfrac12z''+1$. With $k=\mathbf 1_{(0,\infty)}$ this yields **Lévy's arcsine law**:
$\Gamma_t=\int_0^t\mathbf 1_{\{W_s>0\}}ds$ satisfies $\mathbb P(\Gamma_t/t\le\theta)=\frac2\pi\arcsin\sqrt\theta$.

**A closed form to test against.** For $V(x)=x^2/2$ and $g\equiv1$, $u(t,x)=\mathbb E_x\exp(-\tfrac12\int_0^tW_s^2ds)=(\cosh t)^{-1/2}\exp(-\tfrac{x^2}2\tanh t)$:
substitute $u=A(t)e^{-x^2B(t)/2}$ into $u_t=\tfrac12u_{xx}-\tfrac{x^2}2u$ to get $B'=1-B^2$, $A'/A=-B/2$, so $B=\tanh t$, $A=(\cosh t)^{-1/2}$.

**Proofs to write out.** Feynman–Kac under polynomial growth; probabilistic solution of the Dirichlet problem and the
regular-point criterion (Poincaré cone condition).

## Common pitfalls
- Claiming the probabilistic formula solves the PDE without checking regularity: it is a candidate; Feynman–Kac proves uniqueness of classical solutions.
- Dropping the growth condition; Tychonoff's counterexample is a genuine non-uniqueness.
- Forgetting irregular boundary points in $d\ge2$ (punctured domains) — the "solution" misses the boundary data there.
- Sign conventions: forward-in-time $u_t=\mathcal Au-ku$ vs terminal-value $-u_t+ku=\mathcal Au$.
- Walk-on-spheres stopped in an $\epsilon$-shell introduces an $O(\epsilon)$ bias for smooth data; report it separately from MC error.

## Code patterns

Walk-on-spheres for the Dirichlet problem in the unit disk.
```python
import numpy as np
def walk_on_spheres(x, f, eps, n, rng):
    """u(x)=E_x f(W_tau) in the unit disk, stop inside the eps-shell, project to the circle."""
    est = np.empty(n)
    for i in range(n):
        p = np.array(x, float)
        while (r := 1 - np.hypot(*p)) > eps:               # distance to the boundary
            th = rng.uniform(0, 2*np.pi)
            p += r * np.array([np.cos(th), np.sin(th)])
        est[i] = f(p / np.hypot(*p))
    return est.mean(), est.std() / np.sqrt(n)
```
Reference value: Poisson-kernel quadrature on the circle (`scipy.integrate.quad` in $\theta$).

## Self-check questions
1. Prove that $u(x)=\mathbb E_xf(W_{\tau_D})$ is harmonic in $D$ via the strong Markov property and the mean-value property.
2. Show the centre of the punctured disk is irregular and find $u$ there.
3. Prove Feynman–Kac for bounded $k\ge0$ and bounded $f$, with $g=0$.
4. Derive the Fokker–Planck equation for OU and verify its Gaussian solution.
5. Derive the arcsine law from the one-dimensional Feynman–Kac formula.
6. Verify the closed form $(\cosh t)^{-1/2}e^{-x^2\tanh t/2}$ and interpret $t\to\infty$.
7. Use the annulus exit probabilities to prove that planar BM is neighbourhood-recurrent but does not hit points.
