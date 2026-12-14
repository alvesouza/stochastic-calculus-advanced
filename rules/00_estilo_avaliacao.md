# Assessment style: exercise lists, mock exams and grading

Single source of truth for `/exam-gen` (list + answer key) and `/exam-grade` (grading a solution) in this
course: PhD-level, measure-theoretic stochastic calculus (`rules/99_course_program.md`). Paired with the template
`Listas/lista-exam.tex`. (Adapted 2026-12-12 from the MPE micro/macro guide via the sibling course
`../stochastic-calculus-quant`; the file name is kept because the commands look for it.) At this level the core
skill tested is **proof**: stating a result with its hypotheses, proving it, and knowing which hypothesis breaks it.

## 1. Document structure

- **Thematic blocks** (1 to 4). Each block maps to a set of units (`rules/01`–`16`) and carries a point total
  (full mock exam: 4 blocks × 25 = 100 pts; a thematic list uses 1–2 blocks).
- Each block has, typically, **two questions**:
  - **Objective question** (10 pts): items **a) and b)** multiple choice (3 pts each, 4–5 options, no
    penalty) + items **c) and d)** True/False (2 pts each).
  - **Discursive question** (15 pts): one statement + sub-items **a), b), c)** (5 pts each), with a "Solution:" space.
- A **list** is flexible in size (the learner picks the scope); keep the same question anatomy.

### True/False rule (always on the cover)
T/F score $=\max\{0,\ \text{correct}-\text{wrong}/2\}\times$ item value. Blank items are not errors.

## 2. Question taxonomy

- **Multiple choice (a, b):** identify a quantity or a condition after a short derivation: a bracket
  $\langle M\rangle$, a compensator, an Itô differential, a Girsanov drift, a scale function, a Lévy–Khintchine
  exponent, a convergence order. Distractors come from real mistakes: the Itô correction dropped or doubled;
  $\langle\cdot\rangle$ vs $[\cdot]$ with jumps; the Girsanov drift with the wrong sign; $\tfrac12$ missing in
  $a=\sigma\sigma^\top$; local time with the other normalisation ($L$ vs $\tfrac12L$); Itô vs Stratonovich limit.
- **True/False (c, d):** false converses and broken hypotheses, one claim per item. Examples: "a nonnegative
  continuous local martingale is a supermartingale" (T); "a local martingale bounded in $L^2$ at each fixed time is a
  martingale" (F: inverse Bessel(3)); "uniqueness in law implies pathwise uniqueness" (F: Tanaka); "a UI martingale
  closed at $\infty$ satisfies optional sampling at every stopping time" (T); "$\mathcal E(M)$ is a martingale because
  it solves $dZ=Z\,dM$" (F); "Novikov is necessary for $\mathcal E(M)$ to be a martingale" (F).
- **Discursive (a, b, c):** state → prove → apply. Each sub-item tests one aspect of the same object (e.g. prove
  that $1/|B|$ is a local martingale → compute $\mathbb E_x[1/|B_t|]$ → conclude it is not a martingale and what this
  means for the Girsanov density $|x|/|B_t|$).

## 3. Context (house style)

- Questions are anchored in a **named object of the theory**, not a market story: a specific process (BM, OU, CIR,
  Bessel, Poisson, variance gamma, fBm), a specific stopping time, a specific domain or boundary, a specific
  filtration. Finance appears only in Unit 16 questions (one-period markets, admissibility, bubbles).
- Parameters are **symbolic** with admissible ranges (e.g. $\kappa,\theta,\sigma>0$, $2\kappa\theta\ge\sigma^2$);
  numbers only on request, and then chosen to give clean closed forms.
- Do not import results outside the units (`rules/99_course_program.md`): e.g. no Revuz–Yor excursion theory beyond
  the survey level of Unit 13, no general (non-continuous) semimartingale theory beyond Unit 14.

## 4. Solution format (answer key)

