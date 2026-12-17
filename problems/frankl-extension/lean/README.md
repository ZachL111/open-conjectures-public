# Extending witnesses in union-closed families

Lean proves the one-point witness extension and iteration assuming Frankl’s conclusion for smaller families. The quantitative results are on paper.

[Extension](Extension.lean) · [Recorded output](checked.txt) · [Paper](../frankl-extension.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
