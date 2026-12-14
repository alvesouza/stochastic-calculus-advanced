---
tags: [map, plan]
date: 2026-12-12
status: self-study
---
# Class Plan: 16 units

Built from the syllabus research ([[.agent/notes/syllabus-research]]) and loaded into [[Aula/COURSE]]. Unit × book
map and missing books: [[rules/99_course_program]]. Books: [[Livros/BOOKS]]. Abbreviations: LG Le Gall, KS
Karatzas–Shreve 2nd ed., SMIM Schilling (measure theory), RE Resnick (RES solutions), AP Applebaum 1st ed., BHOZ
Biagini–Hu–Øksendal–Zhang, FH Friz–Hairer 1st ed., FV Friz–Victoir, PE Peng, OK Øksendal, ST Steele, KL Klebaner,
AR Arguin, CI Çinlar, SP Schilling–Partzsch (SPS solutions), KU Kunita (scan), KP Kloeden–Platen, GL Glasserman,
CON Chin–Nel–Ólafsson. Model courses: G4153/G7260/G8263/W6505 (Karatzas, Columbia), Iyer/Geng (CMU 21-880),
MAT 486 (Princeton). **Code:** Python labs.

## Overview

| Unit | Title | Rules | Deck | Lab | Model course |
|---|---|---|---|---|---|
| 01 | Measure-theoretic probability, conditional expectation | [[rules/01_measure-conditional-expectation\|01]] | [[Aula/class-01/class-01-measure-conditional-expectation.pdf\|deck]] | [[Labs/lab-01-measure-conditional-expectation/README\|lab]] | G4153 L1 |
| 02 | Discrete-time martingales | [[rules/02_discrete-martingales\|02]] | [[Aula/class-02/class-02-discrete-martingales.pdf\|deck]] | [[Labs/lab-02-discrete-martingales/README\|lab]] | G4153 L6–L13 |
| 03 | Continuous-time martingales, Doob–Meyer | [[rules/03_continuous-time-martingales\|03]] | [[Aula/class-03/class-03-continuous-time-martingales.pdf\|deck]] | [[Labs/lab-03-continuous-time-martingales/README\|lab]] | Iyer L1–L5 |
| 04 | Gaussian processes, constructions of BM | [[rules/04_brownian-constructions\|04]] | [[Aula/class-04/class-04-brownian-constructions.pdf\|deck]] | [[Labs/lab-04-brownian-constructions/README\|lab]] | Iyer L6–L7 |
| 05 | Markov property, Brownian path properties | [[rules/05_brownian-path-properties\|05]] | [[Aula/class-05/class-05-brownian-path-properties.pdf\|deck]] | [[Labs/lab-05-brownian-path-properties/README\|lab]] | Iyer L14–L16 |
| 06 | Local martingales, QV, semimartingales | [[rules/06_semimartingales-quadratic-variation\|06]] | [[Aula/class-06/class-06-semimartingales-quadratic-variation.pdf\|deck]] | [[Labs/lab-06-semimartingales-quadratic-variation/README\|lab]] | Iyer L5; G4153 L19–L21 |
| 07 | Stochastic integration | [[rules/07_stochastic-integration\|07]] | [[Aula/class-07/class-07-stochastic-integration.pdf\|deck]] | [[Labs/lab-07-stochastic-integration/README\|lab]] | Iyer L8–L10, L12 |
| 08 | Itô's formula, Lévy, DDS, BDG | [[rules/08_ito-formula-levy-bdg\|08]] | [[Aula/class-08/class-08-ito-formula-levy-bdg.pdf\|deck]] | [[Labs/lab-08-ito-formula-levy-bdg/README\|lab]] | G4153 L21, L23 |
| 09 | Martingale representation, Girsanov | [[rules/09_representation-girsanov\|09]] | [[Aula/class-09/class-09-representation-girsanov.pdf\|deck]] | [[Labs/lab-09-representation-girsanov/README\|lab]] | Iyer L12–L13, L17–L18 |
| 10 | SDEs: strong and weak solutions | [[rules/10_sde-strong-weak-solutions\|10]] | [[Aula/class-10/class-10-sde-strong-weak-solutions.pdf\|deck]] | [[Labs/lab-10-sde-strong-weak-solutions/README\|lab]] | Iyer L19–L20 |
| 11 | Markov processes, generators, martingale problem | [[rules/11_markov-generators-martingale-problem\|11]] | [[Aula/class-11/class-11-markov-generators-martingale-problem.pdf\|deck]] | [[Labs/lab-11-markov-generators-martingale-problem/README\|lab]] | Iyer L21–L22 |
| 12 | Dirichlet problem, Kolmogorov, Feynman–Kac | [[rules/12_pde-feynman-kac-kolmogorov\|12]] | [[Aula/class-12/class-12-pde-feynman-kac-kolmogorov.pdf\|deck]] | [[Labs/lab-12-pde-feynman-kac-kolmogorov/README\|lab]] | Iyer L23–L24; G4153 L27–L28 |
| 13 | Local time, Tanaka, reflected BM | [[rules/13_local-time-tanaka\|13]] | [[Aula/class-13/class-13-local-time-tanaka.pdf\|deck]] | [[Labs/lab-13-local-time-tanaka/README\|lab]] | MAT 486 Nov 11 |
| 14 | Lévy processes, PRMs, jump SDEs | [[rules/14_levy-processes-jump-sdes\|14]] | [[Aula/class-14/class-14-levy-processes-jump-sdes.pdf\|deck]] | [[Labs/lab-14-levy-processes-jump-sdes/README\|lab]] | G7260 (topic) |
| 15 | Frontiers (pick two of four) | [[rules/15_frontiers-malliavin-rough-fbm-g\|15]] | [[Aula/class-15/class-15-frontiers-malliavin-rough-fbm-g.pdf\|deck]] | [[Labs/lab-15-frontiers-malliavin-rough-fbm-g/README\|lab]] | none verified |
| 16 | Arbitrage and the FTAP | [[rules/16_arbitrage-ftap\|16]] | [[Aula/class-16/class-16-arbitrage-ftap.pdf\|deck]] | [[Labs/lab-16-arbitrage-ftap/README\|lab]] | G4153 L8; W6505 |

