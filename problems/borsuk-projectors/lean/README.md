# Borsuk partitions of Hermitian matrices

The real inequalities in the three overlap estimates. The topology, choice of phases and matrix arguments remain on paper.

[ProjectorCaps](ProjectorCaps.lean) · [Recorded output](checked.txt) · [Paper](../borsuk-projectors.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
