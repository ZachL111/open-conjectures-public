# Illumination of symmetrized matroid bodies

The simultaneous weight inequality under rank hypotheses, symmetry and numerical thresholds. The geometric reductions and induction remain on paper.

[MatroidWeights](MatroidWeights.lean) · [Recorded output](checked.txt) · [Paper](../hadwiger-matroids.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
