# Weighted cyclic height

The checked statement is [WeightedHeight.lean](WeightedHeight.lean), theorem `OAI.NumberTheory.Beal.Cyclic.Height.weighted_height`. It proves Lemma 3 of the note, including the constant $1.586$ and the coefficient $1463/2000$, from the upstream predicate `Global Shape.Local`. The proof specializes it to one pair of rational integers and supplies the archimedean, local and finite-support arguments. Axiom dependencies are `propext`, `Classical.choice` and `Quot.sound`.

## Reproduction

Use Lean 4.33.1 and Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. Run `lake update`, then `lake exe cache get` and `lake env sh verify.sh` in this directory. The script compiles the four files in dependency order, treating warnings as errors.

The formal input is an intermediate inequality from the [proof of Beal's conjecture](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal) by OpenAI at commit `d8a83e95f2784780115951f4e26343f0de305676`. The [upstream main file](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Main.lean) invokes this input as `global_of_spectral @Spectral.inequality localBridge`. This bundle does not rebuild the [upstream verification](https://math.mit.edu/~drew/beal/), which used Lean 4.34.1. The repunit bounds and divisor-sum arguments downstream of Lemma 3 are outside the formalization.

## Source provenance

[CyclicPrelude.lean](CyclicPrelude.lean) combines nine OpenAI modules at the pinned commit under the [Apache License 2.0](LICENSE-Apache-2.0.txt). Apart from module headers, imports and comments before the definitions, the only edit replaces `ite_eq_right` with `if_neg` in a proof in Cyclic/PrimeSum. For a byte comparison, pass the local path to the pinned repository's `lean/OAI/NumberTheory/Beal` directory to `python3 -IB audit_upstream.py`. This checks the [source digests](upstream.sha256), reproduces the specified transformations in memory and compares the result with the bundled prelude.
