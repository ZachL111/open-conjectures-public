# Seven prime factors in an odd weird number

**15 December 2026 · Candidate partial result** in [Erdős Problem 470(i)](https://www.erdosproblems.com/470). Whether an odd weird number exists is still open.

* An odd weird number coprime to three must have at least ten distinct prime factors.
* Any odd weird number with exactly seven distinct prime factors must have every proper divisor strictly deficient. The [draft](seven.pdf) ([LaTeX](main.tex)) restricts its excess to $2,6,7,11,18,22$.

The [research notes](NOTES.md) give the derivation, provenance and connection to the earlier work. The arguments use the [six-base paper](../) and the [three divisibility restrictions](../../structure/). The ordinary Python programs require Python 3.9 or later, no third-party packages, and the parent scripts. Run **./verify.sh** in this folder to reproduce the numerical inputs and compare all six transcripts. The calculations share the written reductions. There has been no external review or formal verification.

The main obstacle to reducing the list further is the range of the penultimate prime when a deficient five-base prefix is extremely close to abundance. The paper leaves this case open. Follow-up experiments use separate files.
