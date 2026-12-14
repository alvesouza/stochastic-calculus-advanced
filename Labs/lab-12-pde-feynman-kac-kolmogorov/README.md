# Lab 12 - Dirichlet problem by walk-on-spheres, Feynman–Kac with a potential, the arcsine law

> **Unit** - [rules/12_pde-feynman-kac-kolmogorov.md](../../rules/12_pde-feynman-kac-kolmogorov.md) · deck `Aula/class-12/class-12-pde-feynman-kac-kolmogorov.pdf`
> **Language** - Python · **Model course** - CMU 21-880 (Iyer 2013) L23–L24; Karatzas G4153 L27–L28; Princeton MAT 486, Nov 23 (Dirichlet problem)

## Goal
Solve three PDE problems by their probabilistic representations and check each against an independent deterministic answer: the Dirichlet problem in the disk ($u(x)=\mathbb E_x g(W_{\tau_D})$), the heat equation with potential ($u(t,x)=\mathbb E_x[e^{-\int_0^tV(W_s)ds}g(W_t)]$), and Lévy's arcsine law for occupation times.

## Setup
- Notebook `Labs/lab-12-pde-feynman-kac-kolmogorov/lab-12-pde-feynman-kac-kolmogorov.ipynb`.
- Seeded `numpy.random.default_rng(seed)`; `scipy.integrate.quad`, `scipy.sparse` / `scipy.linalg.solve_banded` for Crank–Nicolson.

## Tasks
1. **(a) Walk-on-spheres.** $D$ = unit disk, boundary data $g(\theta)=e^{\cos\theta}\cos(\sin\theta)=\operatorname{Re}e^{e^{i\theta}}$, whose harmonic extension is $u(x,y)=e^x\cos y$. Independent reference: Poisson-kernel quadrature $u(x)=\frac1{2\pi}\int_0^{2\pi}\frac{1-|x|^2}{|x-e^{i\theta}|^2}g(\theta)\,d\theta$ (must agree with $e^x\cos y$ to $10^{-10}$). WoS: from the current point jump to a uniform point on the largest circle inside $D$ (radius = distance to $\partial D$); stop when the distance is $<\varepsilon$ and return $g$ at the nearest boundary point. Five interior points, $\varepsilon\in\{0.1,0.05,0.025,0.0125,0.00625\}$, $10^6$ walks per $(x,\varepsilon)$. Fit the slope of $\log|\text{bias}|$ vs $\log\varepsilon$ (use $\varepsilon$ values where bias $>3$ SE). Report the mean number of steps ($O(\log1/\varepsilon)$).
2. **(b) Feynman–Kac, closed form first.** With $V(x)=x^2/2$, $g\equiv1$, $u$ solves $u_t=\tfrac12u_{xx}-\tfrac{x^2}2u$, $u(0,\cdot)=1$. Try $u=A(t)e^{-x^2B(t)/2}$: matching powers of $x$ gives $A'/A=-B/2$ and $B'=1-B^2$, $B(0)=0$, $A(0)=1$, hence
   $$u(t,x)=(\cosh t)^{-1/2}\exp\bigl(-\tfrac{x^2}2\tanh t\bigr).$$
   Verify it symbolically (sympy) in the notebook.
   - Crank–Nicolson on $[-8,8]$ with $u=0$ at the edges (the true $u$ there is below $10^{-10}$ for $t\le1$), $t\in[0,1]$; refine until the max error on $[-3,3]\times\{0.25,0.5,1\}$ is below $10^{-3}$, and report the grid used.
   - Monte Carlo: $10^5$ paths, step $10^{-3}$, trapezoid rule for $\int_0^tW_s^2ds$, at $x\in\{0,1,2\}$, $t=1$.
3. **(c) Arcsine law.** $A=\int_0^1\mathbf 1_{\{W_s>0\}}ds$ has $\mathbb P(A\le x)=\frac2\pi\arcsin\sqrt x$ (derive from Feynman–Kac with $V=\lambda\mathbf 1_{(0,\infty)}$, KS 4.4.B form). Simulate $10^4$ paths with $10^4$ steps (the discretisation bias in the law of $A$ must stay below the KS resolution $\approx1/\sqrt{10^4}=10^{-2}$; check by comparing with $5\times10^3$ steps) and KS-test $A$.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| Poisson quadrature | agrees with $e^x\cos y$ to $10^{-10}$ at the 5 points | quadrature |
| (a) WoS accuracy | $\lvert$WoS $-u\rvert<10^{-2}$ at all 5 points for $\varepsilon=0.00625$ | $10^6$ walks |
| (a) $\varepsilon$-shell bias | fitted slope of $\log\lvert$bias$\rvert$ vs $\log\varepsilon$ is $1\pm0.2$ | $\varepsilon$ range |
| (b) Crank–Nicolson | max error vs closed form $<10^{-3}$ | grid |
| (b) Feynman–Kac MC | within 3 SE of the closed form at each $x$ | $10^5$ paths, step |
| (c) arcsine | KS $p>0.01$ | $10^4\times10^4$ |

## Deliverable
Notebook with the WoS table and bias plot, the sympy check and CN/MC tables, the arcsine histogram with the density $\frac1{\pi\sqrt{x(1-x)}}$.

## Readings
P: KS 4.1–4.4 (PDF pp. 262–303), 5.7 (PDF pp. 386–393). S: LG Ch. 7 (PDF pp. 197–220); OK 8.1–8.2, 9.1–9.3 (PDF pp. 171–178, 211–241); SP Ch. 8; ST Ch. 11, 15; AR 6.4, 8.3–8.4; KL 5.8, 6.2.
