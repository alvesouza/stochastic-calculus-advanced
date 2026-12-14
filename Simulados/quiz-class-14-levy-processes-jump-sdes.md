---
quiz: "Class 14 — Lévy Processes and Jump SDEs: derivations"
tags:
  levy-khintchine: "Lévy–Khintchine triplets and path classes"
  subordination: "Subordinators and subordination"
  prm-ito: "Poisson random measures, Lévy–Itô and Itô's formula with jumps"
  exponentials: "Doléans-Dade exponentials and change of measure"
---

## levy-khintchine

Q: Let $X_t=\sum_{k\le N_t}Y_k$ be a compound Poisson process: $N$ Poisson with rate $\lambda>0$, $(Y_k)$ iid with law $F$ on $\mathbb R\setminus\{0\}$, independent of $N$. With the Lévy–Khintchine exponent written as $\psi(u)=ibu-\tfrac12\sigma^2u^2+\int(e^{iuy}-1-iuy\mathbf 1_{\{|y|<1\}})\nu(dy)$ and $\mathbb Ee^{iuX_t}=e^{t\psi(u)}$, which triplet $(b,\sigma^2,\nu)$ does $X$ have?
- $(0,\,0,\,\lambda F)$, because $\mathbb Ee^{iuX_t}=\exp\bigl(t\lambda\int(e^{iuy}-1)F(dy)\bigr)$ has no linear term in $u$
- $(\lambda\int yF(dy),\,0,\,\lambda F)$, because the truncation term $-iuy\mathbf 1_{\{|y|<1\}}$ must be added back for every jump
- $(\lambda\int_{|y|<1}yF(dy),\,0,\,\lambda F)$, because $-iuy\mathbf 1_{\{|y|<1\}}$ in $\psi$ must be cancelled by a drift
- $(\lambda\int_{|y|<1}yF(dy),\,0,\,F)$, because $-iuy\mathbf 1_{\{|y|<1\}}$ in $\psi$ must be cancelled by a drift
<!-- YW5zOjI= -->
> Conditioning on $N_t$ gives $\mathbb Ee^{iuX_t}=\exp(t\lambda(\hat F(u)-1))=\exp(t\int(e^{iuy}-1)\lambda F(dy))$. Matching with $\psi$, whose integrand subtracts $iuy\mathbf 1_{\{|y|<1\}}$, requires $b=\int_{|y|<1}y\,\lambda F(dy)$; the Lévy measure is $\lambda F$, not $F$. The drift zero is right only without truncation; adding back all jumps uses the wrong cut-off. This is the pitfall that "$b$ depends on the truncation function".
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Lévy processes), Self-check question 1, Common pitfalls; Applebaum (AP) 1.2 "Infinite divisibility", 1.3

Q: Let $X$ be a Lévy process with triplet $(b,0,\nu)$, $\nu(dy)=(c_+\mathbf 1_{y>0}+c_-\mathbf 1_{y<0})|y|^{-1-\alpha}dy$, $c_\pm\ge0$ not both zero, $\alpha\in(0,2)$. Path classes are: finite activity iff $\nu(\mathbb R)<\infty$; finite variation iff $\sigma=0$ and $\int(1\wedge|y|)\nu(dy)<\infty$. Which conclusion is derived correctly?
- Finite variation iff $\alpha<1$, since $\int_0^1y\cdot y^{-1-\alpha}dy<\infty\iff\alpha<1$; infinite activity for all $\alpha$; $\mathbb E|X_t|<\infty$ iff $\alpha>1$
- Finite variation iff $\alpha<2$, since $\int_0^1y^2\cdot y^{-1-\alpha}dy<\infty\iff\alpha<2$; infinite activity for all $\alpha$; $\mathbb E|X_t|<\infty$ iff $\alpha>1$
- Finite variation iff $\alpha<1$, since $\int_0^1y\cdot y^{-1-\alpha}dy<\infty\iff\alpha<1$; finite activity iff $\alpha<1$; $\mathbb EX_t^2<\infty$ iff $\alpha>1$
- Finite variation iff $\alpha>1$, since $\int_1^\infty y\cdot y^{-1-\alpha}dy<\infty\iff\alpha>1$; infinite activity for all $\alpha$; $\mathbb E|X_t|<\infty$ iff $\alpha<1$
<!-- YW5zOjA= -->
> Near $0$, $\int_0^1y^{-\alpha}dy<\infty$ iff $\alpha<1$ (finite variation); $\int_0^1y^{-1-\alpha}dy=\infty$ always (infinite activity); at infinity $\int_1^\infty y^{-\alpha}dy<\infty$ iff $\alpha>1$ (finite mean), while $\int_1^\infty y^{1-\alpha}=\infty$ for $\alpha<2$ (infinite variance). The $y^2$ test is the Lévy-measure condition, satisfied for every $\alpha<2$; the large-jump tail governs moments, not variation.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Lévy–Itô decomposition: Path classes; Stable processes), Common pitfalls; Applebaum (AP) 1.2, 2.4

