# Signed votes and finite powers of the nine-cycle

Both lower bounds, the projection from the fourth upper bound to the fifth and the final budget inequalities. The coloring reduction and exhaustive search for the fourth power remain outside Lean.

[CycleProjection](CycleProjection.lean) · [SliceBudget](SliceBudget.lean) · [Recorded output](checked.txt) · [Paper](../c9-votes.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
