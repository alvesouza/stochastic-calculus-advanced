# Unit 16 - Arbitrage and the fundamental theorems of asset pricing

> **Class** - 16 (deck: Aula/class-16/class-16-arbitrage-ftap.pdf; lab: Labs/lab-16-arbitrage-ftap/)
> **Main book** - Resnick (RE) 10.16 "Fundamental Theorems of Mathematical Finance" (PDF pp. 428–453); Steele (ST) Ch. 14 (PDF pp. 245–274)
> **Other refs** - Øksendal (OK) 12.1–12.3 (PDF pp. 298–342); Karatzas–Shreve (KS) 5.8 "Applications to Economics" (A "Portfolio and consumption processes", B "Option pricing") (PDF pp. 394–421); Klebaner (KL) 11.1–11.3; Arguin (AR) 10.3, 10.6; free: F. Delbaen, W. Schachermayer, "Non-Arbitrage and the Fundamental Theorem of Asset Pricing: Summary of Main Results" (Proc. Symposia in Applied Mathematics, 1997) <https://www.mat.univie.ac.at/~schachermayer/pubs/preprnts/prpr0094.pdf>. Missing: Delbaen–Schachermayer, *The Mathematics of Arbitrage* (Springer, 2006).
> **Model course** - Columbia Math G4153 (Karatzas) L8 "fundamental theorem of asset pricing"; Karatzas Stat W6505 (Spring 2001) weeks 1–4 and 8 (arbitrage, completeness); Karatzas G7260 ("Mathematical Finance: … Arbitrage, Completeness")
> **Scope** - The only finance unit: no pricing models, no Greeks. Everything is a theorem about martingales, separation and stochastic integrals.

---
## Learning goals
- Prove the finite-$\Omega$ FTAP (Harrison–Pliska) by a separating-hyperplane argument; state Dalang–Morton–Willinger and Kreps–Yan.
- Explain why continuous time needs admissibility, and exhibit a doubling-strategy arbitrage without it.
- State NFLVR ⇔ existence of an equivalent (σ-/local) martingale measure (Delbaen–Schachermayer) and the second FTAP (completeness ⇔ uniqueness ⇔ martingale representation).
- Recognise strict-local-martingale prices as bubbles; state superreplication duality and the optional decomposition.

## Key concepts

**One-period / finite $\Omega$.** Prices $S_0\in\mathbb R^d$, payoffs $S_1(\omega)$, riskless asset normalised to 1 (discounted prices).
An **arbitrage** is $\vartheta\in\mathbb R^d$ with $\vartheta\cdot\Delta S\ge0$ a.s. and $\mathbb P(\vartheta\cdot\Delta S>0)>0$, $\Delta S=S_1-S_0$.
**FTAP (Harrison–Pliska; RE 10.16):** no arbitrage ⇔ there is $\mathbb Q\sim\mathbb P$ with $\mathbb E_{\mathbb Q}[\Delta S]=0$.
*Proof (⇒).* The cone $K=\{\vartheta\cdot\Delta S\}\subset\mathbb R^\Omega$ is a linear subspace; NA ⇔ $K\cap\mathbb R^\Omega_+=\{0\}$. Separate $K$
from the compact convex simplex $\{x\ge0,\sum x_\omega=1\}$: there is $q$ with $q\cdot k=0$ on $K$ and $q\cdot x>0$ on the simplex, so all $q_\omega>0$;
normalise to get $\mathbb Q$. *(⇐)* $\mathbb E_{\mathbb Q}[\vartheta\cdot\Delta S]=0$ with $\vartheta\cdot\Delta S\ge0$ forces $=0$ a.s.
Multi-period finite: apply period by period (NA in each one-step conditional market) and paste the densities.
**Dalang–Morton–Willinger (statement):** discrete time, finite horizon, general $\Omega$: NA ⇔ EMM exists, with bounded density.
**Kreps–Yan (statement):** in a general $L^p$ setting, "no free lunch" (closure of the cone in the weak* topology) ⇔ EMM.

**Continuous time (ST Ch. 14; OK 12.1).** Discounted price $S$ a continuous semimartingale; self-financing gains $(\vartheta\cdot S)_t=\int_0^t\vartheta\,dS$.
**Admissible:** $(\vartheta\cdot S)_t\ge-a$ for all $t$, some $a\ge0$. Without it arbitrage is trivial even in Black–Scholes:
**doubling strategy** — with $S=W$ (Bachelier, zero rate), let $\vartheta_t=(T-t)^{-1/2}$; then $\int_0^t\vartheta dW$ is a time-changed BM
$\beta_{\log(T/(T-t))}$ with clock $\to\infty$ as $t\uparrow T$, so $\tau=\inf\{t:\int_0^t\vartheta dW=1\}<T$ a.s., and stopping at $\tau$ gives terminal
gain 1 from zero capital; the running minimum is unbounded below (inadmissible). With a lower bound on wealth, gains are local martingales
bounded below ⇒ supermartingales under any ELMM ⇒ no arbitrage.

