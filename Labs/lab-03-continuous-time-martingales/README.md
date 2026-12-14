# Lab 03 - Compensators and brackets of the Poisson process

> **Unit** - [rules/03_continuous-time-martingales.md](../../rules/03_continuous-time-martingales.md) · deck `Aula/class-03/class-03-continuous-time-martingales.pdf`
> **Language** - Python · **Model course** - CMU 21-880 (Iyer 2013) L1–L5; Karatzas G4153 L17–L19 (continuous-parameter processes, optional sampling, Doob–Meyer, brackets)

## Goal
The Poisson process is the simplest càdlàg submartingale whose Doob–Meyer decomposition is explicit: $N=M+\Lambda$ with $\Lambda_t=\int_0^t\lambda(s)\,ds$ the (predictable) compensator. Check the martingale property of $M=N-\Lambda$, the two different "quadratic variations" $\langle M\rangle=\Lambda$ (predictable) and $[M]=N$ (optional), and optional sampling at a hitting time.

## Setup
- Notebook `Labs/lab-03-continuous-time-martingales/lab-03-continuous-time-martingales.ipynb`.
- Two intensities: homogeneous $\lambda=2$; inhomogeneous $\lambda(t)=2+\sin(2\pi t)$, $\Lambda(t)=2t+\frac{1-\cos 2\pi t}{2\pi}$. Horizon $T=5$.
- Simulation: homogeneous by exponential gaps; inhomogeneous by thinning (Lewis–Shedler) with bound $\lambda_{\max}=3$, or by time change $N_t=\tilde N_{\Lambda(t)}$ of a unit-rate process. Seeded `numpy.random.default_rng(seed)`; $10^6$ paths.

## Tasks
1. **Martingale property.** With $s=2$, $t=5$, pick 10 events $A\in\mathcal F_s$ (e.g. $\{N_s\ge k\}$, $\{N_1=0\}$, $\{\text{first jump}<0.5\}$, $\{N_s-N_{s/2}\text{ even}\}$). Estimate $\mathbb E[(M_t-M_s)\mathbf 1_A]$ with SEs.
2. **Two brackets.** Show that $M_t^2-\Lambda_t$ and $M_t^2-N_t$ both have mean $0$ at $t\in\{1,2,5\}$, and that the increments $M_t^2-\Lambda_t-(M_s^2-\Lambda_s)$ and $M_t^2-N_t-(M_s^2-N_s)$ are orthogonal to $\mathbf 1_A$ for the events of task 1. Explain why $[M]_t=\sum_{s\le t}(\Delta M_s)^2=N_t$ while $\langle M\rangle_t=\Lambda_t$, and why $[M]-\langle M\rangle=N-\Lambda$ is itself a martingale.
3. **Optional sampling.** With $\tau=\inf\{t:N_t=k\}\wedge T$, $k\in\{3,5,10\}$, estimate $\mathbb E[N_\tau-\Lambda_\tau]$. ($\tau\le T$ is bounded, so the theorem applies.) Contrast with $\sigma=\inf\{t:N_t=k\}$ unstopped: $\mathbb E[N_\sigma-\Lambda_\sigma]=0$ still holds here; say which integrability makes it work.
4. **Doob–Meyer by hand.** For the submartingale $N_t^2$ (homogeneous case) find the compensator $A_t=\int_0^t\lambda(2N_{s-}+1)\,ds$ and check $\mathbb E[N_t^2-A_t]=0$.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| (a) $M$ martingale | $\lvert\widehat{\mathbb E}[(M_t-M_s)\mathbf 1_A]\rvert\le3$ SE for at least 9 of 10 events, both intensities | seed, paths |
| (b) brackets | $M^2-\Lambda$ and $M^2-N$: mean and orthogonality checks within 3 SE at every $t$, both intensities | seed, paths |
| (c) optional sampling | $\lvert\widehat{\mathbb E}[N_\tau-\Lambda_\tau]\rvert\le3$ SE for every $k$ | seed, $k$, $T$ |
| Doob–Meyer of $N^2$ | $\lvert\widehat{\mathbb E}[N_t^2-A_t]\rvert\le3$ SE | seed |

## Deliverable
Notebook with the tables above, a plot of sample paths of $N$, $\Lambda$, $M$, and a short paragraph on predictable vs optional quadratic variation.

## Readings
P: KS 1.1–1.4 (PDF pp. 24–52), 1.5 (PDF p. 53). S: LG 3.1–3.4 (PDF pp. 54–81); CI V.5, V.7; KL 7.1–7.4, 8.2–8.3, 8.9; SP Ch. 5.
