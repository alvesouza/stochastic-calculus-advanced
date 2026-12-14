# Advanced Stochastic Calculus (measure-theoretic)

Self-study PhD-level course in 16 units, the sequel to [`../stochastic-calculus-quant`](../stochastic-calculus-quant).
Content follows Ioannis Karatzas's Columbia courses (G4153, G7260, G8263), paced on CMU 21-880 (Iyer 2013, Geng
2017), with Le Gall (2016) as the primary text and Karatzas–Shreve (2nd ed.) as the reference proof text. Topics:
conditional expectation and martingales, Doob–Meyer, constructions and path properties of Brownian motion, local
martingales and quadratic variation, stochastic integration for continuous semimartingales, Itô/Lévy/DDS/BDG,
martingale representation and Girsanov, strong and weak SDE solutions, Markov processes and the martingale problem,
PDEs and Feynman–Kac, local time, Lévy processes and jump SDEs, a frontier menu (Malliavin calculus, rough paths,
fractional BM, G-expectation), and the fundamental theorems of asset pricing. Results are stated with hypotheses and
proved; code is **Python** (NumPy/SciPy labs with pass/fail numeric targets).

Course page and model courses: [Aula/COURSE.md](Aula/COURSE.md). Unit × book map, bibliography and missing books:
[rules/99_course_program.md](rules/99_course_program.md). Books found: [Livros/BOOKS.md](Livros/BOOKS.md).

## Structure

| Dir | Purpose |
|---|---|
| `Aula/` | `COURSE.md`; one Beamer deck per unit in `class-NN/` (built on `_preamble.tex`) |
| `Labs/` | lab statements `lab-NN-<slug>/` (notebooks live there), `README.md`, `requirements.txt` |
| `Listas/` | exercise lists; `lista-exam.tex` (LaTeX template, `\ifsolucoes` toggles blank list vs. key + rubric) |
| `Livros/` | textbooks (gitignored) + `BOOKS.md` |
| `Monitoria/` | tutorial material |
| `Simulados/` | quiz MD files for `quiz.html` |
| `Resolucao/` | generated solutions and checked proofs |
| `Leituras/` | free texts and papers (DS 1997 summary, Hairer's Malliavin notes, Friz–Hairer 2nd ed.) and `/speechify` narrations |
| `Map/` | Obsidian maps: `class-plan.md`, `books-index.md`, `study-guide.md` |
| `NotebookLM/` | prompts in `slides/`, `audio/`, `video/`; upload-ready originals in `sources/` |
| `Videos/` | one subdir per `/explainer` video (created on first use) |
| `rules/` | `00`, `01`–`16`, `99`: course rules; files without an `NN_` prefix are governance packs |
| `.agent/` | `plans/` (write before non-trivial changes), `notes/` (persisted findings, incl. `syllabus-research.md`) |
| `tools/` | Efficient Token tooling: `sync_rules.py`, `token_report.py` |

## Commands

| Command | Example |
|---|---|
| `/convert` | `/convert Aula/` — decks and papers to Markdown |
| `/summarize` | `/summarize rules/06_semimartingales-quadratic-variation.md` |
| `/list-exercises` | `/list-exercises Listas/` |
| `/solution` | `/solution Listas/lista-girsanov.md` — step-by-step solutions and proof checks |
| `/book-solutions` | `/book-solutions KS ch. 3` — LaTeX solutions for a book chapter |
| `/exam-gen` | `/exam-gen local martingales, Girsanov` — proof-based list + key & rubric (LaTeX); asks depth, tangential topics and math level first |
| `/exam-grade` | `/exam-grade Listas/lista-girsanov.tex Resolucao/my-answers.pdf` |
| `/exercise-plan` | `/exercise-plan Doob inequalities, optional sampling` — real book exercises, weighted by subtopic (lists with real exercises reproduce the full statement) |
| `/quiz-gen` | `/quiz-gen rules/13_local-time-tanaka.md` |
| `/quiz-analyze` | `/quiz-analyze <paste results>` |
| `/study-map` | `/study-map .` |
| `/study-pack` | `/study-pack Listas/roteiro-girsanov.md` — reading and exercise pages merged into one PDF |
| `/notebooklm` | `/notebooklm Aula/` — slide, audio and video prompts |
| `/speechify` | `/speechify rules/08_ito-formula-levy-bdg.md` (`--split`, `--short`) |
| `/intake` | `/intake Leituras/prpr0094.pdf` — front door for new material; asks once what to derive |
| `/notes` | `/notes 07` — dense interlinked notes for one unit |
| `/explainer` | `/explainer Lévy–Ciesielski construction` — narrated Manim video; needs `SPEECHIFY_API_KEY` in `.env` |
| `/manim-kit` | `/manim-kit .` — shared drawing layer from `../Video explainer` |
| `/companion` | `/companion Bessel processes by dimension` — interactive page for one model, only on request |
| `/tex-convert` | `/tex-convert Livros/<book>.pdf` — book to structured LaTeX |
| `/lab-init` | `/lab-init lab-09-representation-girsanov` — scaffold a Python notebook |
| `/lab-data` | rarely needed: every lab is synthetic (seeded simulation, quadrature, closed forms) |
| `/lab` | `/lab lab-05-brownian-path-properties` — build, run and verify a full notebook |

`/lab`, `/lab-init` and `/lab-data` apply to this course's Python labs (`/lab-init` defaults to `Notebooks/<slug>/`;
point it at `Labs/lab-NN-<slug>/`).

## Labs

```bash
python -m venv .venv && .venv/Scripts/activate        # Windows; source .venv/bin/activate elsewhere
python -m pip install -r Labs/requirements.txt
```

A unit is done when every row of its lab's "Measurable target" table passes. Reference values are derived or cited
before they are used as targets (e.g. $\mathbb E_x[1/|B_t|]$ in 3-d is derived in Unit/Lab 06; the barrier shift
$\beta=-\zeta(1/2)/\sqrt{2\pi}\approx0.5826$ is cited from Broadie–Glasserman–Kou 1997 in Lab 05). Index and
conventions: [Labs/README.md](Labs/README.md).

## Quizzes

1. `cd` into this directory
2. `python -m http.server`
3. Open `http://localhost:8000/quiz.html`
4. Pick a quiz MD file from `Simulados/`

## Obsidian

Open the project root as a vault; `Map/` holds the wiki-linked cross references.

## NotebookLM

1. In NotebookLM, confirm **Settings → Output language = English** (it is an app setting, not a prompt line).
2. Upload everything in `NotebookLM/sources/`.
3. Run `/notebooklm Aula/` to generate prompts.
4. Open each prompt file → Ctrl+A → Ctrl+C → paste into NotebookLM.

## Missing books

Eighteen books would improve the course, led by Revuz–Yor, Rogers–Williams, Protter, Kallenberg and Nualart. Free
material exists for six: Durrett *PTE* 5th ed., Mörters–Peres, van Handel's notes, Friz–Hairer 2nd ed., Hairer's
Malliavin notes (for Nualart) and the Delbaen–Schachermayer 1997 summary (for *The Mathematics of Arbitrage*);
Eberle's Bonn notes are reported free but were not opened. Table with URLs:
[rules/99_course_program.md](rules/99_course_program.md#missing-books-that-would-improve-the-course).