**NFLVR and the first FTAP (Delbaen–Schachermayer 1994; DS 1997 summary).** *No Free Lunch with Vanishing Risk:* there is no sequence of
admissible $\vartheta^n$ with $(\vartheta^n\cdot S)_T^-\to0$ uniformly and $(\vartheta^n\cdot S)_T\to f\ge0$, $\mathbb P(f>0)>0$.
**Theorem:** for a locally bounded semimartingale $S$, NFLVR ⇔ there is $\mathbb Q\sim\mathbb P$ under which $S$ is a local martingale
(general $S$: a σ-martingale). The proof is a functional-analytic separation in $L^\infty$ plus the closedness of the cone of
superreplicable claims (statement level in this course).

**Second FTAP and completeness.** Under NFLVR, the market is complete (every bounded claim is $c+(\vartheta\cdot S)_T$) iff the ELMM is unique.
In a Brownian filtration with $dS=S\sigma\,(dW+\theta\,dt)$, $\sigma$ invertible: uniqueness of $\mathbb Q$ comes from the martingale
representation theorem (Unit 09) — the integrand is the hedge. With more noise than assets (stochastic vol, jumps) $\mathbb Q$ is not unique.

**Bubbles.** If $S$ is a strict local martingale under the (unique) ELMM, then $\mathbb E_{\mathbb Q}[S_T]<S_0$: the asset trades above the
replication cost of its terminal payoff. Example: $S=1/|B|$, $B$ a 3-d BM from $x$ (Unit 06), $S_0=1/|x|$, zero rates:
$\mathbb E_{\mathbb Q}[S_T]=S_0(2\Phi(1/(S_0\sqrt T))-1)$. Put–call parity in the form $C-P=S_0-K$ fails; with $C$, $P$ priced as $\mathbb Q$-expectations,
$C-P=\mathbb E_{\mathbb Q}S_T-K$, a gap of $S_0-\mathbb E_{\mathbb Q}S_T=2S_0(1-\Phi(1/(S_0\sqrt T)))$.

**Superreplication (statement).** $\pi(H)=\sup_{\mathbb Q\in\mathcal M_e}\mathbb E_{\mathbb Q}H$ is the minimal initial capital of an admissible
superhedge; the **optional decomposition** (El Karoui–Quenez, Kramkov) writes $\operatorname{ess\,sup}_{\mathbb Q}\mathbb E_{\mathbb Q}[H\mid\mathcal F_t]=\pi(H)+(\vartheta\cdot S)_t-C_t$, $C$ increasing.

**Proofs to write out.** Harrison–Pliska (finite $\Omega$); a doubling strategy in the Black–Scholes market gives arbitrage without an admissibility bound.

## Common pitfalls
- Using "no arbitrage" in continuous time without specifying admissibility.
- Treating an ELMM as an EMM: with admissible strategies only the supermartingale property of gains is available.
- Claiming uniqueness of $\mathbb Q$ from NA alone (finite $\Omega$ with more states than assets is incomplete).
- Forgetting that the separating functional must be strictly positive on every state (that is what makes $\mathbb Q\sim\mathbb P$).
- Bubble examples where $S$ is a strict local martingale under $\mathbb P$ only — the statement is about the pricing measure.

## Code patterns

Finite-$\Omega$ FTAP as an LP: find $q>0$ with $\sum_\omega q_\omega\Delta S(\omega)=0$, or an arbitrage $\vartheta$.
```python
import numpy as np
from scipy.optimize import linprog

def ftap(dS, tol=1e-10):
    """dS: (n_states, d) discounted price changes. Returns ('emm', q) or ('arbitrage', theta)."""
    n, d = dS.shape
    # maximise eps s.t. q_w >= eps, sum q = 1, dS^T q = 0   (variables: q, eps)
    c = np.r_[np.zeros(n), -1.0]
    A_eq = np.r_[np.c_[dS.T, np.zeros(d)], [np.r_[np.ones(n), 0.0]]]
    b_eq = np.r_[np.zeros(d), 1.0]
    A_ub = np.c_[-np.eye(n), np.ones(n)]                          # eps - q_w <= 0
    res = linprog(c, A_ub=A_ub, b_ub=np.zeros(n), A_eq=A_eq, b_eq=b_eq,
                  bounds=[(0, None)] * n + [(0, 1)])
    if res.status == 0 and -res.fun > tol:
        return "emm", res.x[:n]
    # otherwise: maximise sum of payoffs over theta with payoffs in [0, 1]
    res = linprog(-dS.sum(0), A_ub=np.r_[-dS, dS], b_ub=np.r_[np.zeros(n), np.ones(n)],
                  bounds=[(None, None)] * d)
    return "arbitrage", res.x
```
Check each certificate independently: $q>0$ and $|q^\top\Delta S|<10^{-10}$, or $\Delta S\,\vartheta\ge-10^{-12}$ with a strictly positive entry.

## Self-check questions
1. Prove Harrison–Pliska for finite $\Omega$, including strict positivity of $\mathbb Q$.
2. Give a one-period market with 3 states and 1 risky asset that is arbitrage-free but incomplete; describe all EMMs.
3. Construct the doubling strategy with $\vartheta_t=(T-t)^{-1/2}$ and show $\tau<T$ a.s.; why is it not admissible?
4. Show that admissible gains are $\mathbb Q$-supermartingales under any ELMM and conclude no arbitrage.
5. State NFLVR and explain why NA alone is not enough in continuous time.
6. Prove that in the one-asset Brownian market the ELMM is unique, using martingale representation.
7. Compute the parity gap for the inverse Bessel(3) bubble and its limits as $T\to0$ and $T\to\infty$.
