# Course programme: Advanced Stochastic Calculus (measure-theoretic)

**Foundational classes** (deep narration, `/speechify` Step 4b): 01, 02, 03.

> Tier-2 file, loaded on demand. Source of truth: `.agent/notes/syllabus-research.md` (syllabus research,
> 2026-12-12; "verified" / "search only" marks kept below). Course page with model courses and cadence:
> `Aula/COURSE.md`; per-unit plan: `Map/class-plan.md`; books on disk: `Livros/BOOKS.md`.

## Identity

- **Self-study course, PhD level**, 16 units: measure-theoretic probability → martingales → Brownian motion →
  stochastic integration for continuous semimartingales → SDEs, Markov processes and PDEs → local time → Lévy processes
  → frontiers (Malliavin, rough paths, fBm, G-expectation) → the fundamental theorems of asset pricing.
- **Sequel to** `../stochastic-calculus-quant` (Shreve II level, applied). This course re-does the core with proofs in the
  local-martingale / semimartingale setting and adds what Shreve II omits. No pricing, no Greeks, no rates or FX;
  finance appears only as the arbitrage theorem (Unit 16).
- **Work per unit:** a deck, a rule file (theorems with hypotheses, proof ideas, pitfalls, Python patterns, self-check),
  a list of proofs to write out in full, and a Python lab with a **pass/fail numeric target** (`Labs/lab-NN-<slug>/README.md`).

## Model courses

