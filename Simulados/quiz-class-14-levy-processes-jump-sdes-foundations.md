---
quiz: "Class 14 — Lévy Processes and Jump SDEs: foundations"
tags:
  foundations: "Foundations: definition, triplet and decomposition together"
  formal-setup: "Formal setup: Poisson random measures and Lévy measures"
  conditions: "Conditions: integrability, compensation, positivity"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal statements: Lévy–Khintchine and Itô's formula with jumps"
  empirics: "Numerical verification by simulation and testing"
---

## foundations

Q: Which statement correctly gives the definition of a Lévy process $X$ and what its triplet $(b,\sigma^2,\nu)$ determines, with the exponent $\psi(u)=ibu-\tfrac12\sigma^2u^2+\int(e^{iuy}-1-iuy\mathbf 1_{\{|y|<1\}})\nu(dy)$?
- $X_0=0$, independent and stationary increments, continuous paths; $\mathbb Ee^{iuX_t}=e^{t\psi(u)}$, and the triplet fixes the law for any choice of truncation function, $b$ included
- $X_0=0$, independent and stationary increments, stochastically continuous; a càdlàg version exists, $\mathbb Ee^{iuX_t}=e^{t\psi(u)}$, the triplet fixes the law; $b$ is truncation-dependent
- $X_0=0$, independent and stationary increments, stochastically continuous; a càdlàg version exists, $\mathbb Ee^{iuX_t}=e^{t\psi(u)}$, and the triplet fixes only the marginal law of $X_1$
- $X_0=0$, independent increments with Gaussian marginals, stochastically continuous; $\mathbb Ee^{iuX_t}=e^{t\psi(u)}$, and $\nu$ fixes the law once $b$ and $\sigma^2$ are both set to zero
<!-- YW5zOjE= -->
> The definition asks only for stochastic continuity (a càdlàg modification then exists; paths jump). Stationary independent increments make the law of the whole process a function of the law of $X_1$, so the triplet determines all finite-dimensional distributions. The drift $b$ changes with the cut-off $\mathbf 1_{\{|y|<1\}}$; $\sigma^2$ and $\nu$ do not. Continuous paths would force $\nu=0$ (BM with drift).
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Lévy processes), Common pitfalls (truncation); Applebaum (AP) 1.3 "Lévy processes"

Q: Let $X$ have triplet $(b,\sigma^2,\nu)$, jump measure $N$ on $[0,\infty)\times\mathbb R$ with intensity $dt\otimes\nu$, and $\widetilde N=N-dt\otimes\nu$. Which form of the Lévy–Itô decomposition is correct, with the reason for the treatment of each jump size?
- $X_t=bt+\sigma B_t+\int_0^t\int_{|y|<1}y\,N(ds,dy)+\int_0^t\int_{|y|\ge1}y\,\widetilde N(ds,dy)$; big jumps are compensated because they carry the heavy tail
- $X_t=bt+\sigma B_t+\int_0^t\int_{\mathbb R}y\,\widetilde N(ds,dy)$, with $B$ a BM independent of $N$; all jumps are compensated so that the sum is a martingale
- $X_t=bt+\sigma B_t+\int_0^t\int_{|y|<1}y\,\widetilde N(ds,dy)+\int_0^t\int_{|y|\ge1}y\,N(ds,dy)$, $B$ correlated with $N$; the small jumps' sum diverges without compensation
- $X_t=bt+\sigma B_t+\int_0^t\int_{|y|<1}y\,\widetilde N(ds,dy)+\int_0^t\int_{|y|\ge1}y\,N(ds,dy)$, $B$ independent of $N$; uncompensated small jumps may diverge
<!-- YW5zOjM= -->
> Small jumps are summable only after compensation ($\int_{|y|<1}y^2\nu<\infty$ gives an $L^2$ limit; $\int_{|y|<1}|y|\nu$ may be infinite), while big jumps are finitely many on compacts (compound Poisson) and need no compensation — compensating them would require $\int_{|y|\ge1}|y|\nu<\infty$, which can fail (stable, $\alpha\le1$). The Brownian part is independent of the jump measure.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Lévy–Itô decomposition); Applebaum (AP) 2.4 "The Lévy–Itô decomposition"

## formal-setup

