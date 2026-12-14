# Syllabus research: `stochastic-calculus-advanced` (measure-theoretic stochastic calculus, PhD level)

Built 2026-12-12. Sequel to `D:/Documents/Git/Github/stochastic-calculus-quant` (applied course modelled on Columbia
IEOR E4706/E4707/E4703 with Shreve I/II; see its `Aula/COURSE.md` and `rules/99_course_program.md`).

**Verification legend.** "Verified" = the page or PDF was fetched and the fact read from it. "Search only" = the
fact comes from a search-engine snippet; the page itself was not opened. "Unverified" / "not found" = stated
explicitly. Book chapter/section numbers below were read from each PDF's embedded outline or printed contents page
(PyMuPDF / rendered page images), not from memory. "PDF p." = physical page in the on-disk file; "book p." = printed
page number.

---

## 0. Positioning against the applied course (no duplication)

The quant course already covers, at Shreve II level: binomial/American (U01), finite-state martingales and state
prices (U02), Brownian paths and path simulation (U03), Itô integral for BM and Itô–Doeblin (U04), SDEs,
discretisation, Feynman–Kac and pricing PDEs (U05), Girsanov/BSM/Greeks (U06), Monte Carlo/AAD/QMC (U07–U09),
numeraires, FX, rates, LV/SV/jumps, Bayesian calibration (U10–U16).

The advanced course re-does the core with **proofs in the general (local-martingale, semimartingale) setting** and
adds what Shreve II omits. Rule: no pricing, no Greeks, no rates/FX; finance appears only as the arbitrage theorem
(Unit 16).

| Quant unit (applied) | What it did | Advanced unit | What is new here |
|---|---|---|---|
| 02 probability, martingales | finite Ω, conditional expectation on partitions | 01, 02, 03 | σ-algebras, RN, L² projection, UI, Doob inequalities/convergence, Doob–Meyer |
| 03 Brownian motion paths | scaled random walk, path simulation | 04, 05 | Kolmogorov–Čentsov, Lévy–Ciesielski, Donsker, strong Markov, LIL, modulus |
| 04 Itô integral (BM only) | L² integral for BM, Itô–Doeblin | 06, 07, 08 | local martingales, ⟨M⟩, integral w.r.t. continuous semimartingales, Lévy, DDS, BDG |
| 05 SDEs, Feynman–Kac | Euler, FK for pricing PDEs | 10, 11, 12, 15 lab | strong/weak solutions, Yamada–Watanabe, martingale problem, Dirichlet problem, convergence-order proofs |
| 06 Girsanov | Girsanov for BM, risk-neutral measure | 09 | Novikov/Kazamaki, strict local martingales, martingale representation |
| 15 jumps | Merton/jump pricing | 14 | Lévy–Khintchine, Poisson random measures, Lévy–Itô, jump Itô formula |
| — | — | 13, 15, 16 | local time/Tanaka; Malliavin, rough paths, fBm, G-expectation; FTAP (Delbaen–Schachermayer) |

---

## 1. Model courses

### 1.1 Primary (Ivy League): Columbia, Ioannis Karatzas (Mathematics & Statistics)

All from Karatzas's teaching page <https://www.math.columbia.edu/~ik/> (verified; the page lists the courses and links
the syllabi below).

| Course | Term, instructor | Source | What it gives us | Status |
|---|---|---|---|---|
| Math G4153 / Stat G6106 **Probability & Random Processes II** | Document says **Spring 2004** (the teaching page labels the link "Spring 2008"); I. Karatzas | <https://www.math.columbia.edu/~ik/G4153.rtf> | **28-lecture schedule** with dates: conditional expectation (L1), martingales and optional sampling (L6–L13), FTAP (L8), Markov/strong Markov (L16), continuous-time martingales, Doob–Meyer, brackets (L17–L19), midterm (L20), local martingales, QV, Burkholder–Gundy, time-changed BM (L21), stochastic integration (L22), exponential martingales, Lévy characterization (L23), Girsanov (L24), Kunita–Watanabe, representation, local time (L25), LIL, reflection (L26), Dirichlet problem (L27), Feynman–Kac, arcsine law (L28). Texts: Williams *Probability with Martingales*, Chung *A Course in Probability Theory*, Karatzas–Shreve. Homework: KS reading and problem numbers after L18, L21, L26 ("not to be turned in"). | Verified (RTF partly corrupted; content reconstructed by the fetch tool) |
| Math/Stat G7260 **Topics in Stochastic Analysis** | Fall 2007, I. Karatzas, TR 2:40–3:55 | <https://www.math.columbia.edu/~ik/G7260.pdf> | Topic list: general theory of processes, Doob–Meyer, local/semi-martingales, BM and PDEs, Poisson problem; integration w.r.t. continuous semimartingales, Itô, Girsanov, martingale representation, Clark–Ocone; local time, Ray–Knight; Bessel processes, Pitman 2M−X, Williams decomposition; SDEs, Itô–Doeblin theory, Stroock–Varadhan martingale problem, linear diffusions, PDEs; optimal stopping, control, Kalman–Bucy filtering; mathematical finance (hedging, arbitrage, completeness); special topics incl. **Lévy processes**, Skorohod embedding, excursions. Texts: Karatzas–Shreve; Rogers–Williams Vol. II; Revuz–Yor. Run as a seminar; take-home final for letter grade. No weekly schedule. | Verified (PDF text extracted) |
| Math/Stat G8263 **Stochastic Differential Equations and Applications** | Fall 2003, I. Karatzas | <https://www.math.columbia.edu/~ik/G8263.rtf> | Same spine as G7260 (Doob–Meyer → semimartingale integration → Girsanov, representation, Clark–Ocone → SDEs, martingale problem, linear diffusions → stopping, control, filtering, finance). Prereq G4151–4153. Recommended text: Karatzas–Shreve. No schedule/homework/grading. | Verified |
| Stat W6505 **Stochastic Methods in Finance** | Spring 2001, I. Karatzas | <https://www.math.columbia.edu/~ik/W6505.html> | 14-week schedule; weeks 1–4 discrete arbitrage, completeness, optional stopping, Snell envelope; weeks 5–8 BM, QV, Itô, Lévy, representation, SDEs, Girsanov, completeness. Text Lamberton–Lapeyre. Used only for Unit 16. | Verified |
| Stat W6501 **Stochastic Processes** | Fall 2003, I. Karatzas | <https://www.math.columbia.edu/~ik/W6501.rtf> | Masters-level (Lawler); below this course's level. Not used. | Verified |
| MATH GU4156 **Advanced Probability Theory** | Spring 2025, I. Karatzas, TR 2:40–3:55, 332 Uris | <https://doc.sis.columbia.edu/subj/MATH/W4156-20251-001/> | Catalog description: martingales in discrete and continuous time, BM, stochastic integration and SDEs, applications to filtering, stopping, control, finance. Confirms Karatzas still teaches this material in 2025. No syllabus. | Verified (catalog only) |
| STAT GR6302 **Probability Theory II** | Spring 2024, Marcel Nutz, TR 10:10–11:25 | <http://doc.sis.columbia.edu/subj/STAT/G6302-20241-001/> | Catalog: conditional expectation, martingales, stochastic integration and Itô's rule, BM (paths, invariance principle, Girsanov), heat equation, Feynman–Kac, Dirichlet problem, Markov processes, diffusions, SDEs. No syllabus. The Spring 2026 section page says "Section removed from the Directory of Classes". | Verified (catalog only) |

**Reading.** Columbia's measure-theoretic stochastic calculus has no single public current week-by-week syllabus. The
most detailed one is Karatzas's G4153 schedule (2004). G7260/G8263 give the advanced topic order, and the 2024–25
catalog entries confirm the content is still taught. All of these use Karatzas–Shreve as the text, which is on disk.

### 1.2 Other Ivy League

