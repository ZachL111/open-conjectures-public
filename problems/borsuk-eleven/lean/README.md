# Eleven sets for real projective three-space

Lean checks the inner-product bounds for the three generator lists and the scalar implication in the spectrum lemma. The geometric argument and the cited lower bound are outside Lean.

[ElevenCells](ElevenCells.lean) · [Recorded output](checked.txt) · [Paper](../borsuk-eleven.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
