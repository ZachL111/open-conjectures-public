# Sharp central sections in John’s position

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Candidate theorem · Unrefereed preprint · Version 1**  
Published 2026-12-17T11:35:22Z · Original manuscript completed 2026-12-17T11:11:13Z

[Paper](john-sections.pdf) · [LaTeX](main.tex) · [Source and priority record](sources.md) · [Verifier](verify.py) · [Expected results](verify.txt)

## What the proposed theorem says

Normalize a convex body in $\mathbb R^n$ so that its largest inscribed ellipsoid is the Euclidean unit ball. This is John’s position. For a plane of dimension $1\le m<n$ through the center of that ball, the proposed sharp bound is

$$
\operatorname{vol}_m(K\cap E)\le
\frac{[n(n+1)]^{m/2}}{m!}\sqrt{\frac{n+1}{n-m+1}}.
$$

Take a regular simplex with inradius one. A plane through its center and any $m$ vertices attains the bound. The proposed result applies to **all convex bodies in this position**, including bodies without central symmetry. It classifies the shape of an equality section. It does not say that the section determines the entire body.

For a concrete example, the longest central chord under this normalization has length $n+1$. In a simplex it is an altitude. The longer simplex edge does not pass through the center.

## Priority and contribution

A [December 13 GitHub manuscript](https://github.com/yankaled/simplex-central-sections/tree/v1.0.0) already derives the sharp value for regular simplices and linear stability for fixed codimension using a recent result on isotropic constants. That is important prior work. We claim no first solution of the regular-simplex maximum.

The proposed contributions are the unrestricted central bound in John’s position, a direct proof by varying the exponential rates in the Brascamp–Lieb integral, and stability for the regular simplex with the dimension dependence determined up to absolute factors. In particular, whenever a simplex section has volume within a small relative error of the maximum, its normal projection is within a constant times that error of an extremizer in Frobenius norm. This constant is independent of the section dimension and codimension. The reverse estimate necessarily depends on the dimensions.

## How to audit the proof

1. **Section 2.** Vary the rates subject to preserving the exponent on the whole plane. The multiplier equations place the vector of ratios in the range of the projected frame. This yields the nonnegative quadratic sum in (4). Taking all rates equal, as in the first approach, would miss this step.
2. **Sections 3–4.** The scalar estimate controls the loss from unequal projections. Individual terms can have small John weights. The argument first controls the norm of their common displacement, so it never infers a bound on an individual term from a bound on a weighted sum. For equality, check the transport argument after merging parallel directions.
3. **Section 5.** Away from a maximum, the scalar remainder and integrality identify a block of exactly $n-m+1$ indices. Near a maximum, enlarging a possibly bounded interval on each fiber avoids a positivity assumption on the kernel vector. The final one-parameter family tests the order of the reverse estimate.

## Reproduction

Python 3.11 or later with the standard library is sufficient. Run from this directory.

```sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
```

The script checks 19,600 scalar cases with 70-digit decimal arithmetic, 884 exact projection identities and inequalities for weighted frames, and 28,569 exact sections given by partitions into coordinate blocks. It compares 49 first variations with the exact integral of the proposed sharpness family. The decimal tests are numerical. The universal statements depend on the proofs alone.

Build twice using TeX Live with Latin Modern.

```sh
pdflatex -no-shell-escape -halt-on-error -jobname=john-sections main.tex
```

OpenAI Codex and parallel research agents derived and reviewed the arguments internally. Review corrected the introductory chord length and the comparison factor for the earlier general estimate. External human review, formal verification and confirmation of priority remain open.
