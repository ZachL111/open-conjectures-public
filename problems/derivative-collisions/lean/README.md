# Collisions of generalized arithmetic derivatives

The complete noninjectivity theorem for integer-valued functions satisfying the product rule on positive integers. This rules out a bijection. The stronger theorem prescribing a common divisor is a written proof.

[DerivativeCollision](DerivativeCollision.lean) · [Recorded output](checked.txt) · [Paper](../derivative-collisions.pdf)

Run the following from this directory using Lean 4.33.1. Mathlib is pinned to `0df444a360eaa60ab8c11dca51a86af692955474`.

~~~sh
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