## subordination

Q: Let $G$ be a gamma subordinator with $\mathbb EG_t=t$ and $\mathrm{Var}\,G_t=\kappa t$ ($\kappa>0$), so $G_t\sim\mathrm{Gamma}(\text{shape }t/\kappa,\text{ scale }\kappa)$ and $\mathbb Ee^{-\lambda G_t}=(1+\kappa\lambda)^{-t/\kappa}$. Its Laplace exponent is $\phi(\lambda)=\int_0^\infty(1-e^{-\lambda y})\nu(dy)$ (no drift). Using Frullani's integral $\int_0^\infty(1-e^{-\lambda y})y^{-1}e^{-\beta y}dy=\log(1+\lambda/\beta)$, which Lévy measure $\nu$ is correct?
- $\nu(dy)=y^{-1}e^{-y/\kappa}dy$, giving $\phi(\lambda)=\log(1+\kappa\lambda)$ and infinite activity
- $\nu(dy)=\kappa^{-1}e^{-y/\kappa}dy$, giving $\phi(\lambda)=\kappa^{-1}\log(1+\kappa\lambda)$ and finite activity
- $\nu(dy)=\kappa^{-1}y^{-2}e^{-y/\kappa}dy$, giving $\phi(\lambda)=\kappa^{-1}\log(1+\kappa\lambda)$ and infinite variation
- $\nu(dy)=\kappa^{-1}y^{-1}e^{-y/\kappa}dy$, giving $\phi(\lambda)=\kappa^{-1}\log(1+\kappa\lambda)$ and infinite activity
<!-- YW5zOjM= -->
> $-\log\mathbb Ee^{-\lambda G_1}=\kappa^{-1}\log(1+\kappa\lambda)$; Frullani with $\beta=1/\kappa$ gives $\int(1-e^{-\lambda y})y^{-1}e^{-y/\kappa}dy=\log(1+\kappa\lambda)$, so the prefactor $\kappa^{-1}$ is needed. $\nu(0,\infty)=\infty$ (the $y^{-1}$ singularity) but $\int(1\wedge y)\nu<\infty$, as a subordinator requires. The exponential density gives a compound Poisson exponent $\lambda/(1+\kappa\lambda)$, not a logarithm; $y^{-2}$ violates $\int(1\wedge y)\nu<\infty$.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Subordinators and subordination), Self-check question 1; Applebaum (AP) 1.3.2 "Subordinators"

Q: Let $X_t=\theta G_t+\sigma W_{G_t}$ (variance gamma): $W$ a standard Brownian motion, $G$ an independent gamma subordinator with $\mathbb EG_t=t$, $\mathrm{Var}\,G_t=\kappa t$ and Laplace exponent $\phi(\lambda)=\kappa^{-1}\log(1+\kappa\lambda)$, and $\theta\in\mathbb R$, $\sigma>0$. Using $\psi_{X}(u)=-\phi(-\psi_B(u))$ with $\psi_B(u)=i\theta u-\tfrac12\sigma^2u^2$ the exponent of $\theta t+\sigma W_t$, what is $\mathbb Ee^{iuX_t}$?
- $(1-iu\theta\kappa+\sigma^2\kappa u^2)^{-t/\kappa}$, with the Brownian exponent entering without its factor $\tfrac12$
- $(1-iu\theta\kappa+\tfrac12\sigma^2\kappa u^2)^{-t/\kappa}$, from $-\kappa^{-1}\log(1-\kappa\psi_B(u))$ times $t$
- $(1+iu\theta\kappa+\tfrac12\sigma^2\kappa u^2)^{-t/\kappa}$, from $-\kappa^{-1}\log(1+\kappa\psi_B(u))$ times $t$
- $(1-iu\theta\kappa+\tfrac12\sigma^2\kappa u^2)^{-t\kappa}$, from $-\kappa\log(1-\kappa\psi_B(u))$ times $t$
<!-- YW5zOjE= -->
> Conditioning on $G_t$: $\mathbb Ee^{iuX_t}=\mathbb Ee^{G_t\psi_B(u)}=\exp(-t\phi(-\psi_B(u)))=(1-\kappa\psi_B(u))^{-t/\kappa}=(1-iu\theta\kappa+\tfrac12\sigma^2\kappa u^2)^{-t/\kappa}$, the formula checked by the course's empirical-characteristic-function code. Plugging $+\psi_B$ into $\phi$ flips the sign of the drift term; the exponent $-t\kappa$ inverts the gamma scaling.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Subordinators and subordination: Variance gamma), Code patterns; Applebaum (AP) 1.3.2

