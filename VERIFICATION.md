# Verification and Reproducibility Guide

Publication timestamp: `2026-12-16T19:39:06Z` (`2026-12-16T11:39:06-08:00`)

Last updated: `2026-12-17T11:35:22Z` (`2026-12-17T03:35:22-08:00`)

This document explains how to check file integrity, rebuild any of the 75 PDFs from LaTeX source, re-verify all 11 Lean 4.33.1 formalizations, and run the accompanying Python and C++ verification suites.

## 1. Cryptographic Integrity and Publication Timestamps

Every published PDF, LaTeX source, Lean file, and verifier script is hashed in [SHA256SUMS](SHA256SUMS) and indexed with exact UTC and PST publication timestamps in [MANIFEST.json](MANIFEST.json).

Verify all checksums from the repository root:

```sh
shasum -a 256 -c SHA256SUMS
```

Each paper PDF also embeds:
- Author metadata (`Zachary J. Lewis`) and document title.
- Publication date and time on Page 1 (`Published 16 December 2026, 19:39 UTC (11:39 PST)`).
- An end-of-paper `AI assistance and verification` section recording the publication timestamp, original manuscript completion timestamp, repository path, and exact scope of formal or computational checks.

## 2. Lean 4.33.1 Formalizations (11 Papers)

All 11 Lean formalizations target `leanprover/lean4:v4.33.1` and contain zero `sorry`, `admit`, or custom axioms. Each was checked with `-DwarningAsError=true` (or clean `lake build`) prior to publication.