| School / course | Term, instructor | Source | Content | Status |
|---|---|---|---|---|
| Princeton MAT 486 **Random Processes** | Fall 2019, Allan Sly | <https://web.math.princeton.edu/~asly/MAT486/MAT486.html> | 22-lecture dated schedule: inequalities, LDP, Azuma (Sep 11–18); Gaussian processes, BM properties, Donsker (Sep 23–Oct 2); stochastic integration, Itô, general integration, QV (Oct 6–16); SDE motivation, strong solutions (Oct 20–Nov 6); **local times and Tanaka (Nov 11, "KS 3.7")**; weak solutions and Girsanov (Nov 13, "KS 3.3, 5.3"); 1-d diffusions; Dirichlet problem (Durrett 9.5); Hausdorff dimension; random graphs. Texts: Durrett *PTE*, Koralov–Sinai. Problem sets weekly on Blackboard (not public); grading 50% psets, 50% take-home final. **Caveat:** the page's "KS" is ambiguous: "KS 20.1–20.2" and "KS 9.3" fit Koralov–Sinai, while "KS 3.7" (local time) and "KS 5.2" (strong solutions) match Karatzas–Shreve sections. | Verified |
| Princeton ORF 526 Probability Theory | Fall 2023, E. Rebrova (syllabus PDF); Fall 2017–21 pages hosted by M. Rácz | <https://erebrova.github.io/ORF526_Syllabus.pdf> | Measure-theoretic probability (prerequisite level). | Search only |
| Princeton ORF 527 / ORF 551 | — | — | **Not found**; no stochastic-calculus page under these numbers surfaced. | Unverified |
| Cornell MATH 6720 **Probability Theory II** | Spring 2018, Lionel Levine (and earlier: Steinhurst 2011–13, Pike 2014–16) | <https://pi.math.cornell.edu/~levine/6720/6720-syllabus-2018.pdf> | Per search snippet: three weeks on BM (Gaussian processes, construction, path properties), continuous-time martingales, Markov chains, ergodic theory; stochastic calculus only "if time permits" in most years; texts Durrett, Bass *Stochastic Processes*, Mörters–Peres. | Search only (PDF not opened) |
| Cornell MATH 7740 | — | — | Not found (the brief's guess; no stochastic-analysis page under that number surfaced). | Unverified |
| Brown APMA 2640/2650 | — | — | **Not found.** Only evidence: Brown APMA 2812B (Fall 2019, S. Punshon-Smith, SPDEs) lists "APMA 2630 and APMA 2640" as prerequisites (search snippet; page returned HTTP 403). | Unverified |
| Harvard, Yale, Penn | — | — | No public stochastic-calculus syllabus found in three searches. | Not found |

### 1.3 Comparators (stronger public detail than any Ivy page)

| Course | Term, instructor | Source | Why it matters | Status |
|---|---|---|---|---|
| **CMU 21-880 Stochastic Calculus** (PhD) | Fall 2013, Gautam Iyer | <https://www.math.cmu.edu/~gautam/teaching/2013-14/880-scalc/pdfs/schedule.pdf> | **24-lecture dated schedule on Karatzas–Shreve**: stopping times, continuous martingales, Doob inequalities, RCLL modifications, optional sampling, local martingales, completeness of M₂ᶜ, QV (L1–L5); BM by consistency + Kolmogorov–Čentsov and an alternate construction (L6–L7); stochastic integral, isometry, local martingales, Itô, Lévy (L8–L11); Stratonovich, representation, orthogonal decomposition of M₂ (L12–L13); Markov/strong Markov, reflection, passage times, 0-1 laws, zero set, running max, LIL (L14–L16); Girsanov, BM with drift, exponential martingales (L17–L18); strong and weak SDE solutions, Tanaka example, Girsanov weak existence (L19–L20); diffusions, Dynkin, generators, recurrence, Kolmogorov backward, Feynman–Kac, forward equation, Dirichlet–Poisson (L21–L24). References KS, Øksendal, Kunita. **Used as the pacing spine.** | Verified (PDF text extracted) |
| CMU 21-880 Stochastic Calculus | Fall 2017, Xi Geng | <https://www.math.cmu.edu/~xig/Files/Teaching/Stochastic%20Calculus%20(Fall%202017)/Course_Plan.pdf> | Topic plan: review (CE, UI, Borel–Cantelli, weak convergence); Kolmogorov extension and continuity; discrete martingale transform, convergence, optional sampling, Doob inequalities, regularization, **Doob–Meyer**; BM (strong Markov, reflection, **Skorokhod embedding**, Donsker, passage times, p-variation); stochastic integral, Itô, **BDG**, Lévy, **DDS**, representation, Cameron–Martin–Girsanov, **local times, Lévy's theorem for local time**; SDEs (Itô theory, **Yamada–Watanabe**, weak existence, pathwise uniqueness, comparison, drift transformation and time change, linear SDEs, Bessel, PDEs). Six problem sets, one per notes section. | Verified (PDF text extracted) |
| MIT 18.676 **Stochastic Calculus** | Spring 2022, Nike Sun (also Spring 2020, 2021); Spring 2025 Sky Cao | <https://math.mit.edu/~nsun/s22-18676.html> | Prereq 18.675. Main texts **Le Gall (2016)** and Kallenberg FMP 2nd ed.; extra refs KS, Revuz–Yor, Steele, Stroock. Exam 1 03/16/2022, Exam 2 05/09/2022. Schedule and psets on Canvas (not public). Sky Cao 2025: search only (<https://www.mit.edu/~skycao/teaching.html>). | Verified (2022); 2025 search only |
| Georgia Tech MATH 7244 Stochastic Processes and Stochastic Calculus I | **Fall 2026**, Christian Houdré | <https://syllabus.gatech.edu/sites/default/files/2026-04/Fall_2026_MATH_7244A_HOU.pdf> | Current-term syllabus: BM → continuous martingales → Markov processes → stochastic calculus/SDEs; required text **Le Gall**; 5 assignments (20%), 2 tests (20% each), final 40%. No weekly schedule. | Verified (PDF text extracted) |
| Stanford MATH 237 Stochastic Calculus | catalog; "Typically Offered: Not Available" | <https://bulletin.stanford.edu/course/math-237> | Description reads like KS chapter titles: local martingales and Markov processes, stochastic integration, BM and PDEs, representation and change of measure on Wiener space, weak/strong SDE solutions, **local time for semimartingales and Brownian local time**. PhD only; prereq Math 230C. MATH 236 (Intro to SDEs, Øksendal-level) is the lower course. | Verified (catalog only) |
| NYU Courant MATH-GA 2902 Stochastic Calculus | 2019 page, J. Goodman (instructor/term not printed on the "details" page) | <https://math.nyu.edu/~goodman/teaching/StochCalc2019/details.html> | Four modules: BM (heat PDE, hitting times, simulation, finite differences); Itô calculus; diffusions (OU, GBM, generator/adjoint, SDEs, simulation); change of measure (Girsanov, importance sampling, rare events). Applied; useful only for lab ideas. | Verified |
| Cambridge Part III Stochastic Calculus (with Applications to Finance) | 2025-26 Lent, M. Tehranchi, 24 lectures | <https://www.maths.cam.ac.uk/undergrad/files/lecturelist/current/Part_III.pdf> | Search only. Older version (Bauerschmidt, Lent 2020, <https://www.statslab.cam.ac.uk/~rb812/teaching/sc2020/index.html>) could not be fetched (TLS certificate error). | Search only |
| Oxford C8.2 Stochastic Analysis and PDEs | 2020-21 to 2025-26, H. Oberhauser, 16 lectures | <https://courses.maths.ox.ac.uk/course/view.php?id=6135> | Search snippets: resolvents and generators, Hille–Yosida (no proof), diffusions and elliptic operators, SDEs and martingale problems, duality, speed and scale; Dirichlet/Poisson, Feynman–Kac. Matches Units 11–12. | Search only |
| ETH Zurich "Brownian Motion and Stochastic Calculus" | — | — | Course page not found. | Unverified |

**Decision.** Pacing spine: CMU 21-880 (Iyer 2013 schedule + Geng 2017 plan), which follows Karatzas–Shreve. Content
anchor: Columbia (Karatzas G4153 schedule, G7260/G8263 topics). Text choice: Le Gall (MIT 18.676, GT 7244) as the
primary modern text, Karatzas–Shreve as the reference proof text.

---

## 2. Books on disk (verified)

Every file below was opened with PyMuPDF. "Text" = has a text layer; "scan" = image-only (checked by rendering pages).
Sizes in bytes.

| Key | Book (as verified inside the file) | Path | Size | Pages | Check |
|---|---|---|---|---|---|
| **LG** | J.-F. Le Gall, *Brownian Motion, Martingales, and Stochastic Calculus*, GTM 274, Springer 2016 | `D:/Livros/downloads/(Graduate Texts in Mathematics) Jean-François Le Gall - Brownian Motion, Martingales, and Stochastic Calculus-Springer (2016).pdf` | 1,558,696 | 282 | Text; title page and outline (Ch. 1–9, App. A1–A2) |
| **KS** | I. Karatzas, S. E. Shreve, *Brownian Motion and Stochastic Calculus*, **2nd ed.**, GTM 113 | `D:/Livros/downloads/(Graduate texts in mathematics volume 113) Ioannis Karatzas, Steven E. Shreve - Brownian Motion and Stochastic Calculus, 2nd Edition-Springer (1996).pdf` | 3,699,904 | 493 | Text; title page says "Second Edition"; full outline. Identical copy (same size) in `stochastic-calculus-quant/Livros/` |
| KS1 | Karatzas–Shreve, 1st ed. | `D:/Livros/downloads/(Graduate texts in mathematics  113) Ioannis Karatzas, Steven E. Shreve - Brownian Motion and Stochastic Calculus -Springer (1991).pdf` | 2,309,897 | 492 | **Scan**, no text, no outline; preface confirms the book. Do not copy (use KS). |
| **OK** | B. Øksendal, *Stochastic Differential Equations*, 6th ed. (sixth corrected printing), Universitext | `D:/Livros/downloads/(Universitext) Bernt Øksendal - Stochastic Differential Equations_ An Introduction with Applications-Springer-Verlag (2013).pdf` | 2,681,350 | 403 | Text; outline. The libgen-named "(2003)" file in the same folder is byte-identical in size and content (same 6th ed.). |
| **ST** | J. M. Steele, *Stochastic Calculus and Financial Applications*, Springer 2000 | `D:/Livros/estudo Mercado/Estocasticos/(Stochastic Modelling and Applied Probability 45) J. Michael Steele - Stochastic Calculus and Financial Applications (Stochastic Modelling and Applied Probability 45)  -Springer (2000).pdf` | 4,490,481 | 316 | Text; outline (Ch. 1–15) |
| **KL** | F. C. Klebaner, *Introduction to Stochastic Calculus with Applications*, 3rd ed., ICP 2012 | `D:/Livros/estudo Mercado/Estocasticos/Fima C Klebaner - Introduction To Stochastic Calculus With Applications (3Rd Edition)-Icp (2012).pdf` | 4,257,628 | 453 | Text; outline (Ch. 1–14 + solutions). The "-70-105" and "-106-137" files are page extracts; ignore. |
| **AR** | L.-P. Arguin, *A First Course in Stochastic Calculus*, AMS 2021 | `D:/Livros/estudo Mercado/Estocasticos/Louis-Pierre Arguin - A First Course in Stochastic Calculus (2021, American Mathematical Society) - libgen.li.pdf` | 2,616,116 | 289 | Text; outline |
| **AP** | D. Applebaum, *Lévy Processes and Stochastic Calculus*, **1st ed.**, CUP 2004 (CSAM 93) | `D:/Livros/estudo Mercado/Estocasticos/(Cambridge studies in advanced mathematics 93) David Applebaum - Levy processes and stochastic calculus-Cambridge University Press (2004).pdf` | 1,679,125 | 408 | Text; no outline; contents pages read (Ch. 1–6). Book p. *n* = PDF p. *n*+24. |
| **KU** | H. Kunita, *Stochastic Flows and Stochastic Differential Equations*, CUP (CSAM 24) | `D:/Livros/Matematica/(Cambridge Studies in Advanced Mathematics) Hiroshi Kunita - Stochastic Flows and Stochastic Differential Equations-Cambridge University Press (1997).pdf` | 18,751,129 | 180 | **Scan** (two book pages per image); contents pages read from rendered images (Ch. 1–6) |
| **SMIM** | R. L. Schilling, *Measures, Integrals and Martingales*, **2nd ed.**, CUP 2017 | `D:/Livros/analysis/Ren L. Schilling - Measures, Integrals and Martingales (2017, Cambridge University Press) - libgen.li.pdf` | 3,753,839 | 498 | Text; outline (Ch. 1–28) |
| **SP** | R. L. Schilling, L. Partzsch (with B. Böttcher), *Brownian Motion: An Introduction to Stochastic Processes*, De Gruyter 2012 (1st ed.) | `D:/Livros/estudo Mercado/Estocasticos/Rene L. Schilling, Lothar Partzsch, Bjorn Bottcher - Brownian Motion_ An Introduction to Stochastic Process (2012, Walter de Gruyter & Co) - libgen.li.pdf` | 12,370,134 | 396 | Text; outline (Ch. 1–20) |
| **SPS** | Schilling–Partzsch, *Solution Manual and Corrections* (Dresden, May 2013), for the 2012 edition | `D:/Livros/estudo Mercado/Estocasticos/Rene Schilling - Brownian Motion An Introduction to Stochastic Processes Solutions Manual and Corrections (2013) - libgen.li.pdf` | 1,170,136 | 165 | Text; title page confirms |
| **CI** | E. Çinlar, *Probability and Stochastics*, GTM 261, Springer 2011 | `D:/Livros/estudo Mercado/Estocasticos/(Graduate Texts in Mathematics 261) Erhan Çinlar (auth.) - Probability and Stochastics-Springer-Verlag New York (2011).pdf` | 3,975,951 | 572 | Text; outline (Ch. I–IX). Çinlar taught at Princeton ORFE (address on title page). |
| **RE** | S. I. Resnick, *A Probability Path*, Modern Birkhäuser Classics (2014 reprint) | `D:/Livros/Matematica/Probabilidade/Probabilidade_Estatistica/(Modern Birkhäuser Classics) Sidney I. Resnick (auth.) - A Probability Path-Birkhäuser Basel (2014).pdf` | 10,658,143 | 464 | Text; outline (Ch. 1–10, incl. 10.16 FTAP) |
| RES | Resnick, *A Probability Path — Solution Manual* (1998) | `D:/Livros/Matematica/Probabilidade/Probabilidade_Estatistica/Sidney Resnick - A probability path - Solution Manual (1998).pdf` | 1,529,581 | 93 | **Scan**; title page rendered and confirmed |
| **KP** | P. E. Kloeden, E. Platen, *Numerical Solution of Stochastic Differential Equations*, Springer 1992 (SMAP 23) | `D:/Livros/estudo Mercado/Estocasticos/[Stochastic Modelling and Applied Probability №23] Peter E. Kloeden, Eckhard Platen (auth.) - Numerical Solution of Stochastic Differential Equations (1992, Springer) [10.1007_978-3-662-12616-5] - libgen.li.pdf` | 39,389,085 | 666 | Scan with OCR text layer; contents pages read (Ch. 1–17). Book p. 345 (§10.3 Milstein) = PDF p. 378. |
| **GL** | P. Glasserman, *Monte Carlo Methods in Financial Engineering*, Springer 2003 | `D:/Livros/estudo Mercado/Estocasticos/Paul Glasserman - Monte Carlo Methods in Financial Engineering (Stochastic Modelling and Applied Probability) (v. 53) (2003, Springer) - libgen.li.pdf` | 6,176,011 | 599 | Text; outline (Ch. 3, Ch. 6 used). Identical copy in the quant repo. |
| **FH** | P. K. Friz, M. Hairer, *A Course on Rough Paths*, Universitext, Springer 2014 (1st ed.) | `D:/Livros/estudo Mercado/Advanced Math/[Universitext ] Peter K. Friz, Martin Hairer (auth.) - A Course on Rough Paths_ With an Introduction to Regularity Structures (2014, Springer) [10.1007_978-3-319-08332-2] - libgen.li.pdf` | 2,579,760 | 262 | Text; outline (Ch. 1–15) |
| **FV** | P. K. Friz, N. B. Victoir, *Multidimensional Stochastic Processes as Rough Paths*, CUP 2010 (CSAM 120) | `D:/Livros/estudo Mercado/Estocasticos/(Cambridge Studies in Advanced Mathematics) Peter K. Friz, Nicolas B. Victoir - Multidimensional Stochastic Processes as Rough Paths_ Theory and Applications-Cambridge University Press (2010).pdf` | 3,796,411 | 672 | Text; outline (Parts I–V, Ch. 1–20) |
| **BHOZ** | F. Biagini, Y. Hu, B. Øksendal, T. Zhang, *Stochastic Calculus for Fractional Brownian Motion and Applications*, Springer (preface Nov 2006) | `D:/Livros/downloads/(Probability and Its Applications) Francesca Biagini, Yaozhong Hu, Bernt Øksendal, Tusheng Zhang (auth.) - Stochastic Calculus for Fractional Brownian Motion and Applications -Springer-Verlag London (.pdf` | 3,182,365 | 327 | Text; contents pages read (Ch. 1–10, App. A–D; App. A = classical Malliavin calculus) |
| **PE** | S. Peng, *Nonlinear Expectations and Stochastic Calculus under Uncertainty*, Springer 2019 (PTSM 95) | `D:/Livros/downloads/(Probability Theory and Stochastic Modelling 95) Shige Peng - Nonlinear Expectations and Stochastic Calculus under Uncertainty_ with Robust CLT and G-Brownian Motion-Springer Berlin Heidelberg (2019).pdf` | 2,551,047 | 216 | Text; outline (Ch. 1–8, App. A–C) |
| **CON** | E. Chin, D. Nel, S. Ólafsson, *Problems and Solutions in Mathematical Finance, Vol. 1: Stochastic Calculus*, Wiley 2014 | `D:/Livros/Mercado/Economia/valuation/avançado/(The Wiley Finance Series) Eric Chin, Sverrir Olafsson, Dian Nel - Problems and Solutions in Mathematical Finance, Volume I_ Stochastic Calculus-Wiley (2014).pdf` | 4,552,898 | 398 | Text; outline (Ch. 1–5: probability, Wiener process, SDEs, change of measure, Poisson process; all with solutions) |
| CH | K. L. Chung, *A Course in Probability Theory*, 3rd ed., Academic Press 2001 | `D:/Livros/Matematica/Probabilidade/Probabilidade_Estatistica/Kai Lai Chung - A course in probability theory-Academic Press (2001).pdf` | 16,172,173 | 432 | **Scan**; copyright page rendered (2001/1974/1968). Chapter numbers not checked. Optional (a Karatzas G4153 text). |
| DO | G. Di Nunno, B. Øksendal (eds.), *Advanced Mathematical Methods for Finance*, Springer 2011 | `D:/Livros/Mercado/Economia/valuation/avançado/muito avançado/Beatrice Acciaio, Irina Penner (auth.), Giulia Di Nunno, Bernt Øksendal (eds.) - Advanced Mathematical Methods for Finance-Springer-Verlag Berlin Heidelberg (2011).pdf` | 3,754,232 | 546 | Text; contributed volume; chapters not mapped. Optional. |

Not copied, but checked: `D:/Livros/estudo Mercado/Advanced Math/[Springer Proceedings ...] Friz, Gatheral, Gulisashvili, Jacquier, Teichmann (eds.) - Large Deviations and Asymptotic Methods in Finance (2015)` (proceedings, out of scope);
Crépey, *Financial Modeling: A BSDE Perspective* (2013), at `D:/Livros/Mercado/Economia/financial-modeling/top10/` (BSDEs are out of scope; possible extension).

**Side finding for the quant repo.** Both on-disk "Shreve I" files are the 1997 CMU lecture notes (Shreve, Chalasani &
Jha, *Stochastic Calculus and Finance*, "shreve.dvi"), not the Springer book:
`D:/Livros/estudo Mercado/(Springer Finance) Steven E. Shreve - Stochastic Calculus for Finance I The Binomial Asset Pricing Model-Springer (2005).pdf` (349 pp.) and
`D:/Livros/estudo Mercado/Estocasticos/- Stochastic Calculus for Finance I The Binomial Asset Pricing Model-Springer.pdf` (348 pp.). This confirms the note already in the quant repo's `99_course_program.md`.

**Searched for and not found on disk** (filename and title searches over 8,038 PDF/DjVu/EPUB files in `D:/Livros`):
Revuz–Yor, Protter, Rogers–Williams, Williams *Probability with Martingales*, Durrett, Kallenberg, Billingsley,
Nualart, Delbaen–Schachermayer, Jacod–Shiryaev, Mörters–Peres. See Section 4.

---

## 3. The 16 units

Cadence: one unit per week (Karatzas G4153 ran 28 lectures in about 14 weeks; Iyer's 21-880 ran 24). Each unit has:
**goals**, **readings** (P = primary, S = supporting; section numbers from the PDFs), **proofs** (theorems to write
out in full, checked against the reading), a **lab** (Python, NumPy/SciPy, seeded, one pass/fail target), and the
**model-course lecture it mirrors**.

Lab conventions: `Labs/lab-NN-<slug>/`. A "3 SE" check means |estimate − exact| ≤ 3 Monte Carlo standard errors. An
order is estimated as the least-squares slope of log error against log step over ≥ 5 step sizes.

### Unit 01 — `measure-conditional-expectation`

- **Goals.** σ-algebras, π–λ and monotone class; Carathéodory extension; integral and convergence theorems; Lᵖ;
  uniform integrability and Vitali; product measure and Fubini; Radon–Nikodým; conditional expectation (L² projection,
  then L¹ extension) and its properties; conditional independence; regular conditional distributions; Kolmogorov
  extension (statement).
- **Readings.** P: SMIM Ch. 3–6, 8–14, 20, 22, 27. S: RE Ch. 1–6, 10.1–10.3 (+ RES); CI I.1–I.6, II.1–II.5, IV.1–IV.4;
  LG App. A1 (monotone class lemma, PDF p. 272); OK App. B–C.
- **Proofs.** Existence and uniqueness of E[X | 𝒢] (both routes); conditional dominated convergence and Jensen; Vitali
  (UI + convergence in probability ⇔ L¹ convergence).
- **Lab `lab-01-measure-conditional-expectation`.** For X = f(U), U ~ Unif[0,1], compute E[X | 𝓕ₙ] with 𝓕ₙ the dyadic
  σ-algebra. Targets: (a) orthogonality E[(X − E[X|𝓕ₙ])·Z] = 0 within 3 SE for 20 random 𝓕ₙ-measurable Z; (b) for
  Lipschitz f, the L² error has fitted slope −1 ± 0.1 in 2⁻ⁿ (martingale convergence preview); (c) the Gaussian-shift
  density dQ/dP has E_P[dQ/dP] = 1 within 3 SE.
- **Mirrors.** Karatzas G4153, L1 ("conditional expectations and probabilities; least-squares prediction") and Part II;
  CMU 21-880 (Geng 2017) §3.1; Columbia STAT GR6302 (Nutz 2024): "conditional distributions and expectations".

### Unit 02 — `discrete-martingales`

- **Goals.** Filtrations, stopping times, martingale transforms (the discrete stochastic integral); Doob decomposition;
  optional stopping (bounded and UI); upcrossing inequality; a.s. and Lᵖ convergence; Doob maximal and Lᵖ inequalities;
  UI martingales, closure, Lévy upward/downward theorems; backward martingales (SLLN); Azuma–Hoeffding; Burkholder's
  square-function inequality (statement).
- **Readings.** P: RE 10.4–10.15 (PDF pp. 365–427). S: CI V.1–V.4; SMIM Ch. 23–25; LG App. A2 (PDF p. 274); ST Ch. 2,
  4.1–4.3; KL 7.1–7.4.
- **Proofs.** Upcrossing inequality and convergence; Doob Lᵖ inequality; optional stopping for UI martingales.
- **Lab `lab-02-discrete-martingales`.** (a) Pólya urn fraction → Beta(1,1): KS test p > 0.01 with 10⁵ urns; (b)
  E[maxₖ≤ₙ Mₖ²] ≤ 4 E[Mₙ²] holds for 5 different martingales (zero violations beyond 3 SE); (c) the doubling strategy has
  E[M_τ] ≠ M₀ for unbounded τ, while every truncation τ ∧ N satisfies E[M_{τ∧N}] = M₀ within 3 SE; (d) the empirical
  tail never exceeds the Azuma bound on a grid of 50 thresholds.
- **Mirrors.** Karatzas G4153, L6–L13 (martingales, optional sampling, upcrossings, Burkholder–Gundy, Davis); Princeton
  MAT 486, Sep 18 (Azuma–Hoeffding).

### Unit 03 — `continuous-time-martingales`

- **Goals.** Usual conditions; progressive measurability; optional and stopping times, 𝓕_τ, hitting times; càdlàg
  modifications; continuous-time convergence and optional sampling; Doob inequalities; class D; Doob–Meyer
  decomposition; natural/predictable increasing processes; compensators (Poisson); M₂ and M₂ᶜ as Hilbert spaces.
- **Readings.** P: KS 1.1–1.4 (PDF pp. 24–52), 1.5 (PDF p. 53). S: LG 3.1–3.4 (PDF pp. 54–81); CI V.5, V.7; KL 7.1–7.4,
  8.2–8.3, 8.9; SP Ch. 5.
- **Proofs.** Optional sampling for right-continuous UI martingales (via the discrete case); Doob–Meyer for class D
  submartingales (KS Thm. 1.4.10).
- **Lab `lab-03-continuous-time-martingales`.** Poisson process N with rate λ (homogeneous and inhomogeneous).
  Targets: (a) E[(N_t − Λ_t)·1_A] = 0 within 3 SE for 10 events A ∈ 𝓕_s; (b) (N_t − Λ_t)² − Λ_t is a martingale
  (⟨M⟩ = Λ, compensator) while [M] = N, both within 3 SE; (c) at τ = inf{t : N_t = k} ∧ T, E[N_τ − Λ_τ] = 0 within 3 SE.
- **Mirrors.** CMU 21-880 (Iyer 2013) L1–L5; Karatzas G4153 L17–L19 (continuous-parameter processes, optional sampling,
  Doob–Meyer, brackets).

### Unit 04 — `brownian-constructions`

- **Goals.** Gaussian vectors, Gaussian spaces, white noise; Kolmogorov consistency; Kolmogorov–Čentsov continuity
  theorem; Lévy–Ciesielski (Schauder) construction; Wiener measure on C[0,∞); weak convergence, tightness, Donsker
  invariance principle; Brownian bridge; d-dimensional BM.
- **Readings.** P: LG 1.1–1.4, 2.1–2.2 (PDF pp. 15–41). S: KS 2.1–2.4 (PDF pp. 70–93); SP Ch. 2–4, 20 (simulation);
  ST Ch. 3, 5.4; CI VIII.8; AR Ch. 2, 3.3; free: Mörters–Peres 1.1–1.2.
- **Proofs.** Kolmogorov–Čentsov; uniform a.s. convergence of the Lévy–Ciesielski series; tightness criterion on C[0,1].
- **Lab `lab-04-brownian-constructions`.** Lévy–Ciesielski to level n. Targets: (a) max over a 64×64 grid of
  |Ĉov(W_s, W_t) − s∧t| < 10⁻² with 10⁵ paths; (b) the sup-norm gap between levels n and n+1 decays with fitted slope
  consistent with √(n 2⁻ⁿ) (log-log slope −0.5 ± 0.1 in 2ⁿ, after dividing by √n); (c) Donsker: KS distance between
  max of a scaled ±1 walk and the law of max₀≤t≤₁ W_t (= |N(0,1)|) decreases with fitted slope ≈ −0.5 in n.
- **Mirrors.** CMU 21-880 (Iyer 2013) L6–L7; Princeton MAT 486, Sep 23 – Oct 2 (Gaussian processes, Donsker); MIT
  18.676 (Le Gall Ch. 1–2).

### Unit 05 — `brownian-path-properties`

- **Goals.** Markov and strong Markov properties; Blumenthal 0-1 law; reflection principle and joint law of (W, M);
  passage times; BM on a half-line and an interval; zero set; nowhere differentiability; quadratic variation along
  refining partitions vs unbounded 2-variation; LIL; Lévy modulus of continuity; Hölder exponents.
- **Readings.** P: KS 2.5–2.9 (PDF pp. 94–150). S: LG 2.3–2.4 (PDF pp. 42–53); SP Ch. 6, 9–11 (+ SPS); ST Ch. 5;
  KL 3.3–3.10; CI VIII.2–VIII.4, VIII.7; free: Mörters–Peres Ch. 1–2.
- **Proofs.** Strong Markov property of BM; Paley–Wiener–Zygmund nowhere differentiability; a.s. convergence of the
  dyadic quadratic variation.
- **Lab `lab-05-brownian-path-properties`.** (a) Dyadic QV: Var(Σ(ΔW)²) = 2t²/n, fitted slope −1 ± 0.05; (b) first
  passage to level a from discretely monitored paths: bias in P(τ_a ≤ T) is O(√Δt), and shifting the barrier by
  β√Δt with β = −ζ(1/2)/√(2π) ≈ 0.5826 (Broadie–Glasserman–Kou; GL 6.4) removes the leading bias (residual error
  < 10% of uncorrected); the Brownian-bridge crossing correction matches the exact law (KS p > 0.01); (c) plot of
  W_t / √(2t log log t) on t up to 10⁸ with Brownian scaling.
- **Mirrors.** CMU 21-880 (Iyer 2013) L14–L16; Karatzas G4153 L26 (LIL, reflection).
- **Overlap note.** Quant Unit 03 simulated paths; here the theorems behind them.

### Unit 06 — `semimartingales-quadratic-variation`

- **Goals.** Finite-variation processes and Stieltjes integrals; continuous local martingales and localisation; a
  continuous FV local martingale is constant; existence of ⟨M⟩ as a limit in probability of sums of squares; brackets
  ⟨M,N⟩; Kunita–Watanabe inequality; L²-bounded martingales; continuous semimartingales and uniqueness of the
  decomposition; strict local martingales.
- **Readings.** P: LG Ch. 4 (4.1–4.5, PDF pp. 82–108). S: KS 1.5 (PDF pp. 53–69); KU 2.1–2.2 (scan, book pp. 43–56);
  KL 7.5–7.6, 8.1, 8.5; ST 7.4.
- **Proofs.** FV ∩ continuous local martingale ⇒ constant; existence and uniqueness of ⟨M⟩; Kunita–Watanabe.
- **Lab `lab-06-semimartingales-quadratic-variation`.** X_t = 1/|B_t|, B a 3-d BM started at |x| = 1 (inverse
  Bessel(3), a strict local martingale). Targets: (a) Monte Carlo E[X_t] matches the closed form
  (1/|x|)(2Φ(|x|/√t) − 1) within 1% relative error at t ∈ {0.5, 1, 2, 5}, which is strictly decreasing, so X is not a
  martingale; (b) realised Σ(ΔX)² converges to ∫X⁴ ds (the bracket) along refining partitions, L¹ error slope −0.5 ± 0.1.
  The closed form is to be derived in the unit, not taken on trust.
- **Mirrors.** CMU 21-880 (Iyer 2013) L5 (local martingales, completeness of M₂ᶜ, QV); Karatzas G4153 L19–L21; MIT
  18.676 (Le Gall Ch. 4).

### Unit 07 — `stochastic-integration`

- **Goals.** Integral for elementary processes; isometry onto H²; progressive integrands in L²(M); extension to
  continuous local martingales and semimartingales; the characterisation ⟨H·M, N⟩ = H·⟨M,N⟩; associativity and
  stopping; the stochastic dominated convergence theorem; left-point Riemann sums; Stratonovich integral and conversion.
- **Readings.** P: LG 5.1 (PDF pp. 109–124). S: KS 3.2 (PDF pp. 152–170); SP Ch. 14–15; ST Ch. 6–7; OK 3.1–3.3
  (PDF pp. 52–73); KU 2.3 (scan); FH 5.1–5.2 (rough-path view, optional).
- **Proofs.** Isometry and extension; characterisation via brackets; stochastic DCT.
- **Lab `lab-07-stochastic-integration`.** ∫₀¹ W dW by left, midpoint and right sums. Targets: limits (W₁² − 1)/2,
  W₁²/2 and (W₁² + 1)/2 respectively, with L² error slope −0.5 ± 0.05 in n; Itô isometry E[(H·W)_T²] = E∫H² dt within
  3 SE for H_t = sin(W_t)·1_{t ≤ τ}, with τ a hitting time.
- **Mirrors.** CMU 21-880 (Iyer 2013) L8–L10, L12 (Stratonovich); Karatzas G4153 L22; Princeton MAT 486, Oct 6–16.

### Unit 08 — `ito-formula-levy-bdg`

- **Goals.** Multidimensional Itô formula for continuous semimartingales; stochastic exponential ℰ(M); Lévy's
  characterisation of BM; Dambis–Dubins–Schwarz time change (Knight's theorem, statement); Burkholder–Davis–Gundy for
  all p > 0 (continuous case); Bessel processes, recurrence and transience.
- **Readings.** P: LG 5.2–5.3 (PDF pp. 125–138). S: KS 3.3–3.4.C (PDF pp. 171–202); ST Ch. 8, 12.4–12.5; KL 8.6;
  AR 5.4, 6.2–6.3; SP Ch. 16–17.
- **Proofs.** Itô's formula; Lévy's characterisation via exponential martingales; BDG (Itô + Doob for p ≥ 2, then
  Lenglart / good-λ for p < 2).
- **Lab `lab-08-ito-formula-levy-bdg`.** (a) BDG ratios R_p = E[sup_{t≤T}|M_t|ᵖ] / E[⟨M⟩_T^{p/2}] for 4 local martingales
  and p ∈ {0.5, 1, 2, 4}: for p = 2, 1 ≤ R₂ ≤ 4 within 3 SE (Doob); all ratios bounded uniformly across the 4 examples;
  (b) DDS: M = ∫σ(s, W) dW time-changed by the inverse of ⟨M⟩ gives increments N(0, Δ) (KS p > 0.01) with lag-1
  autocorrelation within ±3/√n; (c) Itô's formula checked pathwise: f(X_T) − f(X_0) − ∫f′dX − ½∫f″d⟨X⟩ → 0 in L², slope
  −0.5 ± 0.1.
- **Mirrors.** Karatzas G4153 L21 (Burkholder–Gundy, time-changed BM), L23 (Lévy); CMU 21-880 (Geng 2017) §3.5 (BDG,
  Lévy, DDS); CMU 21-880 (Iyer 2013) L10–L11.

### Unit 09 — `representation-girsanov`

- **Goals.** Martingale representation in the Brownian filtration; Clark–Ocone (statement; proof deferred to Unit 15a);
  Girsanov for continuous local martingales; Novikov and Kazamaki criteria; strict-local-martingale densities;
  Cameron–Martin; BM with drift and its passage times; weak existence by Girsanov (link to Unit 10).
- **Readings.** P: LG 5.4–5.6 (PDF pp. 139–162). S: KS 3.4.D–E, 3.5 (PDF pp. 203–223); ST Ch. 12–13; OK 4.3, 8.6;
  AR Ch. 9; KL 10.1–10.4; AP 5.1–5.3 (jump case, preview). Exercises: CON Ch. 4 (change of measure, with solutions).
- **Proofs.** Girsanov; Novikov ⇒ ℰ is a UI martingale; representation via density of exponentials in L².
- **Lab `lab-09-representation-girsanov`.** (a) Importance sampling for P(max_{t≤1} W_t > a) with a Girsanov drift:
  matches 2(1 − Φ(a)) within 3 SE and variance-reduction factor > 100 at a = 4; (b) E[Z_T] = 1 within 3 SE for the
  Beneš-condition density with θ(x) = x, vs E[Z_T] < 1 (matching the Unit 06 closed form) for the density |x|/|B_T| in
  3-d; (c) representation of F = W_T³: integrand H_t = 3(W_t² + T − t), and F − E F − Σ H Δ W → 0 in L² with slope
  −0.5 ± 0.1.
- **Mirrors.** CMU 21-880 (Iyer 2013) L12–L13, L17–L18; Karatzas G4153 L24–L25; Karatzas G8263/G7260 (Clark–Ocone).

### Unit 10 — `sde-strong-weak-solutions`

- **Goals.** Strong solutions under Lipschitz conditions (Picard, Gronwall, moments); weak solutions, uniqueness in
  law vs pathwise uniqueness; Tanaka's example; Yamada–Watanabe theorem (weak existence + pathwise uniqueness ⇒
  strong) and the Hölder-½ criterion (CIR, squared Bessel); comparison theorem; Feller's test for explosions; linear
  SDEs and Gauss–Markov processes; Engelbert–Schmidt (survey); stochastic flows (survey).
- **Readings.** P: KS 5.1–5.3 (PDF pp. 304–333), 5.5–5.6 (PDF pp. 352–385). S: LG 8.1–8.2, 8.4 (PDF pp. 221–231,
  237–245); OK 5.1–5.3 (PDF pp. 95–114); KL 5.4, 5.7, 6.6; KU 3.4, Ch. 4 (scan; flows); AR 7.5; KP 4.5–4.7.
- **Proofs.** Itô existence and uniqueness; Yamada–Watanabe pathwise uniqueness for Hölder-½ diffusion coefficients;
  non-existence of a strong solution in Tanaka's example.
- **Lab `lab-10-sde-strong-weak-solutions` (strong/weak orders, Milstein, exact simulation).** (a) GBM with exact
  solution: Euler–Maruyama strong order 0.5 ± 0.05, Milstein strong order 1.0 ± 0.05, Euler weak order 1.0 ± 0.1
  (KP 9.6–9.7, 10.2–10.3, 14.1); (b) CIR: exact transition (scaled non-central χ²; GL 3.4) vs full-truncation Euler,
  weak error for f(x) = e⁻ˣ with fitted slope ≥ 0.9 when 2κθ ≥ σ²; (c) comparison theorem: zero ordering violations
  in 10⁵ coupled paths; (d) Tanaka: X and −X both weak solutions of dX = sgn(X) dW (same law, KS p > 0.01), while the
  driving W cannot be recovered pathwise from |X| alone (demonstrate with a coupling).
- **Mirrors.** CMU 21-880 (Iyer 2013) L19–L20; CMU 21-880 (Geng 2017) §3.6 (Yamada–Watanabe, comparison, Bessel);
  Princeton MAT 486, Nov 4–13 (strong solutions, KS 5.2; weak solutions, KS 5.3); Karatzas G8263 ("Itô–Doeblin theory").
- **Overlap note.** Quant Unit 05 used Euler for pricing; here the orders are proved (KP Ch. 9–10) and measured.

### Unit 11 — `markov-generators-martingale-problem`

- **Goals.** Transition kernels and semigroups; Feller semigroups and processes; generator and resolvent;
  Hille–Yosida (statement); Dynkin's formula; strong Markov property of Feller processes; the Stroock–Varadhan
  martingale problem, well-posedness ⇒ strong Markov; equivalence of weak SDE solutions and martingale problems; SDE
  solutions as Markov processes; one-dimensional diffusions: scale, speed, boundary classification.
- **Readings.** P: LG Ch. 6 (PDF pp. 163–196), 8.3 (PDF pp. 232–236); KS 5.4 (PDF pp. 334–351). S: OK 7.1–7.5,
  8.3–8.5 (PDF pp. 145–191); CI IX.1–IX.2; AP 3.1–3.3 (Lévy generators); SP Ch. 6–7, 19; KL 6.1–6.9.
- **Proofs.** Dynkin's formula; martingale-problem solution ⇔ weak solution (KS 5.4.B); Feller ⇒ càdlàg modification
  and strong Markov (LG 6.3–6.4).
- **Lab `lab-11-markov-generators-martingale-problem` (exact simulation).** (a) (P_h f − f)/h → Af for OU (exact
  Gaussian transition) and CIR (exact non-central χ²), error slope 1 ± 0.1 in h; (b) the stationary law from the speed
  measure matches a long exact-simulation run (KS p > 0.01); (c) P(hit a before b) from the scale function matches
  Monte Carlo within 3 SE.
- **Mirrors.** CMU 21-880 (Iyer 2013) L21–L22; Columbia STAT GR6302 (Nutz 2024), "introduction to Markov processes,
  diffusions"; Oxford C8.2 2020-21 synopsis (generators, Hille–Yosida, martingale problems, speed and scale; search
  only); MIT 18.676 (Le Gall Ch. 6).

### Unit 12 — `pde-feynman-kac-kolmogorov`

- **Goals.** Heat equation and Tychonoff uniqueness; harmonic functions; the Dirichlet problem, regular boundary
  points; Poisson kernel; Kolmogorov backward and forward (Fokker–Planck) equations; Feynman–Kac with potential and
  killing (multi-dimensional and the one-dimensional KS 4.4.B form); Cauchy problem (KS 5.7); recurrence and
  transience; arcsine law via Feynman–Kac.
- **Readings.** P: KS 4.1–4.4 (PDF pp. 262–303), 5.7 (PDF pp. 386–393). S: LG Ch. 7 (PDF pp. 197–220); OK 8.1–8.2,
  9.1–9.3 (PDF pp. 171–178, 211–241); SP Ch. 8; ST Ch. 11, 15; AR 6.4, 8.3–8.4; KL 5.8, 6.2.
- **Proofs.** Feynman–Kac under polynomial growth; probabilistic solution of the Dirichlet problem and the
  regular-point criterion (Poincaré cone condition).
- **Lab `lab-12-pde-feynman-kac-kolmogorov`.** (a) Walk-on-spheres for the Dirichlet problem on the unit disk vs
  Poisson-kernel quadrature: error < 10⁻² with ε-shell bias O(ε) (fitted slope 1 ± 0.2); (b) u(t,x) = E_x[exp(−∫₀ᵗ V(W_s)
  ds) g(W_t)] with V(x) = x²/2 vs a Crank–Nicolson solution: max error < 10⁻³; (c) occupation time of (0,∞) up to 1
  follows the arcsine law (KS p > 0.01).
- **Mirrors.** CMU 21-880 (Iyer 2013) L23–L24; Karatzas G4153 L27–L28; Princeton MAT 486, Nov 23 (Dirichlet problem).
- **Overlap note.** Quant Unit 05 used Feynman–Kac to price; here existence, uniqueness and boundary regularity.

### Unit 13 — `local-time-tanaka`

- **Goals.** Tanaka's formula; semimartingale local time Lᵃ; continuity in a; occupation-times formula; Itô–Tanaka
  (Meyer) formula for convex functions; Skorokhod reflection and reflected BM; Lévy's theorem (|W|, L) ~ (M − W, M);
  approximations of local time (ε-occupation, downcrossings); Engelbert–Schmidt (optional); excursions and Ray–Knight
  (survey).
- **Readings.** P: LG Ch. 9 (PDF pp. 246–270). S: KS 3.6–3.7 (PDF pp. 224–261), 6.2–6.4 (survey, PDF pp. 423–459);
  AR 5.6; KL 8.7; CI VIII.5–VIII.6.
- **Proofs.** Tanaka's formula; the occupation-times formula; Lévy's theorem via the Skorokhod lemma.
- **Lab `lab-13-local-time-tanaka`.** L¹₀ estimated three ways on 2¹⁶-step paths (ε-occupation (1/2ε)∫1_{|W|<ε} ds,
  ε × downcrossings, Tanaka |W_t| − ∫sgn(W) dW): pairwise agreement within 2% in mean and convergence as the grid refines
  (report the fitted rate); Lévy: KS test L_t vs M_t, p > 0.01; occupation formula ∫₀ᵗ f(W_s) ds = ∫f(a)L_tᵃ da within
  1% for 3 test functions.
- **Mirrors.** Princeton MAT 486, Nov 11 ("Local times and Tanaka's formula", KS 3.7); CMU 21-880 (Geng 2017) §3.5
  (local times; Lévy's theorem for Brownian local time); Karatzas G7260 (Ray–Knight); Stanford MATH 237 catalog
  ("local time for semi-martingales and the theory of Brownian local time").

### Unit 14 — `levy-processes-jump-sdes`

- **Goals.** Infinite divisibility and Lévy–Khintchine; Poisson random measures and Poisson integrals; Lévy–Itô
  decomposition; subordinators and subordination; stable processes; Lévy processes as Markov processes (generator)
  and semimartingales; integration against compensated Poisson random measures; Itô's formula with jumps;
  Doléans-Dade exponential; change of measure for Lévy processes; SDEs with jumps; outlook on general semimartingales
  (Protter, Jacod–Shiryaev; survey).
- **Readings.** P: AP 1.2–1.4, 2.1–2.6, 4.1–4.4, 5.1–5.2, 6.2 (book pp.; PDF = book + 24). S: CI VI.1–VI.5, VII.1–VII.7;
  KL 8.8–8.14, 9.1–9.7, 10.5; KS 6.2.B–C (Poisson random measures, subordinators); AP 3.3 (generators); CON Ch. 5
  (Poisson process problems).
- **Proofs.** Lévy–Itô decomposition (L²-martingale argument); Itô's formula for Lévy-type integrals.
- **Lab `lab-14-levy-processes-jump-sdes`.** (a) Exact simulation of variance gamma (gamma subordination) and NIG
  (inverse-Gaussian subordination): empirical characteristic function equals the Lévy–Khintchine exponent within 3 SE
  on 20 values of u; (b) small-jump truncation of a CGMY/tempered-stable process: replacing jumps < ε by a Gaussian
  (Asmussen–Rosiński) cuts the KS distance to the reference law, vs dropping them; (c) Euler for a jump SDE with a known
  mean: weak order 1 ± 0.15.
- **Mirrors.** Karatzas G7260, "Special Topics: Lévy processes" (topic only); Columbia GU4156 catalog has no jumps.
  **No verified Ivy weekly lecture**; the unit is book-driven (AP, CI).
- **Overlap note.** Quant Unit 15 priced with jumps; here the structure theory.

### Unit 15 — `frontiers-malliavin-rough-fbm-g`

Optional menu: pick **two** of (a)–(d) and spend half a unit on each.

- **(a) Malliavin calculus.** Wiener chaos, Malliavin derivative, Skorokhod integral, Clark–Ocone, integration by
  parts. Readings: BHOZ App. A (A.1–A.3, book pp. 273 ff.); Hairer, *Advanced Stochastic Analysis* notes (free, §5 ff.);
  FH 11.3; FV Ch. 20. Missing: Nualart. Lab: digital-option Delta by Malliavin weight vs pathwise-smoothed vs finite
  difference; all agree within 3 SE and the Malliavin estimator has no bump bias.
- **(b) Rough paths.** p-variation, Young integration, Lévy area, controlled rough paths, Itô vs Stratonovich lifts,
  Wong–Zakai, Davie's scheme. Readings: FH Ch. 1–5, 8–9 (on disk, 1st ed.; 2nd ed. free); FV Ch. 1–10, 13–14, 17.
  Lab: piecewise-linear (Wong–Zakai) approximations converge to the Stratonovich solution (fitted slope ≈ 0.5); in a
  2-d non-commutative example, Milstein with simulated Lévy area reaches strong order 1.0 ± 0.1 and without it 0.5.
- **(c) Fractional BM.** Covariance, self-similarity, long-range dependence, not a semimartingale for H ≠ ½, Wiener
  integrals, pathwise integrals for H > ½, fBm in finance (arbitrage). Readings: BHOZ 1.1–1.9, 2.1, 5.1–5.3, 7.1–7.4,
  App. C (Hurst estimation); FH 10.3. Lab: exact fBm by Davies–Harte circulant embedding (covariance error < 10⁻²);
  Hurst estimated by discrete variations within ±0.02 for H ∈ {0.3, 0.5, 0.7}; realised quadratic variation → 0
  (H > ½) or → ∞ (H < ½).
- **(d) G-expectation.** Sublinear expectations, G-normal law, G-Brownian motion, G-Itô calculus, robust CLT,
  volatility uncertainty. Readings: PE Ch. 1–3 (PDF pp. 16–99), Ch. 6, App. C (viscosity solutions). Lab: the
  G-heat equation u_t = G(u_xx) by finite differences: for convex payoffs it equals the constant-σ_max solution, for
  non-convex payoffs it is strictly larger than both constant-σ solutions (difference > 10 × discretisation error).
- **Mirrors.** No Ivy course with a public schedule covers these. Karatzas G7260/G8263 list Clark–Ocone; Hairer's notes
  are course notes (EPFL / Imperial; course and term not verified).

### Unit 16 — `arbitrage-ftap`

- **Goals.** Finite-Ω FTAP (Harrison–Pliska) by separating hyperplanes; Dalang–Morton–Willinger (statement);
  Kreps–Yan; continuous time: admissible strategies, doubling-strategy arbitrage, NFLVR ⇔ equivalent (σ-)martingale
  measure (Delbaen–Schachermayer, survey level); completeness ⇔ martingale representation (Unit 09); strict local
  martingales and bubbles; superreplication and optional decomposition (statement).
- **Readings.** P: RE 10.16 "Fundamental Theorems of Mathematical Finance" (PDF pp. 428–453); ST Ch. 14 (PDF pp.
  245–274). S: OK 12.1–12.3 (PDF pp. 298–342); KS 5.8 (PDF pp. 394–421); KL 11.1–11.3; AR 10.3, 10.6;
  Delbaen–Schachermayer 1997 summary (free, see Section 4). Missing: Delbaen–Schachermayer, *The Mathematics of
  Arbitrage*.
- **Proofs.** Harrison–Pliska (finite Ω); a doubling strategy in the Black–Scholes market gives arbitrage without an
  admissibility bound.
- **Lab `lab-16-arbitrage-ftap`.** (a) LP solver for random one-period multinomial markets: returns either an EMM Q > 0
  with |E_Q[ΔS]| < 10⁻¹⁰ or an arbitrage portfolio (payoff ≥ 0, > 0 somewhere), with the certificate checked
  independently, on 1,000 random markets; (b) continuous-time doubling strategy: gains reach 1 by time T with
  probability → 1, while the running minimum of wealth is unbounded below (report its empirical quantiles); (c) bubble:
  with S the inverse Bessel(3) from Unit 06 as a Q-price, E_Q[S_T] < S_0 and put–call parity fails by the amount
  predicted by the closed form.
- **Mirrors.** Karatzas G4153 L8 ("fundamental theorem of asset pricing"); Karatzas W6505 weeks 1–4 and 8 (arbitrage,
  completeness); Karatzas G7260 ("Mathematical Finance: … Arbitrage, Completeness").

### Unit × book summary

| # | Slug | Primary | Supporting | Mirrors |
|---|---|---|---|---|
| 01 | `measure-conditional-expectation` | SMIM 3–14, 20, 22, 27 | RE 1–6, 10.1–10.3; CI I, II, IV | G4153 L1; Geng §3.1 |
| 02 | `discrete-martingales` | RE 10.4–10.15 | CI V.1–V.4; SMIM 23–25; LG A2; ST 2, 4 | G4153 L6–L13; MAT 486 Sep 18 |
| 03 | `continuous-time-martingales` | KS 1.1–1.5 | LG 3; CI V.5, V.7; KL 7, 8.2–8.3 | Iyer L1–L5; G4153 L17–L19 |
| 04 | `brownian-constructions` | LG 1, 2.1–2.2 | KS 2.1–2.4; SP 2–4, 20; ST 3 | Iyer L6–L7; MAT 486 Sep 23–Oct 2 |
| 05 | `brownian-path-properties` | KS 2.5–2.9 | LG 2.3–2.4; SP 6, 9–11; ST 5; GL 6.4 | Iyer L14–L16; G4153 L26 |
| 06 | `semimartingales-quadratic-variation` | LG 4 | KS 1.5; KU 2.1–2.2; KL 7.5–7.6, 8.1, 8.5 | Iyer L5; G4153 L19–L21 |
| 07 | `stochastic-integration` | LG 5.1 | KS 3.2; SP 14–15; ST 6–7; OK 3 | Iyer L8–L10; G4153 L22 |
| 08 | `ito-formula-levy-bdg` | LG 5.2–5.3 | KS 3.3–3.4.C; ST 8, 12.4–12.5 | G4153 L21, L23; Geng §3.5 |
| 09 | `representation-girsanov` | LG 5.4–5.6 | KS 3.4.D–3.5; ST 12–13; OK 4.3, 8.6 | Iyer L12–L13, L17–L18; G4153 L24–L25 |
| 10 | `sde-strong-weak-solutions` | KS 5.1–5.3, 5.5–5.6 | LG 8.1–8.2, 8.4; OK 5; KP 4, 9–10, 14; GL 3.4 | Iyer L19–L20; Geng §3.6; MAT 486 Nov 4–13 |
| 11 | `markov-generators-martingale-problem` | LG 6, 8.3; KS 5.4 | OK 7–8; CI IX; AP 3 | Iyer L21–L22; GR6302; Oxford C8.2 |
| 12 | `pde-feynman-kac-kolmogorov` | KS 4.1–4.4, 5.7 | LG 7; OK 8–9; SP 8; ST 11, 15 | Iyer L23–L24; G4153 L27–L28 |
| 13 | `local-time-tanaka` | LG 9 | KS 3.6–3.7, 6.2–6.4; KL 8.7; CI VIII.5–6 | MAT 486 Nov 11; Geng §3.5 |
| 14 | `levy-processes-jump-sdes` | AP 1–2, 4–6 | CI VI–VII; KL 8.8–8.14, 9; KS 6.2 | G7260 (topic only) |
| 15 | `frontiers-malliavin-rough-fbm-g` | BHOZ; FH; PE | FV; Hairer notes | none verified |
| 16 | `arbitrage-ftap` | RE 10.16; ST 14 | OK 12; KS 5.8; DS 1997 summary | G4153 L8; W6505 |

---

## 4. Important books not on disk

"Free" is marked **Yes** only where the PDF was fetched and identified. "No" means no legal free copy is known; I did
not search for one for every title.

| Book | Role in this course | Free? | Where |
|---|---|---|---|
| D. Revuz, M. Yor, *Continuous Martingales and Brownian Motion*, 3rd ed. (Springer, 1999) | The standard advanced reference (Karatzas G7260, MIT 18.676, CMU): local time, excursions, Ray–Knight, Bessel | No | — |
| L. C. G. Rogers, D. Williams, *Diffusions, Markov Processes and Martingales*, Vols. 1–2 (CUP) | Vol. 2 (Itô calculus) is a Karatzas G7260 text; general theory, martingale problems | No | — |
| P. Protter, *Stochastic Integration and Differential Equations*, 2nd ed. (Springer, 2004) | General (càdlàg) semimartingale integration for Unit 14's outlook | No | — |
| D. Williams, *Probability with Martingales* (CUP, 1991) | Karatzas G4153 text; Units 01–02 | No | — |
| R. Durrett, *Probability: Theory and Examples*, 5th ed. | Princeton MAT 486 text; Cornell MATH 6720; Units 01–02, 04–05 | **Yes**: "Version 5, January 11, 2019", 490 pp., verified | <https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf> (index page <https://sites.math.duke.edu/~rtd/PTE/pte.html>) |
| O. Kallenberg, *Foundations of Modern Probability* (Springer; 2nd ed. 2002 is the MIT 18.676 main reference) | Encyclopaedic reference for every unit | No | — |
| P. Billingsley, *Probability and Measure*; *Convergence of Probability Measures* (Wiley) | Measure theory (U01), weak convergence and Donsker (U04) | No | — |
| P. Mörters, Y. Peres, *Brownian Motion* (CUP, 2010) | Path properties, Hausdorff dimension, Skorokhod embedding (U04–U05) | **Yes**: author-hosted PDF, 413 pp., title page verified | <https://www.mi.uni-koeln.de/~moerters/book/book.pdf> |
| D. Nualart, *The Malliavin Calculus and Related Topics*, 2nd ed. (Springer, 2006) | Main Malliavin text (U15a) | No. Free alternative: M. Hairer, *Advanced Stochastic Analysis* (Malliavin calculus and Hörmander's theorem), dated May 9, 2026, 82 pp., verified | <https://www.hairer.org/notes/Malliavin.pdf> |
| F. Delbaen, W. Schachermayer, *The Mathematics of Arbitrage* (Springer, 2006) | FTAP / NFLVR (U16) | No. Free alternative: Delbaen–Schachermayer, "Non-Arbitrage and the Fundamental Theorem of Asset Pricing: Summary of Main Results" (Proc. Symposia in Applied Mathematics, 1997), 10 pp., verified | <https://www.mat.univie.ac.at/~schachermayer/pubs/preprnts/prpr0094.pdf>; DS94 (Math. Ann. 300, 463–520) record: <https://eudml.org/doc/165264> (search only) |
| J. Jacod, A. N. Shiryaev, *Limit Theorems for Stochastic Processes*, 2nd ed. (Springer, 2003) | General semimartingales, characteristics (U14 outlook) | No | — |
| P. K. Friz, M. Hairer, *A Course on Rough Paths*, **2nd ed.** (Springer, 2020) | Updated U15b text (1st ed. 2014 is on disk) | **Yes**: author-hosted "March 2020, last update March 3, 2024", 360 pp., verified | <https://www.hairer.org/notes/RoughPaths.pdf> |
| R. van Handel, *Stochastic Calculus, Filtering, and Stochastic Control* (Caltech ACM 217 notes, May 2007) | Readable measure-theoretic companion for U01–U12 | **Yes**: 265 pp., verified | <https://web.math.princeton.edu/~rvan/acm217/ACM217.pdf> |
| A. Eberle, Bonn lecture notes (*Introduction to Stochastic Analysis* 2018/19; *Stochastic Analysis* 2019, incl. Lévy processes) | Free companion for U06–U14 | Yes per search; **PDFs not opened** | <https://wt.iam.uni-bonn.de/fileadmin/WT/Inhalt/people/Andreas_Eberle/IntroStoAn1819/IntroStochAnalysis201819.pdf>; <https://wt.iam.uni-bonn.de/fileadmin/WT/Inhalt/people/Andreas_Eberle/StoAn_19/StochasticAnalysis2019.pdf> |
| K. Sato, *Lévy Processes and Infinitely Divisible Distributions* (CUP) | Lévy structure theory (U14) | No | — |
| D. W. Stroock, S. R. S. Varadhan, *Multidimensional Diffusion Processes* (Springer) | Martingale problem (U11) | No | — |
| R. F. Bass, *Stochastic Processes* (CUP, 2011) | Cornell MATH 6720 text (search only); concise U03–U13 | No | — |
| D. Applebaum, *Lévy Processes and Stochastic Calculus*, **2nd ed.** (CUP, 2009) | The on-disk copy is the 1st ed. (2004); the 2nd adds material | No | — |

---

## 5. What could not be verified

- No public week-by-week syllabus for a current (2025–26) Columbia stochastic-analysis course. The STAT GR6302 Spring
  2026 section page says "Section removed"; GU4156 (Spring 2025) and GR6302 (Spring 2024) are catalog descriptions only.
- Karatzas G4153: the document is dated Spring 2004, while the teaching page labels it "Spring 2008".
- Princeton ORF 527/551, Brown APMA 2640/2650, Cornell MATH 7740, Harvard, Yale, Penn, ETH: no syllabus found.
- Cornell MATH 6720 (Levine 2018), Cambridge Part III (Tehranchi 2025-26), Oxford C8.2 synopsis, MIT 18.676 Spring 2025
  (Sky Cao): search snippets only. Cambridge Bauerschmidt 2020 page: fetch failed (TLS certificate error).
- Princeton MAT 486 "KS" readings are ambiguous between Koralov–Sinai and Karatzas–Shreve (see 1.2).
- MIT 18.676 problem sets and schedules sit on Canvas (not public).
- Unit 06 closed form for E[1/|B_t|] in 3-d and the BGK constant in Unit 05 are standard results quoted from memory;
  each lab must derive or cite them (GL 6.4 for BGK) before using them as the pass/fail reference.
- Chung (scan) and Di Nunno–Øksendal: chapter numbers not mapped.

## 6. Books to copy into `stochastic-calculus-advanced/Livros/`

Core (21 files: 19 books + 2 solution manuals):

```
D:/Livros/downloads/(Graduate Texts in Mathematics) Jean-François Le Gall - Brownian Motion, Martingales, and Stochastic Calculus-Springer (2016).pdf
D:/Livros/downloads/(Graduate texts in mathematics volume 113) Ioannis Karatzas, Steven E. Shreve - Brownian Motion and Stochastic Calculus, 2nd Edition-Springer (1996).pdf
D:/Livros/downloads/(Universitext) Bernt Øksendal - Stochastic Differential Equations_ An Introduction with Applications-Springer-Verlag (2013).pdf
D:/Livros/estudo Mercado/Estocasticos/(Stochastic Modelling and Applied Probability 45) J. Michael Steele - Stochastic Calculus and Financial Applications (Stochastic Modelling and Applied Probability 45)  -Springer (2000).pdf
D:/Livros/estudo Mercado/Estocasticos/Fima C Klebaner - Introduction To Stochastic Calculus With Applications (3Rd Edition)-Icp (2012).pdf
D:/Livros/estudo Mercado/Estocasticos/Louis-Pierre Arguin - A First Course in Stochastic Calculus (2021, American Mathematical Society) - libgen.li.pdf
D:/Livros/estudo Mercado/Estocasticos/(Cambridge studies in advanced mathematics 93) David Applebaum - Levy processes and stochastic calculus-Cambridge University Press (2004).pdf
D:/Livros/Matematica/(Cambridge Studies in Advanced Mathematics) Hiroshi Kunita - Stochastic Flows and Stochastic Differential Equations-Cambridge University Press (1997).pdf
D:/Livros/analysis/Ren L. Schilling - Measures, Integrals and Martingales (2017, Cambridge University Press) - libgen.li.pdf
D:/Livros/estudo Mercado/Estocasticos/Rene L. Schilling, Lothar Partzsch, Bjorn Bottcher - Brownian Motion_ An Introduction to Stochastic Process (2012, Walter de Gruyter & Co) - libgen.li.pdf
D:/Livros/estudo Mercado/Estocasticos/Rene Schilling - Brownian Motion An Introduction to Stochastic Processes Solutions Manual and Corrections (2013) - libgen.li.pdf
D:/Livros/estudo Mercado/Estocasticos/(Graduate Texts in Mathematics 261) Erhan Çinlar (auth.) - Probability and Stochastics-Springer-Verlag New York (2011).pdf
D:/Livros/Matematica/Probabilidade/Probabilidade_Estatistica/(Modern Birkhäuser Classics) Sidney I. Resnick (auth.) - A Probability Path-Birkhäuser Basel (2014).pdf
D:/Livros/Matematica/Probabilidade/Probabilidade_Estatistica/Sidney Resnick - A probability path - Solution Manual (1998).pdf
D:/Livros/estudo Mercado/Estocasticos/[Stochastic Modelling and Applied Probability №23] Peter E. Kloeden, Eckhard Platen (auth.) - Numerical Solution of Stochastic Differential Equations (1992, Springer) [10.1007_978-3-662-12616-5] - libgen.li.pdf
D:/Livros/estudo Mercado/Estocasticos/Paul Glasserman - Monte Carlo Methods in Financial Engineering (Stochastic Modelling and Applied Probability) (v. 53) (2003, Springer) - libgen.li.pdf
D:/Livros/estudo Mercado/Advanced Math/[Universitext ] Peter K. Friz, Martin Hairer (auth.) - A Course on Rough Paths_ With an Introduction to Regularity Structures (2014, Springer) [10.1007_978-3-319-08332-2] - libgen.li.pdf
D:/Livros/estudo Mercado/Estocasticos/(Cambridge Studies in Advanced Mathematics) Peter K. Friz, Nicolas B. Victoir - Multidimensional Stochastic Processes as Rough Paths_ Theory and Applications-Cambridge University Press (2010).pdf
D:/Livros/downloads/(Probability and Its Applications) Francesca Biagini, Yaozhong Hu, Bernt Øksendal, Tusheng Zhang (auth.) - Stochastic Calculus for Fractional Brownian Motion and Applications -Springer-Verlag London (.pdf
D:/Livros/downloads/(Probability Theory and Stochastic Modelling 95) Shige Peng - Nonlinear Expectations and Stochastic Calculus under Uncertainty_ with Robust CLT and G-Brownian Motion-Springer Berlin Heidelberg (2019).pdf
D:/Livros/Mercado/Economia/valuation/avançado/(The Wiley Finance Series) Eric Chin, Sverrir Olafsson, Dian Nel - Problems and Solutions in Mathematical Finance, Volume I_ Stochastic Calculus-Wiley (2014).pdf
```

Optional: Chung (scan) and Di Nunno–Øksendal (paths in Section 2).
KS, OK, ST, KL, AR and GL also exist byte-identical in `D:/Documents/Git/Github/stochastic-calculus-quant/Livros/`.
Free downloads to add: Durrett PTE5, Mörters–Peres, van Handel, Friz–Hairer 2nd ed., Hairer Malliavin notes,
Delbaen–Schachermayer 1997 summary (URLs in Section 4).

## Sources

- Karatzas teaching page and syllabi: <https://www.math.columbia.edu/~ik/>, <https://www.math.columbia.edu/~ik/G4153.rtf>, <https://www.math.columbia.edu/~ik/G7260.pdf>, <https://www.math.columbia.edu/~ik/G8263.rtf>, <https://www.math.columbia.edu/~ik/W6505.html>, <https://www.math.columbia.edu/~ik/W6501.rtf>
- Columbia catalog: <https://doc.sis.columbia.edu/subj/MATH/W4156-20251-001/>, <http://doc.sis.columbia.edu/subj/STAT/G6302-20241-001/>, <https://doc.sis.columbia.edu/subj/STAT/G6302-20261-001/>
- Princeton: <https://web.math.princeton.edu/~asly/MAT486/MAT486.html>, <https://erebrova.github.io/ORF526_Syllabus.pdf>
- Cornell: <https://pi.math.cornell.edu/~levine/6720/6720-syllabus-2018.pdf>
- CMU: <https://www.math.cmu.edu/~gautam/teaching/2013-14/880-scalc/pdfs/schedule.pdf>, <https://www.math.cmu.edu/~xig/Files/Teaching/Stochastic%20Calculus%20(Fall%202017)/Course_Plan.pdf>
- MIT: <https://math.mit.edu/~nsun/s22-18676.html>, <https://www.mit.edu/~skycao/teaching.html>
- Georgia Tech: <https://syllabus.gatech.edu/sites/default/files/2026-04/Fall_2026_MATH_7244A_HOU.pdf>
- Stanford: <https://bulletin.stanford.edu/course/math-237>, <https://bulletin.stanford.edu/course/math-236>
- NYU: <https://math.nyu.edu/~goodman/teaching/StochCalc2019/details.html>
- Cambridge: <https://www.maths.cam.ac.uk/undergrad/files/lecturelist/current/Part_III.pdf>, <https://www.statslab.cam.ac.uk/~rb812/teaching/sc2020/index.html>
- Oxford: <https://courses.maths.ox.ac.uk/course/view.php?id=6135>
- Free books: listed in Section 4.
