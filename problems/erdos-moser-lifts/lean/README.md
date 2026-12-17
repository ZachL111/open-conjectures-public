# Lifting the Erdős–Moser congruences through every prime up to 5000

The second-order expansion, exceptional valuation step and lifting from a scaled isometry. The derivation of the isometry, residue scan and combination of primes are outside Lean.

[MoserLifts](MoserLifts.lean) · [ResidueLifting](ResidueLifting.lean) · [Recorded output](checked.txt) · [Paper](../erdos-moser-lifts.pdf)

Run the following from this directory using Lean 4.33.1. Only the Lean distribution is required.

~~~sh
sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
