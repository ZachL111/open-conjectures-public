# Checking the two saturation theorems

The toolchain is Lean 4.33.1. Mathlib is pinned at [0df444a360ea](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474). The lock file includes all transitive package revisions.

## Reproduction with Lake

From this directory, with Lean available through elan, run

```sh
lake exe cache get
lake build
lake env leanchecker --fresh --verbose Saturation
```

The first command retrieves Mathlib's compiled dependencies. The project sources were built locally with Lake using a prepopulated copy of the pinned dependencies. The kernel replay also ran in that environment.

## Offline check

With an existing set of compiled packages and the pinned Lean installation, use absolute paths and an output directory that does not yet exist.

```sh
bash check-local.sh /path/to/.lake/packages /path/to/lean/bin /path/to/new-directory
```

The [transcript](replay.log) is from this offline check. The script starts with an empty directory for local modules. It checks the Mathlib Git revision, treats warnings as errors and runs a fresh kernel replay. A zero exit status indicates success. The release uses only `propext`, `Classical.choice` and `Quot.sound` as logical axioms.

## Comparing the claims

* [TernaryChallenge.lean](TernaryChallenge.lean) counts all three letters separately, over the image of the admissible pairs of offset and length. [TernarySolution.lean](TernarySolution.lean) proves `Abelian.solved`. Its identity `formulations_eq` links the internal representation to the statement. [Saturation.lean](Saturation.lean) checks the conclusion as `ternary_quadratic` with no hypotheses.
* [BinaryChallenge.lean](BinaryChallenge.lean) counts the available numbers of ones at each positive length and defines the dyadic rate. [BinarySolution.lean](BinarySolution.lean) proves `BinarySaturation.exact_criterion` and `BinarySaturation.no_quadratic`. The word and the lower-bound constant are fixed before the position and length are quantified.
* [BinaryAudit.lean](BinaryAudit.lean) starts afresh with actual pairs of letter counts. The theorem `BinaryAudit.score_is_count` gives the exact cardinality identity. The theorem `BinaryAudit.explicit_criterion` states the equivalence using these pairs.

These files contain the two main theorems of the paper and the binary quadratic obstruction. The formalization does not check the literature, priority, the general logarithmic specialization or the palindromic reduction. All proof development and internal verification were AI-assisted as described in the [paper README](../README.md).
