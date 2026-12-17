# Pairs and graph reconstruction

Local assignments from constant extension counts, including simultaneous consistency on small sets. The group and graph reductions are outside the formalization.

[Gluing](Gluing.lean) · [Recorded output](checked.txt) · [Paper](../deck-pairs.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
