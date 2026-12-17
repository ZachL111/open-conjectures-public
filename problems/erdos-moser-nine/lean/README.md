# Nine missing primes in the Erdős–Moser equation

Lean checks the polynomial reduction under stated hypotheses. The shift and counting arguments remain on paper.

[Link](Link.lean) · [Recorded output](checked.txt) · [Paper](../erdos-moser-nine.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
