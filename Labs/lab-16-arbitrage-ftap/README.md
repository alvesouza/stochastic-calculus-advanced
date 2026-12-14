# Lab 16 - Arbitrage: an LP certificate for one-period markets, doubling strategies, a bubble

> **Unit** - [rules/16_arbitrage-ftap.md](../../rules/16_arbitrage-ftap.md) · deck `Aula/class-16/class-16-arbitrage-ftap.pdf`
> **Language** - Python · **Model course** - Karatzas G4153 L8 ("fundamental theorem of asset pricing"); Karatzas W6505 weeks 1–4 and 8 (arbitrage, completeness); Karatzas G7260 ("Mathematical Finance: … Arbitrage, Completeness")

## Goal
Turn the finite-$\Omega$ FTAP (Harrison–Pliska) into an algorithm whose answer is always checkable: an equivalent martingale measure or an arbitrage. Then see in continuous time why admissibility is needed (doubling), and why a strict local martingale price is a "bubble" that breaks put–call parity.

## Setup
- Notebook `Labs/lab-16-arbitrage-ftap/lab-16-arbitrage-ftap.ipynb`.
- Seeded `numpy.random.default_rng(seed)`; `scipy.optimize.linprog` (HiGHS).

## Tasks
1. **(a) One-period FTAP by LP.** Market: $d$ assets, $K$ states, zero interest, price changes $\Delta S\in\mathbb R^{K\times d}$ (state $k$, asset $i$). FTAP: no arbitrage $\iff$ there is $q\in\mathbb R^K$, $q_k>0$, $\sum q_k=1$, $\Delta S^\top q=0$. Solve two LPs:
   - EMM: maximise $\epsilon$ subject to $\Delta S^\top q=0$, $\sum q=1$, $q_k\ge\epsilon$; an optimum $\epsilon^*>0$ gives an EMM.
   - Arbitrage: maximise $\sum_k(\Delta S\,\vartheta)_k$ subject to $\Delta S\,\vartheta\ge0$, $\Delta S\,\vartheta\le1$; an optimum $>0$ gives a strategy $\vartheta$ with non-negative payoff, positive somewhere.
   Generate 1,000 random markets ($d\in\{1,\dots,4\}$, $K\in\{2,\dots,10\}$, half with a shifted asset that creates arbitrage). For each, return exactly one certificate and **check it independently** (plain NumPy, not the LP's own status).
2. **Separation picture.** For $d=2$, plot the vectors $\Delta S_{k\cdot}$ and the separating direction (arbitrage case) or the cone containing 0 in its relative interior (EMM case).
3. **(b) Doubling in continuous time.** In a Black–Scholes market with $r=0$ (or simply with the price a Brownian motion $W$ under $\mathbb Q$), the gains $G_t=\int_0^t\vartheta\,dW$ of the strategy $\vartheta_t=(T-t)^{-1}$ form a time-changed BM with clock $\langle G\rangle_t=\frac1{T-t}-\frac1T\to\infty$ as $t\uparrow T$ (DDS), so $G$ reaches 1 before $T$ a.s.; stop there. (The milder $\vartheta_t=(T-t)^{-1/2}$ also works in theory, but its clock $\log\frac T{T-t}$ grows so slowly that on a grid of $2^{14}$ steps only about 75% of paths reach 1: $2(1-\Phi(1/\sqrt{\log 2^{14}+0.58}))\approx0.76$.) Simulate with $T=1$, left-point evaluation of $\vartheta$, $10^4$ paths, $n=2^{8},2^{10},\dots,2^{14}$ steps (discrete clock $\sum_{k=1}^n n/k^2\approx1.645\,n$): report the fraction that reach 1 by $T$ and quantiles of the running minimum of wealth. Explain why no lower bound on wealth is possible (admissibility fails) and why $\mathbb E[\text{gains}]$ cannot be computed by optional stopping.
4. **(c) A bubble.** Take $S_t=1/|B_t|$, $B$ a 3-d $\mathbb Q$-Brownian motion with $|B_0|=|x|=1/S_0$, zero rates: $S$ is a strict local martingale under $\mathbb Q$ (Lab 06), with
   $$\mathbb E_{\mathbb Q}[S_T]=S_0\bigl(2\Phi\bigl(1/(S_0\sqrt T)\bigr)-1\bigr)<S_0 .$$
   Price calls and puts as $\mathbb Q$-expectations; then $C-P=\mathbb E_{\mathbb Q}[S_T]-K$ instead of $S_0-K$, and the parity gap is
   $$(S_0-K)-(C-P)=S_0-\mathbb E_{\mathbb Q}[S_T]=2S_0\bigl(1-\Phi\bigl(1/(S_0\sqrt T)\bigr)\bigr).$$
   With $S_0=1$, $T\in\{0.5,1,2\}$, $K\in\{0.5,1,1.5\}$, $10^6$ draws of $B_T$, estimate $C-P$ and the gap.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| (a) certificates | on all 1,000 markets exactly one certificate is returned and it verifies independently: EMM with $q>0$, $\sum q=1$, $\lvert\Delta S^\top q\rvert_\infty<10^{-10}$; or arbitrage with payoff $\ge-10^{-12}$ in every state and $>10^{-8}$ in some state | LP tolerances |
| (b) doubling | fraction reaching 1 by $T$ increases with grid refinement and exceeds 0.95 at $2^{14}$ steps; running-minimum quantiles (1%, 5%, 50%) reported | grid, paths |
| (c) bubble | estimated parity gap within 3 SE of $2S_0(1-\Phi(1/(S_0\sqrt T)))$ for every $(T,K)$ | $10^6$ draws |

## Deliverable
Notebook with the certificate summary (counts by type, max residuals), the separation plot, the doubling-strategy figures and the bubble table.

## Readings
P: RE 10.16 "Fundamental Theorems of Mathematical Finance" (PDF pp. 428–453); ST Ch. 14 (PDF pp. 245–274). S: OK 12.1–12.3 (PDF pp. 298–342); KS 5.8 (PDF pp. 394–421); KL 11.1–11.3; AR 10.3, 10.6; Delbaen–Schachermayer 1997 summary (free: <https://www.mat.univie.ac.at/~schachermayer/pubs/preprnts/prpr0094.pdf>). Missing: Delbaen–Schachermayer, *The Mathematics of Arbitrage*.