Weighting (from the model courses): the continuous-time core (Units 03, 06–10) carries most lectures in G4153 and
21-880; Units 14–15 have no verified Ivy lecture and are book-driven. Running examples that cross units: the
**inverse Bessel(3) process** $1/|B|$ (06 → 09 → 16), **Tanaka's equation** (10 ↔ 13), **CIR** (10 → 11),
**hitting times** (05 → 09 → 14).

---

## Unit 01: Measure-theoretic probability, conditional expectation
- **Goals:** π–λ, Carathéodory; convergence theorems; UI and Vitali; Fubini; Radon–Nikodým; $\mathbb E[X\mid\mathcal G]$ by RN and by $L^2$ projection; regular conditional laws; Kolmogorov extension.
- **Read:** SMIM Ch. 3–14, 20, 22, 27; RE Ch. 1–6, 10.1–10.3; CI I, II, IV; LG App. A1.
- **Prove:** existence/uniqueness of $\mathbb E[X\mid\mathcal G]$ (both routes); conditional DCT and Jensen; Vitali.
- **Practice:** RE end-of-chapter exercises (RES, scan); SMIM problems.
- **Lab:** dyadic conditional expectation by quadrature; orthogonality; density check.

## Unit 02: Discrete-time martingales
- **Goals:** stopping times, martingale transforms, Doob decomposition, optional stopping, upcrossings, convergence, Doob inequalities, UI closure, backward martingales, Azuma, Burkholder (statement).
- **Read:** RE 10.4–10.15; CI V.1–V.4; SMIM 23–25; LG App. A2; ST 2, 4.1–4.3; KL 7.1–7.4.
- **Prove:** upcrossing inequality and convergence; Doob $L^p$; optional stopping for UI martingales.
- **Practice:** RE 10.17 exercises (RES).
- **Lab:** Pólya urn; Doob $L^2$; doubling strategy; Azuma bound.

## Unit 03: Continuous-time martingales, Doob–Meyer
- **Goals:** usual conditions; progressive measurability; stopping/optional times; càdlàg modifications; optional sampling; class D; Doob–Meyer; compensators; $\mathcal M_2^c$.
- **Read:** KS 1.1–1.5; LG 3.1–3.4; CI V.5, V.7; KL 7, 8.2–8.3, 8.9; SP Ch. 5.
- **Prove:** optional sampling (KS Thm. 1.3.22) via the discrete case; Doob–Meyer (KS Thm. 1.4.10).
- **Practice:** KS 1.6 "Solutions to Selected Problems".
- **Lab:** Poisson compensators, $\langle M\rangle=\Lambda$ vs $[M]=N$.

