# Parity tests and dissociated columns

Lean proves the binary syndrome bound with factor (2m + 1)ᵠ and dissociation of the seven columns. The group algebra, sharper dimension estimate and orbit classification are outside Lean.

[ParityBound](ParityBound.lean) · [Recorded output](checked.txt) · [Paper](../davenport-codes.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
