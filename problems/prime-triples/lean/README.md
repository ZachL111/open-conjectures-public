# Prime triples and the arithmetic derivative

Lean checks the change of variables, collision and residue identities, a local identity and the implication from unbounded triples to the derivative statement. The analytic existence proof remains on paper.

[PrimeTriples](PrimeTriples.lean) · [Recorded output](checked.txt) · [Paper](../prime-triples.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