## Unit 04: Gaussian processes, constructions of BM
- **Goals:** Gaussian spaces, white noise; Kolmogorov–Čentsov; Lévy–Ciesielski; Wiener measure; tightness; Donsker.
- **Read:** LG 1.1–1.4, 2.1–2.2; KS 2.1–2.4; SP 2–4, 20; ST 3, 5.4; Mörters–Peres 1.1–1.2 (free).
- **Prove:** Kolmogorov–Čentsov; uniform convergence of the Schauder series; tightness criterion on $C[0,1]$.
- **Practice:** KS 2.10; SP with SPS; LG Ch. 1–2 exercises.
- **Lab:** Lévy–Ciesielski covariance and level gaps; exact Donsker rate.

## Unit 05: Markov property, Brownian path properties
- **Goals:** (strong) Markov; Blumenthal; reflection; passage times; zero set; nowhere differentiability; QV vs 2-variation; LIL; modulus.
- **Read:** KS 2.5–2.9; LG 2.3–2.4; SP 6, 9–11; ST 5; KL 3.3–3.10; GL 6.4; Mörters–Peres Ch. 1–2.
- **Prove:** strong Markov; Paley–Wiener–Zygmund; a.s. dyadic QV.
- **Practice:** KS 2.10; SPS.
- **Lab:** dyadic QV variance; discrete vs continuous barrier with the BGK shift (cited: Broadie–Glasserman–Kou 1997).

## Unit 06: Local martingales, QV, continuous semimartingales
- **Goals:** FV integrals; localisation; FV local martingale is constant; $\langle M\rangle$; Kunita–Watanabe; $\mathbb H^2$; semimartingale decomposition; strict local martingales.
- **Read:** LG 4.1–4.5; KS 1.5; KU 2.1–2.2 (scan); KL 7.5–7.6, 8.1, 8.5; ST 7.4.
- **Prove:** FV ∩ local martingale ⇒ constant; existence/uniqueness of $\langle M\rangle$; Kunita–Watanabe.
- **Practice:** LG Ch. 4 exercises.
- **Lab:** inverse Bessel(3): derived closed form for $\mathbb E_x[1/|B_t|]$; bracket $\int X^4ds$.

## Unit 07: Stochastic integration
- **Goals:** elementary integrands; isometry; $L^2(M)$; localisation; bracket characterisation; stochastic DCT; Riemann sums; Stratonovich.
- **Read:** LG 5.1; KS 3.2; SP 14–15; ST 6–7; OK 3.1–3.3; KU 2.3 (scan); FH 5.1–5.2.
- **Prove:** isometry and extension; characterisation; stochastic DCT.
- **Practice:** KS 3.8; LG Ch. 5 exercises.
- **Lab:** left/mid/right sums; stopped isometry.

## Unit 08: Itô's formula, Lévy, DDS, BDG
- **Goals:** multidimensional Itô; $\mathcal E(M)$; Lévy; DDS and Knight; BDG all $p>0$; Bessel processes.
- **Read:** LG 5.2–5.3; KS 3.3 (3.3.D "Martingale moment inequalities"), 3.4.A–C; ST 8, 12.4–12.5; KL 8.6; AR 5.4, 6.2–6.3; SP 16–17.
- **Prove:** Itô; Lévy; BDG.
- **Practice:** KS 3.3.E "Supplementary exercises"; KS 3.8.
- **Lab:** BDG ratios; DDS time change; pathwise Itô residual.

## Unit 09: Martingale representation, Girsanov
- **Goals:** representation; Clark–Ocone (statement); Girsanov; Novikov, Kazamaki, Beneš (KS Cor. 3.5.16); strict-local-martingale densities; Cameron–Martin; BM with drift; weak existence.
- **Read:** LG 5.4–5.6; KS 3.4.D–E, 3.5; ST 12–13; OK 4.3, 8.6; AR 9; KL 10.1–10.4; AP 5.1–5.3; CON Ch. 4.
- **Prove:** Girsanov; Novikov ⇒ UI; representation.
- **Practice:** CON Ch. 4 (solved); KS 3.8.
- **Lab:** exact importance sampling via inverse-Gaussian hitting times; Beneš density at $T=0.5$ (variance blows up past $T\approx0.623$); $W_T^3$ representation.

## Unit 10: SDEs: strong and weak solutions
- **Goals:** Itô theory; weak solutions; Tanaka; Yamada–Watanabe; comparison; Feller's test; linear SDEs; Euler/Milstein orders.
- **Read:** KS 5.1–5.3, 5.5–5.6; LG 8.1–8.2, 8.4; OK 5.1–5.3; KL 5.4, 5.7, 6.6; KU 3.4, Ch. 4 (scan); KP 9.6–9.7, 10.2–10.3, 14.1; GL 3.4.
- **Prove:** Itô existence/uniqueness; Yamada–Watanabe for Hölder-½; no strong solution for Tanaka.
- **Practice:** KS 5.9; KS 5.2.E, 5.5.D, 5.6.D "Supplementary exercises".
- **Lab:** strong/weak orders; CIR exact vs Euler; comparison; Tanaka.

