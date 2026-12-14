# Rule index

Grep this file to find the right pack. **Do not read packs to find a rule** — that is
the expensive path this index exists to avoid.

Packs are self-contained: every rule states its own mechanism and carries no citation,
so nothing here depends on an external library. Optional provenance for a curious
reader lives in `docs/09-bibliography.md` and is never required to apply a rule.

## Contract

| Pack | Covers | Skill |
|---|---|---|
| `core.md` | Tier 0: context budget, plan/verify, gates, scope | — |

## Engineering

| Pack | Covers | Skill |
|---|---|---|
| `context.md` | Retrieval ladder, graph/symbol tooling, cache hygiene | `/ctx` |
| `model-routing.md` | Model + effort selection, delegation over switching | `/route` |
| `codebase-work.md` | Reuse, refactor scope, minimal diff, doc comments, conventions | `/codebase` |
| `performance.md` | Measure-first, allocation, batching, async | `/plan-guard` |
| `testing.md` | Test shape, determinism, property tests, fixtures | — |

## Languages

| Pack | Covers | Skill |
|---|---|---|
| `lang-python.md` | Python | `/langpack` |

## Domain

| Pack | Covers | Skill |
|---|---|---|
| `quant-research.md` | Point-in-time data, backtests, costs, promotion gates | `/quant` |

## Course content

Course rule files (tier-2, loaded on demand; not governance packs).

| File | Covers |
|---|---|
| `00_estilo_avaliacao.md` | Assessment style: exercise lists, mock exams and grading |
| `01_measure-conditional-expectation.md` | Unit 01 - Measure-theoretic probability and conditional expectation |
| `02_discrete-martingales.md` | Unit 02 - Discrete-time martingales |
| `03_continuous-time-martingales.md` | Unit 03 - Continuous-time martingales, stopping times and the Doob–Meyer decomposition |
| `04_brownian-constructions.md` | Unit 04 - Gaussian processes and the constructions of Brownian motion |
| `05_brownian-path-properties.md` | Unit 05 - Markov property and Brownian sample-path properties |
| `06_semimartingales-quadratic-variation.md` | Unit 06 - Local martingales, quadratic variation and continuous semimartingales |
| `07_stochastic-integration.md` | Unit 07 - Stochastic integration with respect to continuous semimartingales |
| `08_ito-formula-levy-bdg.md` | Unit 08 - Itô's formula, Lévy's characterisation, Dambis–Dubins–Schwarz and BDG |
| `09_representation-girsanov.md` | Unit 09 - Martingale representation and Girsanov's theorem |
| `10_sde-strong-weak-solutions.md` | Unit 10 - Stochastic differential equations: strong and weak solutions |
| `11_markov-generators-martingale-problem.md` | Unit 11 - Markov processes, generators and the martingale problem |
| `12_pde-feynman-kac-kolmogorov.md` | Unit 12 - Brownian motion and PDEs: Dirichlet problem, Kolmogorov equations, Feynman–Kac |
| `13_local-time-tanaka.md` | Unit 13 - Local time, Tanaka's formula and reflected Brownian motion |
| `14_levy-processes-jump-sdes.md` | Unit 14 - Lévy processes, Poisson random measures and SDEs with jumps |
| `15_frontiers-malliavin-rough-fbm-g.md` | Unit 15 - Frontiers: Malliavin calculus, rough paths, fractional BM, G-expectation |
| `16_arbitrage-ftap.md` | Unit 16 - Arbitrage and the fundamental theorems of asset pricing |
| `99_course_program.md` | Course programme: Advanced Stochastic Calculus (measure-theoretic) |

## Rule citation

Rules are cited `<pack-id>#<number>` — e.g. `outbox-cdc#1`, `quant-ml#3`. Use the
citation in review comments, commit messages, and code comments where a non-obvious
constraint needs a reference.

## Editing

Use `/rulesmith`. One pack per change. `python tools/sync_rules.py` after every edit.
Never edit `CLAUDE.md`, `AGENTS.md`, or `.github/**` by hand — they are generated.
