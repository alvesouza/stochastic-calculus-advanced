# Lab 04 - Lévy–Ciesielski construction and Donsker's invariance principle

> **Unit** - [rules/04_brownian-constructions.md](../../rules/04_brownian-constructions.md) · deck `Aula/class-04/class-04-brownian-constructions.pdf`
> **Language** - Python · **Model course** - CMU 21-880 (Iyer 2013) L6–L7; Princeton MAT 486, Sep 23 – Oct 2 (Gaussian processes, Donsker); MIT 18.676 (Le Gall Ch. 1–2)

## Goal
Build Brownian motion on $[0,1]$ from the Haar/Schauder series, check its covariance, measure the rate of uniform convergence that the proof of continuity rests on, and watch a scaled random walk converge in law (Donsker) at the predicted rate.

## Setup
- Notebook `Labs/lab-04-brownian-constructions/lab-04-brownian-constructions.ipynb`.
- Schauder functions $S_{n,k}(t)=\int_0^t h_{n,k}(s)\,ds$, with Haar $h_{n,k}=2^{n/2}(\mathbf 1_{[k2^{-n},(k+\frac12)2^{-n})}-\mathbf 1_{[(k+\frac12)2^{-n},(k+1)2^{-n})})$, $0\le k<2^n$; peak height $2^{-n/2-1}$.
- $W^{(N)}_t=\xi_0t+\sum_{n=0}^{N}\sum_{k}\xi_{n,k}S_{n,k}(t)$, $\xi$ i.i.d. $N(0,1)$. Evaluate on the dyadic grid of level $N+1$, where $W^{(N)}$ is exact (piecewise linear interpolation in between).
- Seeded `numpy.random.default_rng(seed)`; build paths in batches of $10^5$.

## Tasks
1. **Covariance.** With $N=10$ and $10^6$ paths (ten batches), estimate $\operatorname{Cov}(W_s,W_t)$ on a $64\times64$ grid of $s,t\in(0,1]$ and report $\max|\widehat{\operatorname{Cov}}-s\wedge t|$. State the MC SE at $s=t=1$ ($\approx\sqrt2/\sqrt{10^6}$).
2. **Uniform convergence rate.** The gap between levels is $G_n=\sup_t|W^{(n)}_t-W^{(n-1)}_t|=2^{-n/2-1}\max_k|\xi_{n,k}|$, and $\max_k|\xi_{n,k}|\approx\sqrt{2n\log2}$. For $n=4,\dots,16$ estimate $\mathbb E[G_n]$ (10^4 draws of the maxima suffice: sample the $2^n$ normals directly). Fit the slope of $\log(\mathbb E G_n/\sqrt n)$ against $\log 2^n$. Explain how $\sum_n\sqrt n\,2^{-n/2}<\infty$ plus Borel–Cantelli gives a.s. uniform convergence.
3. **Hölder check.** On one path at $N=16$, plot $\max_{|t-s|\le h}|W_t-W_s|$ against $h$ and overlay $\sqrt{2h\log(1/h)}$ (Lévy modulus, Unit 05 preview).
4. **Donsker, exactly.** Let $S_k$ be a simple $\pm1$ walk and $M_n=\max_{k\le n}S_k$. By the reflection principle, for integers $m\ge0$: $\mathbb P(M_n\ge m)=2\,\mathbb P(S_n>m)+\mathbb P(S_n=m)$, computable from the binomial law (`scipy.stats.binom`) with no simulation. Compute $D_n=\sup_x|\mathbb P(M_n/\sqrt n\le x)-(2\Phi(x)-1)|$ (the limit is the law of $\max_{t\le1}W_t\stackrel d=|N(0,1)|$) for $n=2^4,\dots,2^{16}$, and fit the slope of $\log D_n$ against $\log n$.
5. **Cross-check by simulation.** For $n=1024$, simulate $10^5$ walks and confirm the empirical law of $M_n/\sqrt n$ agrees with the exact one (KS).

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| (a) covariance | $\max_{64\times64}\lvert\widehat{\operatorname{Cov}}(W_s,W_t)-s\wedge t\rvert<10^{-2}$ | $10^6$ paths, $N=10$ |
| (b) series rate | slope of $\log(\mathbb E G_n/\sqrt n)$ vs $\log 2^n$ is $-0.5\pm0.1$ | $n$ range, draws |
| (c) Donsker | slope of $\log D_n$ vs $\log n$ is $-0.5\pm0.1$ (exact computation) | $n$ range |
| simulation cross-check | KS $p>0.01$ between simulated and exact law of $M_{1024}/\sqrt{1024}$ | seed |

## Deliverable
Notebook with the covariance error heat map, the two log-log plots with fitted slopes, and the modulus plot.

## Readings
P: LG 1.1–1.4, 2.1–2.2 (PDF pp. 15–41). S: KS 2.1–2.4 (PDF pp. 70–93); SP Ch. 2–4, 20 (simulation); ST Ch. 3, 5.4; CI VIII.8; AR Ch. 2, 3.3; free: Mörters–Peres 1.1–1.2.
