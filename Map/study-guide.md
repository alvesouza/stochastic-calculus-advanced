---
tags: [map, cross-reference]
date: 2026-12-12
---
# Study Guide

How to work through the 16 units with the project's commands. Order and cadence: [[Aula/COURSE]] (one unit per week,
up to two for the proof-dense core). Per-unit readings: [[Map/class-plan]]; book → unit index: [[Map/books-index]];
style of lists and mock exams: [[rules/00_estilo_avaliacao]] (graduate level by default).

## The loop for every unit

| Step | What | Command |
|---|---|---|
| 1. Before | Read the primary sections in the rule file header (Le Gall or Karatzas–Shreve); skim the deck | `/summarize rules/NN_<slug>.md` for a one-page preview |
| 2. Deck | Work through `Aula/class-NN/class-NN-<slug>.pdf` with the rule file open | `/notes NN` for dense linked notes; `/explainer <topic>` for one hard idea (Lévy–Ciesielski, Doob–Meyer, Tanaka) |
| 3. Prove | Write out the rule file's "Proofs to write out" closed-book, then compare with the book | `/solution <file>` to check a written proof step by step |
| 4. Exercises | KS problems ("Solutions to Selected Problems" sections), SP with SPS, CON (solved), RE with RES (scan) | `/exercise-plan <topics>` (real exercises, full statements); `/list-exercises Livros/...` |
| 5. Self-test | Quiz, then a proof-based list | `/quiz-gen rules/NN_<slug>.md` → `quiz.html`; `/quiz-analyze`; `/exam-gen <topics>` + `/exam-grade` |
| 6. Lab | Notebook in the lab dir; every number with its standard error | `/lab-init lab-NN-<slug>`, `/lab lab-NN-<slug>` |
| 7. Close | Every row of the lab's target table passes; answer the self-check questions without notes | — |
| Audio / video | Revision away from the desk | `/speechify rules/NN_<slug>.md`; `/notebooklm Aula/` (Settings → Output language = English first) |
| New material | A paper or free text for `Leituras/` (DS 1997 summary, Hairer's Malliavin notes, BGK 1997) | `/intake <file>` |

Topics with thin exercise coverage in the on-disk books (G-expectation beyond PE's exercises, rough-path numerics,
Lévy-process simulation): the commands ask before writing original exercises, and mark them as original.

## Unit by unit

### Units 01–03: measure theory and martingales
- **Focus:** conditional expectation as projection and as a density; UI is the hinge of every limit theorem;
  discrete theorems lift to continuous time through dyadic approximation of stopping times and right-continuity;
  Doob–Meyer turns "submartingale" into "martingale + predictable increasing".
- **Exercises:** RE Ch. 10 (RES); SMIM problems; KS 1.6.
- **Labs:** [[Labs/lab-01-measure-conditional-expectation/README|01]], [[Labs/lab-02-discrete-martingales/README|02]],
  [[Labs/lab-03-continuous-time-martingales/README|03]].
- **Connections:** the compensator of Unit 03 is the $\langle M\rangle$ of Unit 06; $\langle M\rangle\ne[M]$ returns in Unit 14.

### Units 04–05: Brownian motion
- **Focus:** existence (consistency + continuity), three constructions, weak convergence; the strong Markov
  property and reflection; why paths are $\tfrac12^-$-Hölder and nowhere differentiable.
- **Exercises:** KS 2.10; SP with SPS; Mörters–Peres (free).
- **Labs:** [[Labs/lab-04-brownian-constructions/README|04]], [[Labs/lab-05-brownian-path-properties/README|05]].
- **Connections:** passage times → Girsanov (09) and subordinators (14); $p$-variation → rough paths (15b).

### Units 06–09: the stochastic calculus core
- **Focus:** localisation; existence of $\langle M\rangle$; the integral as an isometry characterised by brackets;
  Itô from the product rule; BDG; Girsanov and when $\mathcal E(L)$ is a martingale; representation.
- **Exercises:** LG Ch. 4–5 exercises; KS 3.8; CON Ch. 4.
- **Labs:** [[Labs/lab-06-semimartingales-quadratic-variation/README|06]], [[Labs/lab-07-stochastic-integration/README|07]],
  [[Labs/lab-08-ito-formula-levy-bdg/README|08]], [[Labs/lab-09-representation-girsanov/README|09]].
- **Running example:** the inverse Bessel(3) process $1/|B|$ — strict local martingale (06), non-martingale density
  (09), bubble (16). Mid-course mock exam after Unit 09.

### Units 10–12: SDEs, Markov processes, PDEs
- **Focus:** strong vs weak, pathwise vs in law (Tanaka, Yamada–Watanabe); generators and the martingale problem;
  Feynman–Kac as a uniqueness theorem; regular boundary points.
- **Exercises:** KS 4.5, 5.9 and the "Supplementary exercises" subsections.
- **Labs:** [[Labs/lab-10-sde-strong-weak-solutions/README|10]], [[Labs/lab-11-markov-generators-martingale-problem/README|11]],
  [[Labs/lab-12-pde-feynman-kac-kolmogorov/README|12]].

### Units 13–14: local time and jumps
- **Focus:** Itô's formula for $|x|$ produces local time; occupation density; Skorokhod reflection; Lévy–Itô
  decomposition and Itô's formula with jumps (predictable integrands, $[\cdot]$ vs $\langle\cdot\rangle$).
- **Exercises:** LG Ch. 9; AP; CON Ch. 5.
- **Labs:** [[Labs/lab-13-local-time-tanaka/README|13]], [[Labs/lab-14-levy-processes-jump-sdes/README|14]].

### Units 15–16: frontiers and arbitrage
- **Focus:** pick two frontiers; for each, what replaces Itô's isometry. FTAP: separation in finite dimensions,
  admissibility in continuous time, NFLVR.
- **Labs:** [[Labs/lab-15-frontiers-malliavin-rough-fbm-g/README|15]], [[Labs/lab-16-arbitrage-ftap/README|16]];
  then the final mock exam with `/exam-gen` (all units).
