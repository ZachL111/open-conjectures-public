# Prime degrees in refined strong multiplicity one

Zachary J. Lewis · Open Conjectures · 29 December 2026 · Unrefereed preprint

[Paper](prime-disagreement.pdf) · [LaTeX](main.tex) · [Prior work and search notes](PRIOR-ART.md) · [Recorded run](check.txt)

## The question

How often must two distinct primitive representations disagree? The answer can depend on whether we compare one trace or the entire characteristic polynomial. It also depends on the arithmetic of the degree.

This preprint consolidates the prime-degree calculations. For primes outside the exceptional set in Definition 1, the smallest disagreements and the lists of all values below one half have explicit descriptions. If one of $2p-1$ or $2p+1$ is prime, call it $q$. The only full-polynomial rates below one half are then

$$
\frac{2}{q}\quad\text{and}\quad\frac{p^2-1}{2p^2}.
$$

When both neighbors are composite there are no such rates. The paper also treats trace comparisons between pairs unrelated by a character twist. Independent mathematical review and full priority checks remain open.

| Location | Claim | Dependencies |
|---|---|---|
| Theorem 2 | Exact minima for traces, characteristic polynomials and traces after excluding twists | Finite group theory, including the corrected prime-degree classification |
| Corollary 3 | The trace minimum has lower limit zero and upper limit $(1-e^{-1})/2$. It tends to zero in density among all degrees. | Theorem 2 and the constructions in Section 7 |
| Theorem 8 | All three lists of values below one half | The same classification and explicit character calculations |
| Proposition 9 and Corollary 10 | Extension to compact groups and Galois representations | Component arguments and algebraic Chebotarev |
| Theorem 11 | The corresponding cusp form statements and the general Ramakrishnan bound | The classical hypotheses (P) and (D) in Section 9 |

In degree 29, the two full-polynomial disagreement fractions below one half are $2/59$ and $420/841$. In degree 47 there are none. The least trace disagreement in degree 47 is about 31.606%. The sharp constants on the Galois side allow the base field to vary.

Theorem 11 is conditional. The ordinary bound from Ramanujan and the fixed-degree reduction are prior work. The paper makes no claim to have established the global correspondence, certified its Lean formalization or solved the general automorphic conjecture unconditionally.

## Reproduction

Run these commands from this directory. Python 3.9 or later and its standard library suffice for the arithmetic checks. The shell wrapper compares the output byte for byte with the included transcript.

```sh
sh verify.sh
```

The checks count permutation fixed points by parity, projective matrix actions, split and nonsplit classes, powers in the exceptional tori, and fixed points of affine actions. They also apply Definition 1 to all primes through 100,000. These are finite tests of the examples. The classification, general inequalities and passage to densities require the proofs.

To rebuild the paper, use a current LaTeX installation with Latin Modern, AMS packages, geometry, hyperref, xcolor and booktabs. The bibliography is embedded. The distributed PDF was built with Tectonic. The following commands also allow a pdfLaTeX build.

```sh
pdflatex -halt-on-error main.tex
pdflatex -halt-on-error main.tex
```

To check the optional upstream file, obtain the original bytes of [Challenge.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean) and supply its path.

```sh
sh verify.sh /path/to/Challenge.lean
```

The optional check verifies the SHA-256 from [Sutherland's independent record](https://math.mit.edu/~drew/gln/) and 27 declaration locations. It does not run Lean. The external file is not redistributed. The included SHA256SUMS file covers the distributed paper, source, documentation and checks.

## Review priorities

1. Check Lemma 4 against both the 1998 classification and its 2008 correction. The sieve deliberately excludes more primes than the minimum necessary.
2. Check the scalar character on the intersection of projective kernels in Lemma 6 and the shared quotient in Lemma 7.
3. Check that the zero set in case (D) of Theorem 8 consists of elements of projective order $p$. The second full-polynomial value depends on this point.
4. Check Section 9 separately against the classical definitions of induction, twists and joint logarithmic equidistribution. No result in Sections 1–8 depends on that comparison.

OpenAI Codex developed the arguments, prepared the manuscript and performed internal checks at Zachary J. Lewis's request. The manuscript is unrefereed.