Q: Let $(E,\mathcal E)$ be a measurable space and $\mu$ a measure on it. Which is the correct definition of a Poisson random measure $N$ with intensity $\mu$ as used in the course?
- $\mu$ is σ-finite; $N(A)\sim\mathrm{Poisson}(\mu(A))$ for every $A$ with $\mu(A)<\infty$; $N(A_1),\dots,N(A_k)$ are independent for disjoint $A_1,\dots,A_k$
- $\mu$ is finite; $N(A)\sim\mathrm{Poisson}(\mu(A))$ for every measurable $A$; $N(A_1),\dots,N(A_k)$ are independent for any sets $A_1,\dots,A_k$ in $\mathcal E$
- $\mu$ is σ-finite; $N(A)\sim\mathrm{Poisson}(\mu(A))$ for every $A$ with $\mu(A)<\infty$; $\mathbb EN(A)N(B)=\mu(A)\mu(B)$ for disjoint sets, with no independence
- $\mu$ is σ-finite; $\mathbb EN(A)=\mu(A)$ for every $A$ with $\mu(A)<\infty$; $N(A_1),\dots,N(A_k)$ are independent for disjoint $A_1,\dots,A_k$
<!-- YW5zOjA= -->
> The definition needs Poisson marginals and independence on disjoint sets; σ-finiteness of $\mu$ is what allows Lévy measures with $\nu(\mathbb R)=\infty$. A finite $\mu$ excludes infinite activity, and independence cannot hold for overlapping sets. Matching means only (or uncorrelatedness) does not give a PRM — Campbell's formula would fail.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Poisson random measures); Çinlar (CI) VI; Applebaum (AP) 2.3

Q: A Lévy measure $\nu$ on $\mathbb R$ must satisfy $\nu(\{0\})=0$ and an integrability condition. Which condition is the right one, and what does each weaker or stronger version exclude or allow?
- $\int y^2\nu(dy)<\infty$; weaker conditions would allow processes with infinite variance, which then fail to be semimartingales at all
- $\nu(\mathbb R)<\infty$; infinitely many jumps on a compact interval would make the paths fail to be càdlàg
- $\int(1\wedge y^2)\nu(dy)<\infty$; this allows infinite activity and variance while small jumps stay square-summable
- $\int(1\wedge|y|)\nu(dy)<\infty$; this is needed so that the sum of the jumps of $X$ on $[0,t]$ converges absolutely
<!-- YW5zOjI= -->
> $\int(1\wedge y^2)\nu<\infty$ is exactly what the Lévy–Itô construction needs: small jumps square-summable after compensation, finitely many big jumps. $\int y^2\nu<\infty$ excludes stable laws, which are semimartingales; $\nu(\mathbb R)<\infty$ is finite activity, and infinite activity is compatible with càdlàg paths; $\int(1\wedge|y|)\nu<\infty$ characterises finite variation (with $\sigma=0$), a special class.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Lévy processes; Path classes); Applebaum (AP) 1.2 "Infinite divisibility"

## conditions

Q: Let $N$ be a Poisson random measure with σ-finite intensity $\mu$ and $f$ measurable. Which statement gives the correct conditions for $\int f\,dN$ and $\int f\,d\widetilde N$ ($\widetilde N=N-\mu$), with the identity that holds under each?
- $\int f\,dN$ exists a.s. iff $\int(1\wedge|f|)d\mu<\infty$, and Campbell gives $\mathbb Ee^{-\int f\,dN}=\exp(-\int(1-e^{-f})d\mu)$ for $f\ge0$; $\int f\,d\widetilde N$ is an $L^2$ isometry when $\int f^2d\mu<\infty$
- $\int f\,dN$ exists a.s. iff $\int|f|\,d\mu<\infty$, and Campbell gives $\mathbb Ee^{-\int f\,dN}=\exp(-\int(1-e^{-f})d\mu)$ for $f\ge0$; $\int f\,d\widetilde N$ is an $L^2$ isometry when $\int f^2d\mu<\infty$
- $\int f\,dN$ exists a.s. iff $\int(1\wedge|f|)d\mu<\infty$, and Campbell gives $\mathbb Ee^{-\int f\,dN}=\exp(-\int(1-e^{-f})d\mu)$ for $f\ge0$; $\int f\,d\widetilde N$ is an $L^2$ isometry when $\int|f|d\mu<\infty$
- $\int f\,dN$ exists a.s. iff $\int(1\wedge|f|)d\mu<\infty$, and Campbell gives $\mathbb Ee^{-\int f\,dN}=\exp(-\int(e^{-f}-1)d\mu)$ for $f\ge0$; $\int f\,d\widetilde N$ is an $L^2$ isometry when $\int f^2d\mu<\infty$
<!-- YW5zOjA= -->
> Big values of $f$ are taken finitely often iff $\mu(|f|>1)<\infty$, and small values are summable iff $\int_{|f|\le1}|f|d\mu<\infty$: together $\int(1\wedge|f|)d\mu<\infty$. The isometry $\mathbb E(\int f\,d\widetilde N)^2=\int f^2d\mu$ requires $f\in L^2(\mu)$, not $L^1$. $\int|f|d\mu<\infty$ is sufficient, not necessary; the sign in the exponent must make the Laplace transform at most $1$.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Poisson random measures: Campbell / exponential formula), Self-check question 2; Çinlar (CI) VI; Applebaum (AP) 2.3

