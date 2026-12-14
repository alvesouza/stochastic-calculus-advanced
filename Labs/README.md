# Labs

Sixteen Python labs, one per unit. Each `lab-NN-<slug>/README.md` states the goal, setup, tasks, a **pass/fail
numeric target table** and the deliverable. All data are synthetic (seeded simulation, quadrature, closed forms):
no market data are needed. A unit is done when every row of its lab's "Measurable target" table passes.

## Index

| Lab | Unit | Target (short) |
|---|---|---|
| [01](lab-01-measure-conditional-expectation/README.md) | Measure theory, conditional expectation | orthogonality within 3 SE; $L^2$ error of $\mathbb E[f(U)\mid\mathcal F_n]$ slope $1\pm0.1$ in $2^{-n}$ (quadrature); $\mathbb E_P[dQ/dP]=1$ within 3 SE |
| [02](lab-02-discrete-martingales/README.md) | Discrete martingales | Pólya urn → Unif$[0,1]$ (KS $p>0.01$, $n=10^4$); Doob $L^2$ ratio $\le4$; $\mathbb E M_{\tau\wedge N}=0$ vs $M_\tau=1$; Azuma bound never exceeded |
| [03](lab-03-continuous-time-martingales/README.md) | Continuous-time martingales | $N-\Lambda$, $M^2-\Lambda$, $M^2-N$ martingales within 3 SE; optional sampling at $\tau\wedge T$ |
| [04](lab-04-brownian-constructions/README.md) | Brownian constructions | Lévy–Ciesielski covariance error $<10^{-2}$; series gap slope $-0.5\pm0.1$; exact Donsker KS distance slope $-0.5\pm0.1$ |
| [05](lab-05-brownian-path-properties/README.md) | Brownian path properties | QV variance slope $-1\pm0.05$; barrier bias $O(\sqrt\Delta)$; BGK shift ($\beta=0.582597$, cited) leaves $<10\%$; bridge correction KS $p>0.01$ |
| [06](lab-06-semimartingales-quadratic-variation/README.md) | Semimartingales, quadratic variation | $\mathbb E_x[1/\lvert B_t\rvert]=(2\Phi(\lvert x\rvert/\sqrt t)-1)/\lvert x\rvert$ (derived) within 1% and 3 SE; bracket $\int X^4ds$ slope $-0.5\pm0.1$ |
| [07](lab-07-stochastic-integration/README.md) | Stochastic integration | left/mid/right sums → three limits, $L^2$ slope $-0.5\pm0.05$; stopped isometry within 3 SE |
| [08](lab-08-ito-formula-levy-bdg/README.md) | Itô formula, Lévy, BDG | $1\le R_2\le4$; $R_4$ below the proof constant; DDS increments $N(0,\delta)$; Itô pathwise slope $-0.5\pm0.1$ |
| [09](lab-09-representation-girsanov/README.md) | Representation, Girsanov | exact IS for $\mathbb P(\max W>a)$, VR factor $>100$ at $a=4$; Beneš $\mathbb E Z_T=1$ at $T=0.5$ vs strict-local-martingale $\mathbb E Z_T<1$; $W_T^3$ representation slope $-0.5\pm0.1$ |
| [10](lab-10-sde-strong-weak-solutions/README.md) | SDEs: strong and weak solutions | Euler 0.5 / Milstein 1.0 strong, Euler weak 1.0; CIR weak slope $\ge0.9$; zero comparison violations; Tanaka: $X\stackrel d=-X$, $W=\lvert X\rvert-L$ |
| [11](lab-11-markov-generators-martingale-problem/README.md) | Markov processes, generators, martingale problem | $(P_hf-f)/h\to Af$ slope $1\pm0.1$ (quadrature); speed-measure law KS $p>0.01$; scale-function exit probability within 3 SE |
| [12](lab-12-pde-feynman-kac-kolmogorov/README.md) | PDEs, Feynman–Kac, Kolmogorov | walk-on-spheres error $<10^{-2}$, $\varepsilon$-bias slope $1\pm0.2$; CN vs closed form $<10^{-3}$; arcsine KS $p>0.01$ |
| [13](lab-13-local-time-tanaka/README.md) | Local time, Tanaka | three local-time estimators agree within 2%; Lévy $L\stackrel d=M$ (KS $p>0.01$); occupation formula within 1% |
| [14](lab-14-levy-processes-jump-sdes/README.md) | Lévy processes, jump SDEs | VG/NIG empirical CF within 3 SE; Asmussen–Rosiński beats truncation; jump-Euler weak order $1\pm0.15$ |
| [15](lab-15-frontiers-malliavin-rough-fbm-g/README.md) | Frontiers (pick two of a–d) | Malliavin Delta unbiased; Wong–Zakai rate 0.5, Lévy-area Milstein order 1; fBm Hurst within $\pm0.02$; G-heat gap $>10\times$ discretisation error |
| [16](lab-16-arbitrage-ftap/README.md) | Arbitrage, FTAP | LP returns a verified EMM or arbitrage on 1,000 markets; doubling reaches 1 with unbounded losses; bubble parity gap within 3 SE |

## Conventions

- **Randomness:** one `rng = numpy.random.default_rng(seed)` per notebook, seed printed in the first cell; every
  reported Monte Carlo number carries its standard error.
- **"3 SE"** means $\lvert\text{estimate}-\text{exact}\rvert\le3$ Monte Carlo standard errors. Where a table runs many
  3-SE checks at once, the lab says how many borderline failures are tolerated (each check has a 0.27% false-alarm rate).
- **Orders and rates** are the least-squares slope of $\log(\text{error})$ against $\log(\text{step})$ (or $\log n$)
  over at least 5 step sizes. Fit only where the error is above its own noise (bias $>3$ SE).
- **Reference values come first:** a closed form used as a target is derived (or cited) in the lab before it is
  used. Two values flagged in the syllabus research are handled this way: $\mathbb E_x[1/\lvert B_t\rvert]$ in 3-d is
  derived in Lab 06; the BGK constant $\beta=-\zeta(1/2)/\sqrt{2\pi}\approx0.582597$ is cited (Broadie, Glasserman &
  Kou 1997, *Mathematical Finance* 7(4), 325–349) and recomputed with `mpmath` in Lab 05.
- **Hardware:** all targets are hardware-independent; run times are not targets. Vectorise over paths and loop over
  time; batch when $10^6$ paths × many steps does not fit in memory.

## Python environment

```bash
python -m venv .venv && .venv/Scripts/activate        # Windows; source .venv/bin/activate elsewhere
python -m pip install -r Labs/requirements.txt
```

Notebooks live in their lab directory as `lab-NN-<slug>.ipynb`.

## Project commands

`/lab-init`, `/lab` and `/lab-data` apply (Python/Jupyter):

- `/lab-init lab-NN-<slug>`: scaffold the notebook (the command defaults to `Notebooks/<slug>/`; point it at the lab
  directory).
- `/lab lab-NN-<slug>`: plan, write, run and verify a full notebook against an independent path (the closed form,
  the quadrature, or the exact simulation named in the lab).
- `/lab-data`: rarely needed; every lab is synthetic.
