# Local constraints and illumination of signed polymatroids

A growth inequality, an exponent implication, the threshold calculation at 27, an integer count and a covariance sign. Geometry, sampling and the table reduction remain outside Lean.

[Local](Local.lean) · [Recorded output](checked.txt) · [Paper](../hadwiger-local.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