## Unit 11: Markov processes, generators, martingale problem
- **Goals:** semigroups, Feller, generator, resolvent, Hille–Yosida; Dynkin; martingale problem ⇔ weak solutions; well-posedness ⇒ strong Markov; scale and speed.
- **Read:** LG Ch. 6, 8.3; KS 5.4; OK 7.1–7.5, 8.3–8.5; CI IX.1–IX.2; AP 3.1–3.3; SP 6–7, 19; KL 6.1–6.9.
- **Prove:** Dynkin; KS 5.4.B equivalence; Feller ⇒ càdlàg and strong Markov.
- **Practice:** KS 5.4.F "Supplementary exercises"; LG Ch. 6 exercises.
- **Lab:** generator by quadrature (OU, CIR); speed-measure stationary law; scale-function exit probability.

## Unit 12: Dirichlet problem, Kolmogorov equations, Feynman–Kac
- **Goals:** heat equation, Tychonoff; harmonic functions; Dirichlet problem and regular points; Poisson kernel; Kolmogorov equations; Feynman–Kac; arcsine law; recurrence.
- **Read:** KS 4.1–4.4, 5.7; LG Ch. 7; OK 8.1–8.2, 9.1–9.3; SP 8; ST 11, 15; AR 6.4, 8.3–8.4; KL 5.8, 6.2.
- **Prove:** Feynman–Kac under polynomial growth; Dirichlet problem with the cone condition.
- **Practice:** KS 4.5; KS 4.2.E "Supplementary exercises".
- **Lab:** walk-on-spheres; Crank–Nicolson vs the $(\cosh t)^{-1/2}$ closed form; arcsine law.

## Unit 13: Local time, Tanaka, reflected BM
- **Goals:** Tanaka; occupation formula; continuity in $a$; Meyer–Tanaka; Skorokhod problem; Lévy's theorem; approximations; Engelbert–Schmidt, Ray–Knight (survey).
- **Read:** LG Ch. 9; KS 3.6–3.7, 6.2–6.4; AR 5.6; KL 8.7; CI VIII.5–VIII.6.
- **Prove:** Tanaka; occupation formula; Lévy's theorem via Skorokhod.
- **Practice:** LG Ch. 9 exercises; KS 3.8.
- **Lab:** three local-time estimators; $L\overset d=M$; occupation formula.

## Unit 14: Lévy processes, PRMs, jump SDEs
- **Goals:** Lévy–Khintchine; PRMs; Lévy–Itô; subordinators; stable/CGMY; generators; jump Itô formula; Doléans-Dade; Esscher; jump SDEs.
- **Read:** AP 1.2–1.4, 2.1–2.6, 4.1–4.4, 5.1–5.2, 6.2; CI VI–VII; KL 8.8–8.14, 9, 10.5; KS 6.2.B–C; CON Ch. 5.
- **Prove:** Lévy–Itô; jump Itô formula.
- **Practice:** CON Ch. 5 (solved); AP exercises.
- **Lab:** VG/NIG characteristic functions; Asmussen–Rosiński; jump-Euler weak order.

## Unit 15: Frontiers (pick two)
- **(a) Malliavin:** BHOZ App. A; Hairer notes (free); FH 11.3. **(b) Rough paths:** FH Ch. 1–5, 8–9 (2nd ed. free); FV. **(c) fBm:** BHOZ 1.1–1.9, 2.1, 5.1–5.3, 7.1–7.4, App. C; FH 10.3. **(d) G-expectation:** PE Ch. 1–3, 6, App. C.
- **Prove:** one result per chosen half (rule file list).
- **Lab:** the matching two of (a)–(d).

## Unit 16: Arbitrage and the FTAP
- **Goals:** Harrison–Pliska; DMW and Kreps–Yan (statements); admissibility; doubling arbitrage; NFLVR; second FTAP; bubbles; superreplication.
- **Read:** RE 10.16; ST 14; OK 12.1–12.3; KS 5.8; KL 11.1–11.3; AR 10.3, 10.6; DS 1997 summary (free).
- **Prove:** Harrison–Pliska; doubling arbitrage without admissibility.
- **Practice:** RE 10.17 "Exercises" (check which bear on 10.16); DS 1997 summary as reading.
- **Lab:** LP FTAP solver; doubling; inverse-Bessel bubble parity gap.
