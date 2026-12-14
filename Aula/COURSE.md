# Advanced Stochastic Calculus (measure-theoretic): course page

Self-study course, built 2026-12-12 from the syllabus research in `.agent/notes/syllabus-research.md` (every course
fact below was checked there against a fetched page or PDF; "search only" and "unverified" marks are kept). Unit ×
book map and missing books: `rules/99_course_program.md`. Per-unit plan: `Map/class-plan.md`.

- **Level and scope:** PhD-level stochastic calculus in the general setting — conditional expectation and
  martingales in discrete and continuous time, Doob–Meyer, constructions and path properties of Brownian motion,
  local martingales and quadratic variation, stochastic integration for continuous semimartingales, Itô/Lévy/DDS/BDG,
  martingale representation and Girsanov, strong and weak SDE solutions, Markov processes and the martingale problem,
  PDE connections, local time, Lévy processes and jump SDEs, a frontier menu (Malliavin, rough paths, fBm,
  G-expectation), and the fundamental theorems of asset pricing.
- **Sequel to** `../stochastic-calculus-quant` (Shreve II level). Nothing is priced here; finance appears only in Unit 16.
- **Per unit:** deck `Aula/class-NN/class-NN-<slug>.pdf`, rule file `rules/NN_<slug>.md` (theorems with hypotheses,
  proof ideas, pitfalls, Python patterns, self-check), the proofs to write out in full (listed in the rule file),
  and a Python lab `Labs/lab-NN-<slug>/README.md` with a pass/fail numeric target.

## Model courses

### Content anchor: Ioannis Karatzas, Columbia (Mathematics & Statistics)

Teaching page: <https://www.math.columbia.edu/~ik/> (verified).

| Course | Term, instructor | Source | What it gives this course |
|---|---|---|---|
| Math G4153 / Stat G6106 Probability & Random Processes II | document dated Spring 2004 (the page labels it "Spring 2008"), I. Karatzas | <https://www.math.columbia.edu/~ik/G4153.rtf> | 28-lecture schedule: conditional expectation (L1); martingales, optional sampling (L6–L13); FTAP (L8); Markov/strong Markov (L16); continuous-time martingales, Doob–Meyer, brackets (L17–L19); local martingales, QV, Burkholder–Gundy, time-changed BM (L21); stochastic integration (L22); exponential martingales, Lévy (L23); Girsanov (L24); Kunita–Watanabe, representation, local time (L25); LIL, reflection (L26); Dirichlet problem (L27); Feynman–Kac, arcsine law (L28). Texts: Williams, Chung, Karatzas–Shreve |
| Math/Stat G7260 Topics in Stochastic Analysis | Fall 2007, I. Karatzas | <https://www.math.columbia.edu/~ik/G7260.pdf> | Advanced topic order: Doob–Meyer, semimartingale integration, Girsanov, representation, Clark–Ocone, local time, Ray–Knight, Bessel, SDEs, martingale problem, finance, Lévy processes (special topic). Texts: Karatzas–Shreve, Rogers–Williams II, Revuz–Yor |
| Math/Stat G8263 Stochastic Differential Equations and Applications | Fall 2003, I. Karatzas | <https://www.math.columbia.edu/~ik/G8263.rtf> | Same spine as G7260; text Karatzas–Shreve |
| Stat W6505 Stochastic Methods in Finance | Spring 2001, I. Karatzas | <https://www.math.columbia.edu/~ik/W6505.html> | 14-week schedule; weeks 1–4 discrete arbitrage and completeness (Unit 16) |
| MATH GU4156 Advanced Probability Theory | Spring 2025, I. Karatzas | <https://doc.sis.columbia.edu/subj/MATH/W4156-20251-001/> | Catalog only: confirms the material is still taught |
| STAT GR6302 Probability Theory II | Spring 2024, Marcel Nutz | <http://doc.sis.columbia.edu/subj/STAT/G6302-20241-001/> | Catalog only (the Spring 2026 section was removed) |

There is no current public week-by-week Columbia syllabus; G4153 (2004) is the most detailed schedule.

### Pacing spine and comparators