| Paper | Lean Directory | Dependencies | Verified Scope |
|---|---|---|---|
| [Binary rectangles](problems/arithmetic-search/binary-rectangles.pdf) | [problems/arithmetic-search/lean](problems/arithmetic-search/lean/) | Standalone (no Mathlib) | Transfer-matrix recurrences at widths 3, 4, and 5 from the grid definition |
| [Boolean and regular set families](problems/chen-wang-boolean/chen-wang-boolean.pdf) | [problems/chen-wang-boolean/lean](problems/chen-wang-boolean/lean/) | Mathlib `0df444a360ea` | Chen-Wang (8) Boolean factorial-ratio divisibility and q-analogue |
| [Euler-Sombor diameter](problems/graph-hunt-2/euler-diameter/euler-diameter.pdf) | [problems/graph-hunt-2/euler-diameter/lean](problems/graph-hunt-2/euler-diameter/lean/) | Mathlib `0df444a360ea` | Unique maximizer for the quadratic weight family at every order and diameter |
| [Mostar index](problems/graph-hunt-2/mostar/mostar.pdf) | [problems/graph-hunt-2/mostar/lean](problems/graph-hunt-2/mostar/lean/) | Mathlib `0df444a360ea` | Gowda's Conjecture 14 (twice minimum transmission bound and equality) |
| [Triplet Sombor index](problems/graph-hunt-2/triplet-sombor/triplet-sombor.pdf) | [problems/graph-hunt-2/triplet-sombor/lean](problems/graph-hunt-2/triplet-sombor/lean/) | Mathlib `0df444a360ea` | Triangle-free theorem (Conjecture 2) |
| [Independent domination](problems/graph-search/independent-domination.pdf) | [problems/graph-search/lean](problems/graph-search/lean/) | Mathlib `0df444a360ea` | Sharp worst ratio by order and minimal failure at 14 vertices |
| [Parity conjecture of Guo and Zeng](problems/guo-zeng-parity/guo-zeng-parity.pdf) | [problems/guo-zeng-parity/lean](problems/guo-zeng-parity/lean/) | Mathlib `0df444a360ea` | Guo-Zeng Conjecture 6.2: first criterion, corrected second criterion, divisibility, and the counterexamples n = 6 and n = 42 |
| [Weighted voter model with several options](problems/graph-hunt-2/weighted-voter/weighted-voter.pdf) | [problems/graph-hunt-2/weighted-voter/lean](problems/graph-hunt-2/weighted-voter/lean/) | Mathlib `0df444a360ea` | Weighted voter model on the triangle with rates 1, 4, 5: the error probability is 47/217, above the conjectured bound 1/9 |
| [Chung's gcd conjecture for binomial coefficients](problems/chung-gcd-band/chung-gcd-band.pdf) | [problems/chung-gcd-band/lean](problems/chung-gcd-band/lean/) | Mathlib `0df444a360ea` | Negation of Arxiv.2612.11603.gcdCoprimeBand_odd, with the gcd over the indexed band and over the set of values |
| [The gcd conjecture of Guo, Jouhet and Zeng](problems/gjz-gcd-equalities/gjz-gcd-equalities.pdf) | [problems/gjz-gcd-equalities/lean](problems/gjz-gcd-equalities/lean/) | Mathlib `0df444a360ea` | GJZ.second_equality_false, the negation of the second equality over all n and r, with the digit statistics defined from Nat.digits |
| [Parity conjectures of Guo and Zeng on the Catalan triangle](problems/catalan-triangle-parity/catalan-triangle-parity.pdf) | [problems/catalan-triangle-parity/lean](problems/catalan-triangle-parity/lean/) | Mathlib `0df444a360ea` | chain_catalan, corrected73_s1, printed73_false unconditional; conj_7_2_odd and conj_7_4_odd assume the integrality theorem of Guo and Wang |

### Running the standalone Lean project

```sh
cd problems/arithmetic-search/lean
lake build
```

### Running the 10 Mathlib-backed Lean projects

Each Mathlib-backed project pins Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474` in `lakefile.toml` and ships a `verify.sh` script that compiles every module from source with `-DwarningAsError=true` against a prebuilt `.lake/packages` tree:

```sh
# Option A: fetch Mathlib once via Lake inside one project, then reuse its .lake/packages
cd problems/chen-wang-boolean/lean
lake exe cache get
lake build

# Option B: recheck all 10 projects against an existing prebuilt packages directory
PACKAGES=/path/to/.lake/packages
for proj in   problems/chen-wang-boolean/lean   problems/graph-search/lean   problems/graph-hunt-2/triplet-sombor/lean   problems/graph-hunt-2/mostar/lean   problems/graph-hunt-2/euler-diameter/lean   problems/guo-zeng-parity/lean   problems/graph-hunt-2/weighted-voter/lean   problems/chung-gcd-band/lean   problems/gjz-gcd-equalities/lean   problems/catalan-triangle-parity/lean
do
  bash "$proj/verify.sh" "$PACKAGES"
done
```

## 3. Fourier Phase Verification

Eight q-series unimodality papers (`wz-b`, `wz-dixon`, `wz-f4`, `wz-g2`, `wz-partitions`, `wz-sporadic`, `super-narayana/unimodality`, and `super-narayana/unimodality/c2`) share exact integer/rational interval routines for local contour domains.

During pre-publication auditing on 15 December 2026, a unit-scaling bug in an earlier internal draft of `problems/super-narayana/unimodality/local.py` (affecting three phase upper bounds in `wz-b`, `wz-dixon`, and `wz-g2`) was caught, repaired, and regression-tested before all affected transcripts and PDFs were regenerated. All published PDFs and verification logs in this repository incorporate the corrected constants.

Run the phase regression check and independent Bernstein-polynomial verification suite from the repository root:

```sh
# 1. Phase regression check (independent 40/41-term alternating rational series)
(cd problems/super-narayana/unimodality && python3 -B test_phase.py | diff -u phase-regression.log -)

# 2. Independent Bernstein-polynomial check of all 26 local domains and 4 variance bounds
(cd problems/contour-audit && python3 -B bernstein.py | diff -u expected.log -)

# 3. Secondary local integral, harmonic, and profile checks
(cd problems/contour-audit/other && ./verify.sh)

# 4. Full per-paper verification runners for all 8 contour papers
for dir in wz-g2 wz-dixon wz-b super-narayana/unimodality     super-narayana/unimodality/c2 wz-f4 wz-partitions wz-sporadic
do
  (cd "problems/$dir" && ./verify.sh)
done
```

## 4. Per-Paper Python and C++ Verification Scripts

Every paper directory under `problems/` includes its own `README.md` (or `audit.md`) and verification programs (`verify.sh`, `check.sh`, `verify.py`, `check.py`, `replay.py`, or C++ checkers). Examples of fast standalone exact checks:

```sh
(cd problems/wallisch && python3 -B replay.py | diff -u replay.txt -)
(cd problems/chen-wang-boolean && python3 -B check.py)
```

For [Unambiguous nondeterministic excursions](problems/nondeterministic-excursions/), run `sh problems/nondeterministic-excursions/verify.sh` from the repository root with Python 3.9 or later. The two programs compare accepted paths with exhaustive enumeration and finite-state predictions with explicit reachable sets. These finite checks complement the written proofs.

The two probability papers share a Gaussian comparison for independent Bernoulli sums. Both verifiers use the Python standard library. Run the following from the repository root with Python 3.11 or later.

```sh
sh problems/buckley-westen/verify.sh
sh problems/hypergeometric-intersection/verify.sh
```

[Strict Condorcet winners](problems/buckley-westen/) checks election counts and derivative identities exactly and samples the Gaussian inequality numerically. [Gaussian intersections](problems/hypergeometric-intersection/) uses integer bounds for every positive-margin table of total at most 40. Each program compares its output with a saved transcript. The universal claims rely on the mathematical arguments in the papers.

### Preprints 68–75

Run each script from the repository root with Python 3.11 or later. The first six use the standard library. The last two require `mpmath==1.3.0` in the active Python environment. Each script compares its output with the saved transcript and stops on a difference. Leave Python assertions enabled.

```sh
sh problems/john-sections/verify.sh
sh problems/hypercube-winners/verify.sh
sh problems/tusnady/verify.sh
sh problems/gaussian-increments/verify.sh
sh problems/condorcet-margins/verify.sh
sh problems/vertex-forests/verify.sh
sh problems/beta-gamma-counts/verify.sh
sh problems/hypergeometric-coupling/verify.sh
```

The finite checks play different roles in these results.

| Preprint | Scope of verification |
|---|---|
| [68. Central sections](problems/john-sections/) | Numerical scalar and variation checks, exact projection and partition cases. The proof is analytic. |
| [69. Local winners](problems/hypercube-winners/) | Exhaustive small cube counts and rational checks of the inequalities used in the case split. |
| [70. Binomial coupling](problems/tusnady/) | Integer bounds for 2,450 cases through sample size 99. This certificate is part of the argument with corrected centering. |
| [71. Gaussian increments](problems/gaussian-increments/) | The counterexamples are analytic. The replacement theorem uses a certificate covering 2,293 rectangles. |
| [72. Condorcet margins](problems/condorcet-margins/) | Exact checks of identities and constants. The voter comparison covers sufficiently many candidates for each fixed even electorate. |
| [73. Forests](problems/vertex-forests/) | Exact weighted examples and the obstruction to stability. The main theorem concerns a restricted class of weights. |
| [74. Beta and gamma counts](problems/beta-gamma-counts/) | Numerical tests at the proposed optima and beyond. |
| [75. Hypergeometric coupling](problems/hypergeometric-coupling/) | Numerical tests of 9,785 quantile cells. The deduction assumes the proposed intersection bound in [paper 67](problems/hypergeometric-intersection/). |

## 5. Rebuilding PDFs from LaTeX Source

Every manuscript compiles cleanly with either Tectonic or pdfLaTeX (all references are embedded in each `.tex` file):

```sh
# With Tectonic
cd problems/<paper-dir>
tectonic -X compile main.tex

# Or with pdfLaTeX
cd problems/<paper-dir>
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
```

## 6. Review Status

All 75 papers are unrefereed preprints. Machine checks and Lean 4 formalizations verify only the explicitly specified theorems, recurrences, or finite certificates documented in each paper's `AI assistance and verification` section. Independent human peer review and complete literature/priority checks remain outstanding.
