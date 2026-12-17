# A sharp threshold for graph expansion under relative fractional packing

The universal product comparison and failure of a complement map for the two-pentagon example, and the simultaneous rounding lemma for saturated edges. The threshold argument is on paper.

[Expansion](Expansion.lean) · [Recorded output](checked.txt) · [Paper](../relative-packing.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
