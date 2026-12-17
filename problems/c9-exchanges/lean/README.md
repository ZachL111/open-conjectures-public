# A sharp radius of local optimality for products of nine-cycle codes

The weighted projection inequality and injectivity on each restricted projection. The finite searches and the classification of exchanges are outside Lean.

[WeightedProjection](WeightedProjection.lean) · [Recorded output](checked.txt) · [Paper](../c9-exchanges.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