| Course | Term, instructor | Source | Used for |
|---|---|---|---|
| CMU 21-880 Stochastic Calculus (PhD) | Fall 2013, Gautam Iyer | [schedule PDF](https://www.math.cmu.edu/~gautam/teaching/2013-14/880-scalc/pdfs/schedule.pdf) | **Pacing spine:** 24 dated lectures on Karatzas–Shreve (L1–L5 martingales and QV; L6–L7 BM constructions; L8–L13 integral, Itô, Lévy, Stratonovich, representation; L14–L16 Markov, reflection, LIL; L17–L18 Girsanov; L19–L20 SDEs; L21–L24 diffusions, Feynman–Kac, Dirichlet–Poisson) |
| CMU 21-880 Stochastic Calculus | Fall 2017, Xi Geng | [course plan](https://www.math.cmu.edu/~xig/Files/Teaching/Stochastic%20Calculus%20(Fall%202017)/Course_Plan.pdf) | Doob–Meyer, Skorokhod embedding, BDG, DDS, local times, Yamada–Watanabe, comparison, Bessel; six problem sets |
| Princeton MAT 486 Random Processes | Fall 2019, Allan Sly | <https://web.math.princeton.edu/~asly/MAT486/MAT486.html> | 22 dated lectures; Azuma (Unit 02), Donsker (04), local times and Tanaka (13, "KS 3.7"), strong/weak solutions (10), Dirichlet problem (12). Its "KS" is ambiguous between Koralov–Sinai and Karatzas–Shreve |
| MIT 18.676 Stochastic Calculus | Spring 2022, Nike Sun | <https://math.mit.edu/~nsun/s22-18676.html> | Main texts Le Gall (2016) and Kallenberg; schedule and psets on Canvas (not public) |
| Georgia Tech MATH 7244 | Fall 2026, Christian Houdré | [syllabus PDF](https://syllabus.gatech.edu/sites/default/files/2026-04/Fall_2026_MATH_7244A_HOU.pdf) | Current-term syllabus; required text Le Gall; grading 20% assignments, 2 × 20% tests, 40% final |
| Stanford MATH 237 Stochastic Calculus | catalog ("Typically Offered: Not Available") | <https://bulletin.stanford.edu/course/math-237> | Topic list incl. local time for semimartingales (Unit 13) |
| Oxford C8.2 Stochastic Analysis and PDEs | 2020-21 to 2025-26, H. Oberhauser | <https://courses.maths.ox.ac.uk/course/view.php?id=6135> | Generators, Hille–Yosida, martingale problems, speed and scale (Units 11–12). **Search only** |
| NYU Courant MATH-GA 2902 Stochastic Calculus | 2019 page, J. Goodman | <https://math.nyu.edu/~goodman/teaching/StochCalc2019/details.html> | Lab ideas only (applied) |

Not found or not usable: Princeton ORF 527/551, Brown APMA 2640/2650, Cornell MATH 7740, Harvard, Yale, Penn, ETH
(no public syllabus); Cornell MATH 6720 and Cambridge Part III (search only). Details: syllabus research §1, §5.

**Text choice.** Le Gall as the modern primary text (MIT 18.676, Georgia Tech 7244); Karatzas–Shreve 2nd ed. as the
reference proof text (all Columbia and CMU courses). Both are on disk.

## Units

| # | Unit | Deck | Rules | Lab | Mirrors |
|---|---|---|---|---|---|
| 01 | Measure-theoretic probability, conditional expectation | `class-01/class-01-measure-conditional-expectation.pdf` | `rules/01_measure-conditional-expectation.md` | `Labs/lab-01-measure-conditional-expectation/` | G4153 L1; Geng §3.1 |
| 02 | Discrete-time martingales | `class-02/class-02-discrete-martingales.pdf` | `rules/02_discrete-martingales.md` | `Labs/lab-02-discrete-martingales/` | G4153 L6–L13; MAT 486 Sep 18 |
| 03 | Continuous-time martingales, Doob–Meyer | `class-03/class-03-continuous-time-martingales.pdf` | `rules/03_continuous-time-martingales.md` | `Labs/lab-03-continuous-time-martingales/` | Iyer L1–L5; G4153 L17–L19 |
| 04 | Gaussian processes, constructions of BM | `class-04/class-04-brownian-constructions.pdf` | `rules/04_brownian-constructions.md` | `Labs/lab-04-brownian-constructions/` | Iyer L6–L7; MAT 486 Sep 23–Oct 2 |
| 05 | Markov property, Brownian path properties | `class-05/class-05-brownian-path-properties.pdf` | `rules/05_brownian-path-properties.md` | `Labs/lab-05-brownian-path-properties/` | Iyer L14–L16; G4153 L26 |
| 06 | Local martingales, QV, continuous semimartingales | `class-06/class-06-semimartingales-quadratic-variation.pdf` | `rules/06_semimartingales-quadratic-variation.md` | `Labs/lab-06-semimartingales-quadratic-variation/` | Iyer L5; G4153 L19–L21 |
| 07 | Stochastic integration | `class-07/class-07-stochastic-integration.pdf` | `rules/07_stochastic-integration.md` | `Labs/lab-07-stochastic-integration/` | Iyer L8–L10, L12; G4153 L22 |
| 08 | Itô's formula, Lévy, DDS, BDG | `class-08/class-08-ito-formula-levy-bdg.pdf` | `rules/08_ito-formula-levy-bdg.md` | `Labs/lab-08-ito-formula-levy-bdg/` | G4153 L21, L23; Geng §3.5 |
| 09 | Martingale representation, Girsanov | `class-09/class-09-representation-girsanov.pdf` | `rules/09_representation-girsanov.md` | `Labs/lab-09-representation-girsanov/` | Iyer L12–L13, L17–L18; G4153 L24–L25 |
| 10 | SDEs: strong and weak solutions | `class-10/class-10-sde-strong-weak-solutions.pdf` | `rules/10_sde-strong-weak-solutions.md` | `Labs/lab-10-sde-strong-weak-solutions/` | Iyer L19–L20; Geng §3.6; MAT 486 Nov 4–13 |
| 11 | Markov processes, generators, martingale problem | `class-11/class-11-markov-generators-martingale-problem.pdf` | `rules/11_markov-generators-martingale-problem.md` | `Labs/lab-11-markov-generators-martingale-problem/` | Iyer L21–L22; GR6302; Oxford C8.2 |
| 12 | Dirichlet problem, Kolmogorov equations, Feynman–Kac | `class-12/class-12-pde-feynman-kac-kolmogorov.pdf` | `rules/12_pde-feynman-kac-kolmogorov.md` | `Labs/lab-12-pde-feynman-kac-kolmogorov/` | Iyer L23–L24; G4153 L27–L28 |
| 13 | Local time, Tanaka, reflected BM | `class-13/class-13-local-time-tanaka.pdf` | `rules/13_local-time-tanaka.md` | `Labs/lab-13-local-time-tanaka/` | MAT 486 Nov 11; Geng §3.5 |
| 14 | Lévy processes, Poisson random measures, jump SDEs | `class-14/class-14-levy-processes-jump-sdes.pdf` | `rules/14_levy-processes-jump-sdes.md` | `Labs/lab-14-levy-processes-jump-sdes/` | G7260 (topic only) |
| 15 | Frontiers: Malliavin, rough paths, fBm, G-expectation (pick two) | `class-15/class-15-frontiers-malliavin-rough-fbm-g.pdf` | `rules/15_frontiers-malliavin-rough-fbm-g.md` | `Labs/lab-15-frontiers-malliavin-rough-fbm-g/` | none verified |
| 16 | Arbitrage and the FTAP | `class-16/class-16-arbitrage-ftap.pdf` | `rules/16_arbitrage-ftap.md` | `Labs/lab-16-arbitrage-ftap/` | G4153 L8; W6505 |

Decks live under `Aula/`; the other paths are relative to the project root.

## Self-study cadence

**One unit per week, 16 weeks**, as in the model courses (Karatzas's G4153 ran 28 lectures in about 14 weeks; Iyer's
21-880 ran 24). At PhD level a week is heavy; plan **one and a half to two weeks** for Units 03, 06–08 and 10 (the
proof-dense core), and keep Unit 15 to two half-units. Each unit follows the same loop:

1. **Read** the primary sections in the rule file's header (Le Gall or Karatzas–Shreve), then one supporting text.
2. **Deck + rule file**: the deck, then the rule file's key concepts and pitfalls.
3. **Prove**: write out in full the proofs listed under "Proofs to write out" without the book, then compare.
4. **Exercises**: KS problems (KS has "Solutions to Selected Problems" sections), Schilling–Partzsch with its solution
   manual, Chin–Nel–Ólafsson (solved); `/exercise-plan` for a weighted list; `/exam-gen` for a mock in the style of
   `rules/00_estilo_avaliacao.md` (graduate level by default).
5. **Lab**: the Python notebook; the unit is done when every row of the lab's "Measurable target" table passes.
6. **Self-check questions** at the end of the rule file, without notes.

| Weeks | Units | Milestone |
|---|---|---|
| 1–3 | 01–03 | conditional expectation both ways; Doob's inequalities; Doob–Meyer written out |
| 4–6 | 04–06 | Kolmogorov–Čentsov; strong Markov and reflection; existence of $\langle M\rangle$; inverse Bessel(3) derived |
| 7–9 | 07–09 | the integral by isometry; Itô, Lévy, BDG; Girsanov and representation. **Mid-course mock exam** (Units 01–09) |
| 10–12 | 10–12 | Itô existence/uniqueness, Yamada–Watanabe; martingale problem; Feynman–Kac and the Dirichlet problem |
| 13–14 | 13–14 | Tanaka and Lévy's theorem for local time; Lévy–Itô decomposition |
| 15–16 | 15–16 | two frontier half-units; FTAP. **Final mock exam** (all units) |

Self-assessment follows the Georgia Tech MATH 7244 weights (the only verified current grading scheme for this
material): labs and written proofs as assignments 20%, the mid-course mock 40% (in place of two tests), the final mock 40%.