| Role | Course | Term, instructor | Public material | Status |
|---|---|---|---|---|
| Content anchor | Columbia Math G4153 / Stat G6106 Probability & Random Processes II | document dated Spring 2004 (page labels it "Spring 2008"), I. Karatzas | <https://www.math.columbia.edu/~ik/G4153.rtf> (28-lecture schedule) | verified |
| Content anchor | Columbia Math/Stat G7260 Topics in Stochastic Analysis | Fall 2007, I. Karatzas | <https://www.math.columbia.edu/~ik/G7260.pdf> | verified |
| Content anchor | Columbia Math/Stat G8263 Stochastic Differential Equations and Applications | Fall 2003, I. Karatzas | <https://www.math.columbia.edu/~ik/G8263.rtf> | verified |
| Unit 16 | Columbia Stat W6505 Stochastic Methods in Finance | Spring 2001, I. Karatzas | <https://www.math.columbia.edu/~ik/W6505.html> | verified |
| Currency check | Columbia MATH GU4156 Advanced Probability Theory | Spring 2025, I. Karatzas | <https://doc.sis.columbia.edu/subj/MATH/W4156-20251-001/> | verified (catalog only) |
| Currency check | Columbia STAT GR6302 Probability Theory II | Spring 2024, M. Nutz | <http://doc.sis.columbia.edu/subj/STAT/G6302-20241-001/> | verified (catalog only) |
| Pacing spine | CMU 21-880 Stochastic Calculus (PhD) | Fall 2013, G. Iyer | [24-lecture schedule](https://www.math.cmu.edu/~gautam/teaching/2013-14/880-scalc/pdfs/schedule.pdf) on Karatzas–Shreve | verified |
| Pacing spine | CMU 21-880 Stochastic Calculus | Fall 2017, X. Geng | [course plan](https://www.math.cmu.edu/~xig/Files/Teaching/Stochastic%20Calculus%20(Fall%202017)/Course_Plan.pdf) | verified |
| Ivy comparator | Princeton MAT 486 Random Processes | Fall 2019, A. Sly | <https://web.math.princeton.edu/~asly/MAT486/MAT486.html> (22 dated lectures; "KS" ambiguous between Koralov–Sinai and Karatzas–Shreve) | verified |
| Text choice | MIT 18.676 Stochastic Calculus | Spring 2022, N. Sun (Le Gall, Kallenberg) | <https://math.mit.edu/~nsun/s22-18676.html> | verified (2022) |
| Text choice | Georgia Tech MATH 7244 | Fall 2026, C. Houdré (Le Gall) | [syllabus PDF](https://syllabus.gatech.edu/sites/default/files/2026-04/Fall_2026_MATH_7244A_HOU.pdf) | verified |
| Units 11–12 | Oxford C8.2 Stochastic Analysis and PDEs | 2020-21 to 2025-26, H. Oberhauser | <https://courses.maths.ox.ac.uk/course/view.php?id=6135> | search only |

Decision (from the research): pace with CMU 21-880, take content from Columbia (Karatzas), read Le Gall as the modern
primary text and Karatzas–Shreve as the reference proof text. No current public week-by-week Columbia syllabus exists.

## Unit × bibliography

Abbreviations as in `Livros/BOOKS.md`. Section numbers were read from each PDF's outline or printed contents page.

| Unit | Title | Primary | Supporting | Model-course lecture |
|---|---|---|---|---|
| 01 | Measure-theoretic probability, conditional expectation | SMIM Ch. 3–14, 20, 22, 27 | RE Ch. 1–6, 10.1–10.3 (+ RES); CI I.1–I.6, II.1–II.5, IV.1–IV.4; LG App. A1; OK App. B–C | G4153 L1; Geng §3.1; GR6302 |
| 02 | Discrete-time martingales | RE 10.4–10.15 | CI V.1–V.4; SMIM Ch. 23–25; LG App. A2; ST Ch. 2, 4.1–4.3; KL 7.1–7.4 | G4153 L6–L13; MAT 486 Sep 18 |
| 03 | Continuous-time martingales, Doob–Meyer | KS 1.1–1.5 | LG 3.1–3.4; CI V.5, V.7; KL 7.1–7.4, 8.2–8.3, 8.9; SP Ch. 5 | Iyer L1–L5; G4153 L17–L19 |
| 04 | Gaussian processes, constructions of BM | LG 1.1–1.4, 2.1–2.2 | KS 2.1–2.4; SP Ch. 2–4, 20; ST Ch. 3, 5.4; CI VIII.8; AR Ch. 2, 3.3 | Iyer L6–L7; MAT 486 Sep 23–Oct 2; MIT 18.676 |
| 05 | Markov property, Brownian path properties | KS 2.5–2.9 | LG 2.3–2.4; SP Ch. 6, 9–11 (+ SPS); ST Ch. 5; KL 3.3–3.10; CI VIII.2–VIII.4, VIII.7; GL 6.4 | Iyer L14–L16; G4153 L26 |
| 06 | Local martingales, QV, continuous semimartingales | LG 4.1–4.5 | KS 1.5; KU 2.1–2.2 (scan); KL 7.5–7.6, 8.1, 8.5; ST 7.4 | Iyer L5; G4153 L19–L21; MIT 18.676 |
| 07 | Stochastic integration | LG 5.1 | KS 3.2; SP Ch. 14–15; ST Ch. 6–7; OK 3.1–3.3; KU 2.3 (scan); FH 5.1–5.2 | Iyer L8–L10, L12; G4153 L22; MAT 486 Oct 6–16 |
| 08 | Itô formula, Lévy, DDS, BDG, Bessel | LG 5.2–5.3 | KS 3.3–3.4.C; ST Ch. 8, 12.4–12.5; KL 8.6; AR 5.4, 6.2–6.3; SP Ch. 16–17 | G4153 L21, L23; Geng §3.5; Iyer L10–L11 |
| 09 | Martingale representation, Girsanov | LG 5.4–5.6 | KS 3.4.D–E, 3.5; ST Ch. 12–13; OK 4.3, 8.6; AR Ch. 9; KL 10.1–10.4; AP 5.1–5.3; CON Ch. 4 | Iyer L12–L13, L17–L18; G4153 L24–L25; G8263/G7260 |
| 10 | SDEs: strong and weak solutions | KS 5.1–5.3, 5.5–5.6 | LG 8.1–8.2, 8.4; OK 5.1–5.3; KL 5.4, 5.7, 6.6; KU 3.4, Ch. 4 (scan); AR 7.5; KP 4.5–4.7, 9.6–9.7, 10.2–10.3, 14.1; GL 3.4 | Iyer L19–L20; Geng §3.6; MAT 486 Nov 4–13; G8263 |
| 11 | Markov processes, generators, martingale problem | LG Ch. 6, 8.3; KS 5.4 | OK 7.1–7.5, 8.3–8.5; CI IX.1–IX.2; AP 3.1–3.3; SP Ch. 6–7, 19; KL 6.1–6.9 | Iyer L21–L22; GR6302; Oxford C8.2 (search only); MIT 18.676 |
| 12 | Dirichlet problem, Kolmogorov equations, Feynman–Kac | KS 4.1–4.4, 5.7 | LG Ch. 7; OK 8.1–8.2, 9.1–9.3; SP Ch. 8; ST Ch. 11, 15; AR 6.4, 8.3–8.4; KL 5.8, 6.2 | Iyer L23–L24; G4153 L27–L28; MAT 486 Nov 23 |
| 13 | Local time, Tanaka, reflected BM | LG Ch. 9 | KS 3.6–3.7, 6.2–6.4 (survey); AR 5.6; KL 8.7; CI VIII.5–VIII.6 | MAT 486 Nov 11; Geng §3.5; G7260 (Ray–Knight); Stanford MATH 237 (catalog) |
| 14 | Lévy processes, PRMs, jump SDEs | AP 1.2–1.4, 2.1–2.6, 4.1–4.4, 5.1–5.2, 6.2 | CI VI.1–VI.5, VII.1–VII.7; KL 8.8–8.14, 9.1–9.7, 10.5; KS 6.2.B–C; AP 3.3; CON Ch. 5 | G7260 (topic only); **no verified Ivy lecture** |
| 15 | Frontiers (pick two): Malliavin, rough paths, fBm, G-expectation | BHOZ App. A, 1.1–1.9, 2.1, 5.1–5.3, 7.1–7.4, App. C; FH Ch. 1–5, 8–9, 10.3; PE Ch. 1–3, 6, App. C | FV Ch. 1–10, 13–14, 17, 20; FH 11.3; Hairer Malliavin notes (free) | none verified |
| 16 | Arbitrage and the FTAP | RE 10.16; ST Ch. 14 | OK 12.1–12.3; KS 5.8; KL 11.1–11.3; AR 10.3, 10.6; Delbaen–Schachermayer 1997 summary (free) | G4153 L8; W6505 wk 1–4, 8; G7260 |

## Bibliography

**Primary.** Le Gall, *Brownian Motion, Martingales, and Stochastic Calculus* (GTM 274, Springer 2016) — the modern
primary text (MIT 18.676, Georgia Tech 7244). Karatzas–Shreve, *Brownian Motion and Stochastic Calculus*, **2nd ed.**
(GTM 113, Springer; the copy on disk has a text layer) — reference proof text for every unit and the text of all the
Columbia and CMU model courses. Schilling, *Measures, Integrals and Martingales*, **2nd ed.** (CUP 2017) for Unit 01;
Resnick, *A Probability Path* (Modern Birkhäuser Classics reprint, 2014) for Units 01–02 and 16. Applebaum, *Lévy
Processes and Stochastic Calculus*, **1st ed.** (CUP 2004; the 2nd ed. 2009 is not on disk) for Unit 14. Unit 15:
Biagini–Hu–Øksendal–Zhang (Springer, preface Nov 2006), Friz–Hairer *A Course on Rough Paths* **1st ed.** (Universitext,
2014; the **2nd ed.** 2020 is free from the author, see below), Peng (PTSM 95, Springer 2019).

**Complementary.** Øksendal, *Stochastic Differential Equations*, 6th ed. (sixth corrected printing, 2013); Steele
(Springer 2000); Klebaner, 3rd ed. (ICP 2012); Arguin (AMS 2021); Çinlar, *Probability and Stochastics* (GTM 261, 2011);
Schilling–Partzsch, *Brownian Motion* (De Gruyter 2012, 1st ed.) with the 2013 solution manual and corrections;
Kloeden–Platen (Springer 1992; scan with OCR layer); Glasserman (Springer 2003) for exact simulation (3.4) and Brownian
interpolation (6.4); Friz–Victoir (CUP 2010); Chin–Nel–Ólafsson, *Problems and Solutions in Mathematical Finance, Vol. 1*
(Wiley 2014) for worked exercises.

**Reference / scans.** Kunita, *Stochastic Flows and Stochastic Differential Equations* (CUP CSAM 24): **image-only scan**
(two book pages per image; contents read from rendered pages). Resnick's *Solution Manual* (1998): **image-only scan**.
Karatzas–Shreve **1st ed.** (1991) exists outside the project (`D:/Livros/downloads/`) as an **image-only scan** with
no outline; it was deliberately not copied — use the 2nd ed. Chung, *A Course in Probability Theory* (3rd ed., scan)
and Di Nunno–Øksendal (eds., 2011) are optional and not copied.

**Citation verified for a lab target.** M. Broadie, P. Glasserman, S. Kou, "A continuity correction for discrete barrier
options", *Mathematical Finance* 7(4), 325–349 (1997) (RePEc record <https://ideas.repec.org/a/bla/mathfi/v7y1997i4p325-349.html>):
the shift $\beta=-\zeta(1/2)/\sqrt{2\pi}\approx0.5826$ used in Lab 05. A text search of Glasserman's book found no
statement of this constant; GL 6.4 is cited only for the Brownian-bridge crossing probability.

## Missing books that would improve the course

"Free" is **Yes** only where the PDF was fetched and identified in the syllabus research.

| Book | What it fills | Free? | URL |
|---|---|---|---|
| D. Revuz, M. Yor, *Continuous Martingales and Brownian Motion*, 3rd ed. (Springer, 1999) | The standard advanced reference (Karatzas G7260, MIT 18.676, CMU): local time, excursions, Ray–Knight, Bessel | No | — |
| L. C. G. Rogers, D. Williams, *Diffusions, Markov Processes and Martingales*, Vols. 1–2 (CUP) | Vol. 2 (Itô calculus) is a G7260 text; general theory, martingale problems | No | — |
| P. Protter, *Stochastic Integration and Differential Equations*, 2nd ed. (Springer, 2004) | General (càdlàg) semimartingale integration for Unit 14's outlook | No | — |
| D. Williams, *Probability with Martingales* (CUP, 1991) | Karatzas G4153 text; Units 01–02 | No | — |
| R. Durrett, *Probability: Theory and Examples*, 5th ed. | Princeton MAT 486 and Cornell MATH 6720 text; Units 01–02, 04–05 | **Yes**: "Version 5, January 11, 2019", 490 pp., verified | <https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf> (index <https://sites.math.duke.edu/~rtd/PTE/pte.html>) |
| O. Kallenberg, *Foundations of Modern Probability* (2nd ed. 2002 is the MIT 18.676 reference) | Encyclopaedic reference for every unit | No | — |
| P. Billingsley, *Probability and Measure*; *Convergence of Probability Measures* (Wiley) | Measure theory (U01), weak convergence and Donsker (U04) | No | — |
| P. Mörters, Y. Peres, *Brownian Motion* (CUP, 2010) | Path properties, Hausdorff dimension, Skorokhod embedding (U04–U05) | **Yes**: author-hosted PDF, 413 pp., title page verified | <https://www.mi.uni-koeln.de/~moerters/book/book.pdf> |
| D. Nualart, *The Malliavin Calculus and Related Topics*, 2nd ed. (Springer, 2006) | Main Malliavin text (U15a) | No. Free alternative: M. Hairer, *Advanced Stochastic Analysis* (Malliavin calculus and Hörmander's theorem), dated May 9, 2026, 82 pp., verified | <https://www.hairer.org/notes/Malliavin.pdf> |
| F. Delbaen, W. Schachermayer, *The Mathematics of Arbitrage* (Springer, 2006) | FTAP / NFLVR (U16) | No. Free alternative: DS, "Non-Arbitrage and the Fundamental Theorem of Asset Pricing: Summary of Main Results" (1997), 10 pp., verified | <https://www.mat.univie.ac.at/~schachermayer/pubs/preprnts/prpr0094.pdf>; DS94 (Math. Ann. 300, 463–520) record <https://eudml.org/doc/165264> (search only) |
| J. Jacod, A. N. Shiryaev, *Limit Theorems for Stochastic Processes*, 2nd ed. (Springer, 2003) | General semimartingales, characteristics (U14 outlook) | No | — |
| P. K. Friz, M. Hairer, *A Course on Rough Paths*, **2nd ed.** (Springer, 2020) | Updated U15b text (1st ed. 2014 is on disk) | **Yes**: author-hosted "March 2020, last update March 3, 2024", 360 pp., verified | <https://www.hairer.org/notes/RoughPaths.pdf> |
| R. van Handel, *Stochastic Calculus, Filtering, and Stochastic Control* (Caltech ACM 217 notes, May 2007) | Readable measure-theoretic companion for U01–U12 | **Yes**: 265 pp., verified | <https://web.math.princeton.edu/~rvan/acm217/ACM217.pdf> |
| A. Eberle, Bonn lecture notes (*Introduction to Stochastic Analysis* 2018/19; *Stochastic Analysis* 2019, incl. Lévy processes) | Free companion for U06–U14 | Yes per search; **PDFs not opened** | [IntroStochAnalysis201819.pdf](https://wt.iam.uni-bonn.de/fileadmin/WT/Inhalt/people/Andreas_Eberle/IntroStoAn1819/IntroStochAnalysis201819.pdf); [StochasticAnalysis2019.pdf](https://wt.iam.uni-bonn.de/fileadmin/WT/Inhalt/people/Andreas_Eberle/StoAn_19/StochasticAnalysis2019.pdf) |
| K. Sato, *Lévy Processes and Infinitely Divisible Distributions* (CUP) | Lévy structure theory (U14) | No | — |
| D. W. Stroock, S. R. S. Varadhan, *Multidimensional Diffusion Processes* (Springer) | Martingale problem (U11) | No | — |
| R. F. Bass, *Stochastic Processes* (CUP, 2011) | Cornell MATH 6720 text (search only); concise U03–U13 | No | — |
| D. Applebaum, *Lévy Processes and Stochastic Calculus*, **2nd ed.** (CUP, 2009) | The on-disk copy is the 1st ed. (2004); the 2nd adds material | No | — |

Out of scope but on the machine: Crépey, *Financial Modeling: A BSDE Perspective* (2013) — BSDE extension; the
Friz–Gatheral–Gulisashvili–Jacquier–Teichmann proceedings (2015).

## Directory structure

| Dir | Purpose |
|---|---|
| `Aula/` | `COURSE.md`, `_preamble.tex`, one Beamer deck per unit in `class-NN/` |
| `Labs/` | `README.md`, `requirements.txt`, `lab-NN-<slug>/` statements (Python notebooks live there) |
| `Listas/` | exercise lists; `lista-exam.tex` template |
| `Livros/` | textbooks (gitignored) + `BOOKS.md` |
| `Map/` | Obsidian maps: `class-plan.md`, `books-index.md`, `study-guide.md` |
| `rules/` | `00`, `01`–`16`, `99`: course rules; files without an `NN_` prefix are governance packs |
| `.agent/` | `plans/`, `notes/` (incl. `syllabus-research.md`) |

## Rules index

| File | Content |
|---|---|
| `rules/00_estilo_avaliacao.md` | list / mock-exam style and grading rubric (proof-based) |
| `rules/01_measure-conditional-expectation.md` | Unit 01 |
| `rules/02_discrete-martingales.md` | Unit 02 |
| `rules/03_continuous-time-martingales.md` | Unit 03 |
| `rules/04_brownian-constructions.md` | Unit 04 |
| `rules/05_brownian-path-properties.md` | Unit 05 |
| `rules/06_semimartingales-quadratic-variation.md` | Unit 06 |
| `rules/07_stochastic-integration.md` | Unit 07 |
| `rules/08_ito-formula-levy-bdg.md` | Unit 08 |
| `rules/09_representation-girsanov.md` | Unit 09 |
| `rules/10_sde-strong-weak-solutions.md` | Unit 10 |
| `rules/11_markov-generators-martingale-problem.md` | Unit 11 |
| `rules/12_pde-feynman-kac-kolmogorov.md` | Unit 12 |
| `rules/13_local-time-tanaka.md` | Unit 13 |
| `rules/14_levy-processes-jump-sdes.md` | Unit 14 |
| `rules/15_frontiers-malliavin-rough-fbm-g.md` | Unit 15 |
| `rules/16_arbitrage-ftap.md` | Unit 16 |
| `rules/99_course_program.md` | this file |
