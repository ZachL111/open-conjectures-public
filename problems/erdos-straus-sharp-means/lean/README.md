# Sharp prime means for ternary Egyptian fractions

Determinant, covariance and separation identities for quadratic points. The spectral estimates, sieve and mean value results are written proofs.

[QuadraticPoints](QuadraticPoints.lean) · [Recorded output](checked.txt) · [Paper](../erdos-straus-sharp-means.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
