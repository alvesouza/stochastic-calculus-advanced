# Plan: class decks 01-08 (slides v2 spec)

Spec: `../.course-build/SLIDES-V2-SPEC.md`. Source: `../.course-build/syllabus-stochastic-advanced.md` (Units 01-08),
books in `Livros/` (Le Gall primary). Scratch: `../.course-build/work/adv-deck-a/` (books as ASCII copies + text,
`scripts/dNN.py` seeded number scripts, `scripts/build.sh NN` compile + checks).

Per deck (`Aula/class-NN/class-NN-<slug>.tex`, >= 60 frames): title/agenda/where/goals; motivation; setup;
theorems with hypotheses and step-by-step proofs across frames; >= 4 worked examples (>= 2 from books, cited
printed p. [PDF p.]); TikZ diagrams; Python frames; "numerical verification" (estimator, test, threats, computed
numbers); pitfalls; in-class exercises with answers; lab box -> `Labs/lab-NN-<slug>/`; readings as in the
syllabus; self-check; summary; next class.

Order: 01 (template, me) -> 02 sub-agent while 03 me -> 04 sub-agent while 05 me -> 06 sub-agent while 07 me
-> 08. At most one sub-agent at a time.
