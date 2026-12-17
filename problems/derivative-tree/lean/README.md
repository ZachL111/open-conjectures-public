# Infinite chains for the arithmetic derivative

Pruning with pairwise disjoint sets of children, the common-stage argument and construction of a strictly increasing infinite inverse chain under explicit weight and seed hypotheses. Prime estimates and the arithmetic application are on paper.

[Pruning](Pruning.lean) · [Recorded output](checked.txt) · [Paper](../derivative-tree.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