Q: Let $Y$ be a semimartingale with jumps $\Delta Y$ and $Z=1+\int Z_-dY$ its Doléans-Dade exponential, to be used as a density process $\frac{d\mathbb Q}{d\mathbb P}\big|_{\mathcal F_t}=Z_t$ on $[0,T]$. Which pair of conditions is required for $\mathbb Q$ to be a probability measure equivalent to $\mathbb P$?
- $\Delta Y\ge-1$ at all jumps, so that $Z\ge0$, and $Z$ a local martingale, so that $\mathbb EZ_T\le1$ holds
- $\Delta Y>-1$ at all jumps, so that $Z>0$, and $Z$ a true martingale on $[0,T]$, so that $\mathbb EZ_T=1$
- $\Delta Y>-1$ at all jumps, so that $Z>0$, and $Y$ a local martingale, so that $Z$ is automatically a martingale
- $\Delta Y<1$ at all jumps, so that $Z>0$, and $Z$ a true martingale on $[0,T]$, so that $\mathbb EZ_T=1$
<!-- YW5zOjE= -->
> The product $\prod(1+\Delta Y_s)e^{-\Delta Y_s}$ is positive iff every jump exceeds $-1$; a jump equal to $-1$ kills $Z$ and gives only $\mathbb Q\ll\mathbb P$. Total mass one needs $\mathbb EZ_T=1$, i.e. a true martingale; a local martingale exponential is in general only a supermartingale ($\mathbb EZ_T<1$ possible), the same failure as for continuous densities.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Doléans-Dade exponential; Change of measure); Applebaum (AP) 5.1–5.2; rules/09_representation-girsanov.md, Common pitfalls

## assumptions

Q: Let $N$ be a Poisson process of rate $\lambda$ and $\widetilde N_t=N_t-\lambda t$. The course requires integrands against $\widetilde N$ to be predictable (e.g. $N_{s-}$, not $N_s$). What does predictability buy, as the comparison of $\int_0^tN_{s-}d\widetilde N_s$ and $\int_0^tN_s\,d\widetilde N_s$ shows?
- It buys the martingale property: $\int N_{s-}d\widetilde N_s$ has mean $0$, while $\int_0^tN_sd\widetilde N_s$ exceeds it by $N_t$, so its mean is $\lambda t$
- It buys nothing here: $N_s=N_{s-}$ for Lebesgue-a.e. $s$, so by Fubini the two integrals coincide a.s. and both have mean $0$
- It buys finite variation: $\int N_{s-}d\widetilde N_s$ is of finite variation, while $\int N_sd\widetilde N_s$ has infinite variation from the jump times
- It buys the martingale property: $\int N_{s-}d\widetilde N_s$ has mean $0$, while $\int_0^tN_sd\widetilde N_s$ exceeds it by $\lambda t$, a deterministic drift
<!-- YW5zOjA= -->
> The integrals differ only at jump times: $\int(N_s-N_{s-})dN_s=\sum(\Delta N_s)^2=N_t$, while the $ds$ part is unaffected (a.e. equality). So $\int N_s\,d\widetilde N_s=\int N_{s-}d\widetilde N_s+N_t$, with mean $\lambda t$: the non-predictable integrand "sees" the jump it integrates against. The Lebesgue-a.e. argument fails because $dN$ charges exactly the jump times.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Stochastic integrals and Itô's formula with jumps), Common pitfalls (non-predictable integrands); Applebaum (AP) 4.1–4.2

