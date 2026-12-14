# Verified facts from the documentation build (2026-12-12)

- **BGK constant.** $\beta=-\zeta(1/2)/\sqrt{2\pi}=0.582597$ (mpmath). Source: Broadie, Glasserman, Kou, "A continuity
  correction for discrete barrier options", *Mathematical Finance* 7(4), 325–349 (1997); RePEc
  <https://ideas.repec.org/a/bla/mathfi/v7y1997i4p325-349.html> (web search). **Not in Glasserman's book** (PyMuPDF text
  search of the whole PDF: no "0.5826", no BGK reference near barriers); GL 6.4 = Brownian-bridge interpolation only.
  Check run (a = 1, T = 1, 10⁶ paths): n = 8 discrete 0.2348 / shifted 0.2278 / continuous 0.3173; n = 64: 0.2841 / 0.2833.
- **Inverse Bessel(3).** $\mathbb E_x[1/|B_t|]=(2\Phi(|x|/\sqrt t)-1)/|x|$, derived via Newton's theorem (rule 06);
  MC at |x| = 1, 10⁶ draws, t ∈ {0.5, 1, 2, 5} within 3 SE.
- **Beneš density** $\mathcal E(\int W dW)_T$: $\mathbb E Z_T^2$ infinite for $T\ge\operatorname{atanh}(1/\sqrt2)/\sqrt2\approx0.623$ → Lab 09 uses T = 0.5.
- **FK closed form** $V=x^2/2$, $g\equiv1$: $(\cosh t)^{-1/2}e^{-x^2\tanh t/2}$ (checked against the PDE).
- **Milstein strong order** (GBM, 2×10⁴ paths): fit 0.94 over n = 2³…2⁸, 0.98 over 2⁵…2¹⁰ → Lab 10 fits m = 5…11.
- **KS numbering checked in the PDF:** Thm. 1.3.22 (optional sampling), Thm. 1.4.10 (Doob–Meyer), Thm. 1.5.8 (QV),
  Prop. 1.5.23 (completeness of $\mathcal M_2$), Cor. 3.5.16 (Beneš); subsection letters from the PDF outline
  (e.g. 3.3.D "Martingale moment inequalities", 3.4.B time-changed BM, 5.3.D Yamada–Watanabe, 5.5.C Feller's test).
- **Applebaum 1st ed. contents** (PDF pp. 7–8): 1.2 Infinite divisibility, 1.3 Lévy processes (1.3.2 Subordinators),
  2.3 PRMs, 2.4 Lévy–Itô, 2.5 interlacing, 2.6 semimartingales, 3.3 generators, 4.4 Itô's formula, 5.1 stochastic
  exponentials, 5.2 exponential martingales, 5.3 martingale representation, 6.2 SDE existence/uniqueness.
- The code snippet in every `rules/01`–`16` file was executed (reduced sizes); the FTAP LP passed 300 random markets.