## prm-ito

Q: Let $N$ be the jump measure of a Lévy process with Lévy measure $\nu$, $\widetilde N(ds,dy)=N(ds,dy)-ds\,\nu(dy)$, and for $0<\delta<\epsilon\le1$ let $M^\epsilon_t=\int_0^t\int_{\epsilon\le|y|<1}y\,\widetilde N(ds,dy)$. In the Lévy–Itô proof one shows $(M^\epsilon)$ is Cauchy in $\mathbb H^2$ as $\epsilon\downarrow0$. Which bound is the correct step?
- $\mathbb E\sup_{s\le t}|M^\delta_s-M^\epsilon_s|^2\le4t\int_{\delta\le|y|<\epsilon}y^2\nu(dy)$, by Doob's $L^2$ inequality and the isometry of $\widetilde N$
- $\mathbb E\sup_{s\le t}|M^\delta_s-M^\epsilon_s|^2=t\int_{\delta\le|y|<\epsilon}y^2\nu(dy)$, by the isometry of $\widetilde N$ alone at the end time $t$
- $\mathbb E\sup_{s\le t}|M^\delta_s-M^\epsilon_s|\le t\int_{\delta\le|y|<\epsilon}|y|\,\nu(dy)$, by bounding the compensated sum by its total variation
- $\mathbb E\sup_{s\le t}|M^\delta_s-M^\epsilon_s|^2\le4t\int_{\delta\le|y|<\epsilon}y^2\nu(dy)$, by Doob's inequality applied to the uncompensated sums $\int y\,N$
<!-- YW5zOjA= -->
> $M^\delta-M^\epsilon$ is an $L^2$ martingale with $\mathbb E|M^\delta_t-M^\epsilon_t|^2=t\int_{\delta\le|y|<\epsilon}y^2\nu$ (isometry), and Doob's inequality gives the factor $4$ for the supremum; $\int_{|y|<1}y^2\nu<\infty$ makes the bound vanish. The isometry alone bounds the end value, not the supremum; the $L^1$ bound needs $\int|y|\nu<\infty$, false for infinite variation; uncompensated sums are not martingales.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Lévy–Itô decomposition: Proof idea), Self-check question 3; Applebaum (AP) 2.4 "The Lévy–Itô decomposition"

Q: Let $X$ be a Lévy process with triplet $(b,\sigma^2,\nu)$ (truncation $\mathbf 1_{\{|y|<1\}}$) and $\int_{|y|\ge1}e^y\nu(dy)<\infty$. Applying Itô's formula with jumps to $e^{X_t}$, the $dt$-part of $d(e^{X_t})/e^{X_{t-}}$ is a constant $c$. Which $c$, so that $e^{X_t}$ is a martingale iff $c=0$?
- $c=b+\tfrac12\sigma^2+\int(e^y-1-y)\nu(dy)$, compensating every jump by its full size $y$
- $c=b+\tfrac12\sigma^2+\int(e^y-1)\nu(dy)$, as the compensator of $\widetilde N$ contributes no extra term
- $c=b+\tfrac12\sigma^2+\int(e^y-1-y\mathbf 1_{\{|y|<1\}})\nu(dy)$, i.e. $c=\psi(-i)$ for the exponent $\psi$
- $c=b+\int(e^y-1-y\mathbf 1_{\{|y|<1\}})\nu(dy)$, i.e. $c=\psi(-i)$ without the Brownian term
<!-- YW5zOjI= -->
> Itô with jumps: $de^X=e^{X_-}(b\,dt+\sigma dB+\tfrac12\sigma^2dt)+e^{X_-}\int_{|y|<1}(e^y-1)\widetilde N+e^{X_-}\int_{|y|<1}(e^y-1-y)\nu\,dt+e^{X_-}\int_{|y|\ge1}(e^y-1)N$; compensating the big jumps adds $\int_{|y|\ge1}(e^y-1)\nu\,dt$. The total drift is $\psi(-i)=\log\mathbb Ee^{X_1}$. Compensating every jump by $y$ uses the wrong truncation (the drift $b$ already accounts for small jumps only); dropping the $-y\mathbf 1$ term ignores the $f'$ correction in the small-jump part.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Stochastic integrals and Itô's formula with jumps), Self-check question 5; Applebaum (AP) 4.4 "Itô's formula", 5.2

