# Sharp trace densities for regular algebraic cusp forms

[Preprint](regular-trace-densities.pdf) · [LaTeX](main.tex) · 29 December 2026

For two distinct regular algebraic unitary cuspidal representations of GL(n) over a totally real or CM field, the proposed proof gives natural density at least 1/(2n) for unequal unramified traces. This addresses the regular algebraic case of Ramakrishnan’s refinement of strong multiplicity one. The unrestricted conjecture remains outside the argument.

In ranks up to 60 the list below 1/n, allowing the base field to vary, consists of (M−1)/(Mn) for M ≥ 2. The cyclic examples over Q(i) realize this list in every rank. Extra values in higher rank would require a common summand of the two semisimple Galois representations and a nonsolvable step in a tower. No examples of such extra values are asserted.

## Relation to prior work

* [Rajan’s component formula](https://doi.org/10.1155/S1073792898000142) supplies the density. [His separate paper on multiplicity one](https://doi.org/10.1090/S0002-9939-99-05616-6) treats sums of characters and a prime-rank induction family. [Walji](https://arxiv.org/abs/1812.11232) explains the conjecture and its relationship to Ramanujan.
* [A’Campo, Hevesi, Thorne and Whitmore](https://arxiv.org/abs/2607.11763) supply the de Rham input in the CM case. Regularity forces multiplicity-free restriction even when the global representation is reducible. This is the only role of Hodge–Tate weights in the component count.
* [Mattioni](https://hexagonmath.org/2612.10013v1) treats general automorphic degree two below 1/4. [Van Rijn](https://hexagonmath.org/2612.11048v1) uses component separation with a common stabilizer for K3 surfaces. The present argument handles several conjugate stabilizers, proves they give a tower of two Galois steps and uses cyclic induction to eliminate a common summand when both steps are solvable.
* The proof does not assume the proposed results of [constantterm/gln](https://github.com/constantterm/gln). It relies on the cited classical literature and recent preprints. The comparison is current to 29 December 2026. Priority and the general proof await independent review.

## Reproduction

Run `sh verify.sh` with Python 3.10 or later. Only the standard library is required. The two programs enumerate small groups and compare their results with the stored transcripts. The second includes semidirect products with genuinely different stabilizers. The finite tests do not prove the general theorems. Run `tectonic main.tex` to rebuild the PDF. There is no accompanying Lean verification.
