# Characteristic polynomial disagreement in degree fifteen

**Zachary J. Lewis** · Unrefereed preprint · Version 1

[Paper](degree-fifteen.pdf) · [LaTeX](main.tex) · [Proof and source notes](AUDIT.md) · [Expected output](verify.txt)

## Results proposed here

* Two inequivalent continuous irreducible unitary representations of a compact group, each of degree 15, have different characteristic polynomials with Haar probability at least **1/225**. In particular their agreement probability is at most 224/225. The bound in [preprint 192](../local-factors/) for this degree was 1/270. Whether 1/225 can be attained is open in this paper.
* Suppose two distinct odd primes divide the degree $n$. For a pair as above in degree $n$, disagreement below $1/n^2$ forces the quotient by common scalars to have order less than $8n^4$. A finite group of order less than $8n^5$ then realizes the same disagreement.
* Section 10 gives an application to absolutely irreducible ℓ-adic representations, and a separate application to GL(15) over number fields **under joint distribution hypothesis J**. Neither compact group proof uses J.

## Reproduction

Run `sh verify.sh` here with Python 3.10 or later. Both checks use the standard library and integer arithmetic. The script compares [verify.py](verify.py) with the saved output and compares all seven rows with [crosscheck.py](crosscheck.py), which constructs candidate orders by prime exponents.

The seven rows represent four possible support sizes. Sections 8 and 9 give mathematical exclusions. The scripts do not verify those proofs. No Lean formalization or independent peer review is claimed.

To compile, run `tectonic main.tex` or run `pdflatex -no-shell-escape main.tex` twice. The source includes its bibliography.

## Record

OpenAI Codex assisted with research, proofs, writing and verification. See the paper for the division between mathematical arguments and computation.

* Original draft `2026-12-30T00:01:25Z` (`2026-12-29T16:01:25-08:00`)
* Version 1 release `2026-12-30T00:04:42Z` (`2026-12-29T16:04:42-08:00`)