Q: Let $X_t=\mu t+\sigma B_t+\sum_{k\le N_t}Y_k$ with $\mu\in\mathbb R$, $\sigma>0$, $B$ a standard Brownian motion, $N$ an independent Poisson process of rate $\lambda$ and $(Y_k)$ iid with law $F$, independent of $(B,N)$ (here $\mu$ is the raw drift, no truncation). Computing $\lim_{h\downarrow0}h^{-1}(\mathbb Ef(x+X_h)-f(x))$ for $f\in C^2_c$, which generator results?
- $Af(x)=\mu f'(x)+\tfrac12\sigma^2f''(x)+\lambda\int\bigl(f(x+y)-f(x)-yf'(x)\bigr)F(dy)$
- $Af(x)=\mu f'(x)+\sigma^2f''(x)+\lambda\int\bigl(f(x+y)-f(x)\bigr)F(dy)$, the full $\sigma^2$ for the Brownian part
- $Af(x)=\mu f'(x)+\tfrac12\sigma^2f''(x)+\lambda\int f(x+y)\,F(dy)$, the jump rate times the post-jump value
- $Af(x)=\mu f'(x)+\tfrac12\sigma^2f''(x)+\lambda\int\bigl(f(x+y)-f(x)\bigr)F(dy)$
<!-- YW5zOjM= -->
> In time $h$ a jump occurs with probability $\lambda h+o(h)$, changing $f$ by $\int(f(x+y)-f(x))F(dy)$; the continuous part contributes $\mu f'+\tfrac12\sigma^2f''$. The term $-yf'(x)$ belongs only when the jumps are compensated in the drift (the Lévy–Khintchine form with truncation); with the raw drift $\mu$ it would double-count. Omitting $-f(x)$ gives an operator that does not kill constants.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Markov and semimartingale structure: Generator); Applebaum (AP) 3.3; rules/11_markov-generators-martingale-problem.md, Key concepts (Feller semigroups: Poisson generator)

## exponentials

Q: Let $N$ be a Poisson process of rate $\lambda>0$ and $Y_t=N_t-\lambda t$. Using the Doléans-Dade formula $Z_t=\exp(Y_t-\tfrac12[Y]^c_t)\prod_{s\le t}(1+\Delta Y_s)e^{-\Delta Y_s}$ for the solution of $Z=1+\int Z_{-}dY$, what is $Z_t$?
- $Z_t=\exp(N_t-\lambda t)$, as $[Y]^c=0$ and the product over jumps equals one for a counting process
- $Z_t=2^{N_t}e^{-\lambda t}$, as $[Y]^c=0$ and each jump $\Delta Y=1$ contributes a factor $2e^{-1}$
- $Z_t=\exp(\tfrac12N_t-\lambda t)$, as $[Y]_t=N_t$ enters the exponent through $-\tfrac12[Y]_t$
- $Z_t=2^{N_t}e^{-2\lambda t}$, as $[Y]^c=0$ and each jump $\Delta Y=1$ contributes a factor $2e^{-1}$
<!-- YW5zOjE= -->
> $Y$ has no continuous martingale part, so $[Y]^c=0$; each jump contributes $(1+1)e^{-1}$, and $e^{Y_t}\cdot2^{N_t}e^{-N_t}=2^{N_t}e^{-\lambda t}$. Check: $\mathbb E2^{N_t}=e^{\lambda t}$, so $\mathbb EZ_t=1$. The continuous-case formula $e^{Y-\frac12[Y]}$ uses the full bracket, which includes the jumps and is the pitfall "$[Y]^c$ plus jump sums"; $e^{-2\lambda t}$ breaks the mean-one check.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Doléans-Dade exponential), Self-check question 6, Common pitfalls; Applebaum (AP) 5.1 "Stochastic exponentials"