Q: For the jump SDE $dX=b(X_-)dt+\sigma(X_-)dB+\int_{|y|<c}F(X_-,y)\widetilde N(dt,dy)+\int_{|y|\ge c}G(X_-,y)N(dt,dy)$ with Lévy measure $\nu$, which hypotheses give existence and uniqueness, and what does each buy?
- Lipschitz $b,\sigma$ and $\sup_y|F(x,y)-F(x',y)|\le K|x-x'|$; the uniform-in-$y$ bound controls small jumps, and $G$ must also be Lipschitz in $x$
- Lipschitz $b,\sigma$ and $\int_{|y|<c}|F(x,y)-F(x',y)|\nu(dy)\le K|x-x'|$; the $L^1(\nu)$ bound controls the small jumps, and interlacing adds the big ones
- Lipschitz $b,\sigma$ and $\int_{|y|<c}|F(x,y)-F(x',y)|^2\nu(dy)\le K|x-x'|^2$; Picard works for small jumps, and interlacing adds the big ones
- Lipschitz $b,\sigma$ and $\int_{|y|<c}|F(x,y)-F(x',y)|^2\nu(dy)\le K|x-x'|^2$; Picard works for all jumps, and $G$ must satisfy the same $L^2(\nu)$ bound
<!-- YW5zOjI= -->
> The small-jump integral is controlled by the isometry $\mathbb E|\int F\,d\widetilde N|^2=\mathbb E\int\int F^2\nu\,dt$, so the Lipschitz condition is in $L^2(\nu)$; the big jumps are finitely many on compacts, so the solution is built between them by interlacing, with no integrability required of $G$. A uniform-in-$y$ bound is neither needed nor natural; the $L^1(\nu)$ version fits finite-variation integrals, not the compensated one.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (SDEs with jumps); Applebaum (AP) 6.2 "Stochastic differential equations – existence and uniqueness", 2.5 "The interlacing construction"

## formal-results

Q: Which is the complete statement of the Lévy–Khintchine theorem, for the truncation $\mathbf 1_{\{|y|<1\}}$?
- A law $\mu$ on $\mathbb R$ is infinitely divisible iff $\hat\mu(u)=e^{\psi(u)}$ with $\psi(u)=ibu-\tfrac12\sigma^2u^2+\int(e^{iuy}-1-iuy\mathbf 1_{\{|y|<1\}})\nu(dy)$ for a unique triplet $(b,\sigma^2,\nu)$, $\nu$ a Lévy measure
- A law $\mu$ on $\mathbb R$ is infinitely divisible iff $\hat\mu(u)=e^{\psi(u)}$ with $\psi(u)=ibu-\tfrac12\sigma^2u^2+\int(e^{iuy}-1)\nu(dy)$ for a unique triplet $(b,\sigma^2,\nu)$, with $\nu$ any σ-finite measure
- A law $\mu$ on $\mathbb R$ is infinitely divisible iff $\hat\mu(u)=e^{\psi(u)}$ with $\psi(u)=ibu-\tfrac12\sigma^2u^2+\int(e^{iuy}-1-iuy\mathbf 1_{\{|y|<1\}})\nu(dy)$ for some triplet, unique only up to the drift $b$
- A law $\mu$ on $\mathbb R$ with finite variance is infinitely divisible iff $\hat\mu(u)=e^{\psi(u)}$ with $\psi(u)=ibu-\tfrac12\sigma^2u^2+\int(e^{iuy}-1-iuy)\nu(dy)$ for a unique triplet, $\nu$ a Lévy measure with $\int y^2\nu<\infty$
<!-- YW5zOjA= -->
> The theorem is an equivalence with uniqueness of the triplet once the truncation is fixed (change the truncation and only $b$ changes, deterministically). Without the compensating term the integral need not converge for infinite-variation $\nu$; the finite-variance form is a special case (it excludes stable laws).
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Lévy processes: Lévy–Khintchine), Learning goals; Applebaum (AP) 1.2 "Infinite divisibility"

Q: For $dY=G\,dt+F\,dB+\int_{|y|<1}H(t,y)\widetilde N(dt,dy)+\int_{|y|\ge1}K(t,y)N(dt,dy)$ with predictable integrands and $f\in C^2$, which second-order and small-jump terms does Itô's formula with jumps contain?
- $\tfrac12f''(Y_{t-})\,d[Y]_t$ with the full bracket, and $\int_{|y|<1}[f(Y_{t-}+H)-f(Y_{t-})]\widetilde N(dt,dy)$ with no further $\nu\,dt$ correction
- $\tfrac12f''(Y_{t-})F^2dt$, and $\int_{|y|<1}[f(Y_{t-}+H)-f(Y_{t-})]\widetilde N(dt,dy)+\int_{|y|<1}[f(Y_{t-}+H)-f(Y_{t-})-Hf'(Y_{t-})]\nu(dy)dt$
- $\tfrac12f''(Y_{t-})\,d\langle Y\rangle_t$ with the predictable bracket, and $\int_{|y|<1}[f(Y_{t-}+H)-f(Y_{t-})]\widetilde N(dt,dy)+\int_{|y|<1}[\dots]\nu(dy)dt$
- $\tfrac12f''(Y_{t})F^2dt$, and $\int_{|y|<1}[f(Y_{t}+H)-f(Y_{t})]\widetilde N(dt,dy)+\int_{|y|<1}[f(Y_{t}+H)-f(Y_{t})-Hf'(Y_{t})]\nu(dy)dt$
<!-- YW5zOjE= -->
> Only the continuous part $[Y]^c=\int F^2dt$ enters $\tfrac12f''$; jumps are handled exactly by $f(Y_-+H)-f(Y_-)$, and since $f'(Y_-)H$ was already counted inside $f'(Y_-)dY$, the remainder $f(Y_-+H)-f(Y_-)-Hf'(Y_-)$ appears against $\nu\,dt$. Using $[Y]$ or $\langle Y\rangle$ double-counts the jumps; evaluating at $Y_t$ breaks predictability.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Stochastic integrals and Itô's formula with jumps), Common pitfalls; Applebaum (AP) 4.4 "Itô's formula"

## empirics

Q: Variance-gamma samples $X^{(1)},\dots,X^{(P)}$ of $X_t$ are simulated by gamma subordination, and the closed-form characteristic function $\varphi(u)=(1-iu\theta\kappa+\tfrac12\sigma^2\kappa u^2)^{-t/\kappa}$ is known (parameters $\theta,\sigma,\kappa,t$). Which test of the sampler is the course's design?
- Compare the sample mean and variance with $\theta t$ and $(\sigma^2+\theta^2\kappa)t$; matching two moments identifies the law of $X_t$, so no other check is needed
- Compare the empirical CDF with the normal CDF of the same mean and variance by a KS test; a rejection confirms the sampler has the right heavy tails
- Compare the empirical characteristic function with $\varphi(u)$ on a grid of $u$, within $3\sqrt2\,\mathrm{SE}$, where $\mathrm{SE}=\sqrt{(1-|\varphi(u)|^2)/P}$
- Compare the empirical characteristic function with $\varphi(u)$ on a grid of $u$, within $3\,\mathrm{SE}$, where $\mathrm{SE}=\sqrt{|\varphi(u)|^2/P}$ for every $u$
<!-- YW5zOjI= -->
> The ECF $\frac1P\sum e^{iuX^{(k)}}$ is unbiased for $\varphi(u)$ with total variance $(1-|\varphi(u)|^2)/P$ split between real and imaginary parts, so each component deviates by about $\mathrm{SE}$; the $3\sqrt2\,\mathrm{SE}$ band is a per-$u$ check, and with 20 values of $u$ an occasional near-miss is expected. Two moments do not identify a law; rejecting normality says nothing about matching VG; $|\varphi|^2/P$ is not the variance.
> Ref: rules/14_levy-processes-jump-sdes.md, Code patterns (variance gamma and the empirical characteristic function); Applebaum (AP) 1.3.2

Q: An infinite-activity Lévy process with Lévy measure $\nu$ is simulated by keeping only jumps with $|y|\ge\epsilon$ (a compound Poisson process with $\nu$ restricted). Which statement about the bias and its correction is correct?
- Dropping the jumps with $|y|<\epsilon$ is unbiased because they are compensated in the definition; only the tail $|y|\ge1$ needs care when $\int_{|y|\ge1}y^2\nu=\infty$
- Dropping them biases variance and skew; the fix is to add back their compensator drift $-\int_{\epsilon\le|y|<1}y\,\nu(dy)$ and nothing else, which removes all of the moment bias
- Dropping them biases variance and skew; the fix is to replace them by a Brownian term with variance $\int_{|y|<\epsilon}|y|\,\nu(dy)$ per unit time, plus the matching drift correction
- Dropping them biases variance and skew; the fix is to keep the compensating drift and replace them by a Brownian term with variance $\int_{|y|<\epsilon}y^2\nu(dy)$ per unit time
<!-- YW5zOjM= -->
> The small jumps contribute $t\int_{|y|<\epsilon}y^2\nu$ to the variance (plus higher cumulants), so dropping them, even with the drift compensated, understates variance; the Asmussen–Rosiński correction replaces them by a Gaussian with that variance. The compensator term only fixes the mean. The $|y|$ integral is the wrong second moment and may even be infinite.
> Ref: rules/14_levy-processes-jump-sdes.md, Common pitfalls (dropping small jumps; Asmussen–Rosiński); Key concepts (Lévy–Itô decomposition); Applebaum (AP) 2.5