- **Objective:** `Key: X` + 1–3 lines of justification (derivation step or the hypothesis that fails).
- **Discursive:** numbered **"Step — title. text."** (statement → hypotheses checked → derivation → conclusion). Include:
  - **Intuition.** A short paragraph on why the result holds and which hypothesis carries it.
  - **Ref:** book anchor (book + section, e.g. "LG 5.5", "KS 3.4.B", and page when `Map/books-index.md` has it).
  - **Grading rubric.** Points per step, with:
    - **Caps for conceptual errors** (e.g. "optional stopping at an unbounded time without UI → max. 1 pt";
      "local martingale treated as a martingale → max. 1 pt"; "Itô's formula without the second-order term → 0").
    - **Light penalties** for slips with the right method (e.g. a factor 2 in a bracket, $-1$ pt).
    - **Non-cumulative:** conceptual caps override light penalties.
  - **Residual risk** (optional): a common trap or ambiguity.
- **Every hypothesis used is named at the step that uses it** ("by Doob's $L^2$ inequality, valid since $M$ is a
  right-continuous martingale"; "by DCT with dominating function $g$"; "Novikov holds since $\theta$ is bounded").
  A step that silently interchanges a limit and an expectation, or a stochastic integral and a sum, is wrong.
- **Numbers and code.** Any computed number in a key is reproduced by a check script (`Listas/<list>-check.py`,
  NumPy/SciPy/sympy) that aborts on mismatch. Simulation answers state seed, paths and a standard error.
- **Equations, notation and layout (every solution).**
  1. Number every equation a later step uses and name the source at each step ("Applying Itô to (2)...",
     "Stopping (4) at $\tau_n$ and letting $n\to\infty$ by (5)...").
  2. Open each solution with a **Notation** list: the probability space, **the filtration (raw or augmented)**,
     the measure in force, every process and parameter with its admissible range. *Why:* most errors at this level
     are about which filtration or which measure.
  3. One operation per displayed line, with a sentence between displays saying what was done.
  4. Show every substitution as its own line before simplifying; the displayed arithmetic must reproduce the
     printed result, and the check script asserts it.

## 5. Use of the bibliography (mandatory)

Anchor content and references in the course books, through `Map/` and `rules/`:
- **Le Gall** (primary) and **Karatzas–Shreve 2nd ed.** (reference proofs): book + section in every theory question.
- **Schilling (SMIM), Resnick**: measure theory and discrete martingales (Units 01–02, 16).
- **Applebaum 1st ed.**: Lévy processes (Unit 14). **Friz–Hairer, BHOZ, Peng**: Unit 15.
- **Øksendal, Steele, Klebaner, Arguin, Schilling–Partzsch**: alternative proofs and exercises; Schilling–Partzsch and
  Chin–Nel–Ólafsson have solutions.

**Book questions used in a list or mock exam.** Reproduce the question's text verbatim, every sub-item and number,
never only its number and page. Open it with a source line: author (year), title, exercise/problem number (e.g.
"KS Problem 1.3.21"), printed page (PDF page in brackets), whether the source gives the answer (KS "Solutions to
Selected Problems" sections; SPS; RES), and "reproduced verbatim". Mark anything added or changed. Take the text from
the PDF, not from a `.md` conversion. Kunita and Resnick's solution manual are image-only scans: transcribe from the
page image and say so. Questions you create stay original and are marked
`Origin: original exercise on <topic>, built on <book section / slides>`.

## 6. LaTeX conventions

- Template: `Listas/lista-exam.tex`. One `.tex` with `\ifsolucoes`: `\solucoesfalse` → blank list;
  `\solucoestrue` → answer key + rubric.
- Macros: `\bloco`, `\questao`, `alternativas`, `\gabarito`, `\resolespaco`, `\passo`, `\intuicao`, `\refbib`,
  `\rubrica`, `notacao`; solution blocks excluded from the blank list via `comment`.
- **Copyable PDF:** the preamble loads `lmodern` and `cmap` after `fontenc`. Compile with `pdflatex` (twice) and
  check `pdffonts` (all **Type 1**, never Type 3).
- Math in `$...$`/`\[...\]`. Never a bare `$` for currency.
- Notation: $(\Omega,\mathcal F,(\mathcal F_t),\mathbb P)$; $\langle M\rangle$ predictable bracket, $[X]$ optional
  bracket; $H\cdot M$ or $\int H\,dM$; $\mathcal E(M)$ stochastic exponential; $L^a_t$ local time with
  $|X-a|=|X_0-a|+\int\mathrm{sgn}(X-a)dX+L^a$ (Le Gall's convention); $\mathcal A$ generator; $\Phi$ standard normal cdf.
- Graphs (sample paths, convergence plots, domains) in **TikZ/pgfplots**, never a raster image.

## 7. Anti-patterns

- Going beyond the course units (`rules/99_course_program.md`).
- **Format guessing:** the key must not be systematically the longest or the only one with a hypothesis in
  parentheses. Write distractors at the same level of detail; vary the key's position.
- **Majority-vote guessing.** At least one distractor per item combines two named mistakes; check the key letters
  across the whole list (every letter used, no pattern).
- T/F without a broken hypothesis = weak question; prefer converses and boundary cases (class D vs DL, UI vs $L^1$
  bounded, Lipschitz vs Hölder-½, Novikov vs Kazamaki, regular vs irregular boundary points).
- A solution without rubric and intuition is incomplete. A proof step without its hypothesis is wrong.

## 8. Graduate level (the default here)

This course is graduate level throughout; `/exam-gen`'s graduate options are the default.

**Symbolic by default.** Posed and solved in parameters; answers are closed forms, conditions, inequalities with
constants, limits and rates. A result with no closed form is characterised (existence, uniqueness, monotonicity,
bounds) and proved.

**Questions.**
- Every discursive question starts from **primitives**: the probability space and filtration, the process (by its
  SDE, generator, characteristics or construction), the stopping time or domain. The learner proves the intermediate
  facts a lower-level list would give (that a process is a local martingale, its bracket, integrability).
- General before special: a continuous local martingale before BM, a semimartingale before an Itô process, a general
  Lévy triplet before a compound Poisson process. Traps come from using the special case where it fails.
- Each block contains a **proof**, a **characterisation** (when is it a true martingale / regular / well-posed /
  recurrent), a **limit or knife-edge case** ($d=2$ vs $d=3$, $2\kappa\theta=\sigma^2$, $H=\tfrac12$, $\alpha=1$), and a
  **quantification** (a closed form or an explicit constant).
- **Cross-unit questions.** Every discursive question chains at least two units inside one object (e.g. Itô ×
  Bessel × strict local martingales × Girsanov; local time × Tanaka's SDE × Yamada–Watanabe; generator × Dynkin ×
  Feynman–Kac). Name the units in the heading. Each list has an **integrative** block crossing three or more units.
- **No answer in the statement**, except named theorems the learner should recognise.

**Solutions.** Rebuild each result from the primitives; state every limit interchange with its justification. An
independent script (`Listas/<list>-check.py`) verifies every closed form with sympy, every inequality at random
admissible parameters, and every simulation claim with a seeded run and its standard error. **Length:** 10 to 15
pages of answer key per list.

**Rubric.** Score statement, hypotheses and each proof step separately. Caps: special-case result used in the general
case (max. half); a result the item asks to prove that is quoted instead (max. a third); a martingale, uniqueness or
convergence claim without its integrability or regularity condition (0 for that line); a cross-unit question
answered inside one unit (max. half).

## 9. Study-roadmap PDF and practice-plan solutions (every exercise list)

- After building any exercise list, ask once, at the end, whether to split its study roadmap into a PDF
  (`/study-pack <roadmap file>`); for an `/exam-gen` list, first write the reading and roadmap tables to
  `Listas/roteiro-<topic>.md`.
- After an `/exercise-plan` practice plan, ask in the same question whether to write the solutions as a PDF; on
  "yes", solve every exercise with `/solution` in plan order and compile `Listas/pratica-<topic>-solutions.tex`
  with pdflatex (lmodern + cmap) and a check script for every number.