Q: Let $X$ be a Lévy process with triplet $(b,\sigma^2,\nu)$ (truncation $\mathbf 1_{\{|y|<1\}}$), $\theta\in\mathbb R$ with $\kappa(\theta)=\log\mathbb Ee^{\theta X_1}<\infty$, and $\mathbb Q$ the Esscher transform $\frac{d\mathbb Q}{d\mathbb P}\big|_{\mathcal F_t}=e^{\theta X_t-t\kappa(\theta)}$. Computing $\mathbb E_{\mathbb Q}e^{iuX_t}=\mathbb E_{\mathbb P}e^{(iu+\theta)X_t}e^{-t\kappa(\theta)}$, which $\mathbb Q$-triplet results?
- $\bigl(b+\theta\sigma^2+\int_{|y|<1}y(e^{\theta y}-1)\nu(dy),\ \sigma^2,\ e^{\theta y}\nu(dy)\bigr)$
- $\bigl(b+\theta\sigma^2,\ \sigma^2,\ e^{\theta y}\nu(dy)\bigr)$, the Gaussian shift being the only change of drift
- $\bigl(b+\theta\sigma^2+\int_{|y|<1}y(e^{-\theta y}-1)\nu(dy),\ \sigma^2,\ e^{-\theta y}\nu(dy)\bigr)$
- $\bigl(b+\theta\sigma^2+\int_{|y|<1}y(e^{\theta y}-1)\nu(dy),\ e^{\theta}\sigma^2,\ e^{\theta y}\nu(dy)\bigr)$
<!-- YW5zOjA= -->
> $\psi_{\mathbb Q}(u)=\psi(u-i\theta)-\psi(-i\theta)$. The Gaussian part gives drift $\theta\sigma^2$ and keeps $\sigma^2$; the jump part gives $\int(e^{iuy}-1)e^{\theta y}\nu-iu\int_{|y|<1}y\nu$, and rewriting with the truncation for $\nu_\theta=e^{\theta y}\nu$ adds $\int_{|y|<1}y(e^{\theta y}-1)\nu$ to the drift. Forgetting that term is the truncation pitfall; $\sigma^2$ cannot change, since two different Gaussian coefficients give singular laws.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Change of measure: Esscher transform), Common pitfalls; Applebaum (AP) 5.2 "Exponential martingales"

Q: Let $\mathbb P_1,\mathbb P_2$ be laws of Lévy processes $X$ on path space with triplets $(b_1,\sigma_1^2,\nu_1)$ and $(b_2,\sigma_2^2,\nu_2)$, $\sigma_1\ne\sigma_2$, and fix $t>0$. Let $[X]_t$ be the limit in probability of $\sum_k(X_{t_{k+1}}-X_{t_k})^2$ along refining partitions of $[0,t]$, which equals $\sigma^2t+\sum_{s\le t}(\Delta X_s)^2$. Which argument shows $\mathbb P_1\perp\mathbb P_2$ on $\mathcal F_t$?
- The event $\{[X]_t=\sigma_1^2t\}$ has probability $1$ under $\mathbb P_1$ and $0$ under $\mathbb P_2$, since $[X]_t$ is a pathwise limit
- No Esscher density $e^{\theta X_t-t\kappa(\theta)}$ changes $\sigma$, so the laws are singular on $\mathcal F_\infty$ only, equivalent on each $\mathcal F_t$
- The event $\{[X]_t-\sum_{s\le t}(\Delta X_s)^2=\sigma_1^2t\}$ has probability $1$ under $\mathbb P_1$ and $0$ under $\mathbb P_2$, as both terms are pathwise
- The event $\{\langle X\rangle_t=(\sigma_1^2+\int y^2\nu_1)t\}$ has probability $1$ under $\mathbb P_1$ and $0$ under $\mathbb P_2$, as both terms are pathwise
<!-- YW5zOjI= -->
> Both $[X]_t$ (a limit of sums of squared increments, taken along a subsequence a.s.) and the jump sum are functionals of the path, so $\sigma^2t$ is read off every path: the event separates the two laws on $\mathcal F_t$. $[X]_t=\sigma_1^2t$ fails whenever there are jumps; $\langle X\rangle$ is a predictable compensator, deterministic here and defined relative to a measure, so it is not a pathwise statistic. Singularity holds on every $\mathcal F_t$, not just at infinity.
> Ref: rules/14_levy-processes-jump-sdes.md, Key concepts (Change of measure: different $\sigma$), Self-check question 7, Common pitfalls ($\langle\cdot\rangle$ vs $[\cdot]$); Applebaum (AP) 5.2
