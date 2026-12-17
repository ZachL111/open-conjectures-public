# Borsuk partitions with two side strips

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Upper bounds in dimensions nine to twenty-two · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:47:59Z · Original manuscript completed 2026-12-17T17:41:54Z

[Paper (PDF)](borsuk-strips.pdf) · [LaTeX](main.tex) · [Rational verifier](verify.py) · [Output](verify.txt) · [Lean](lean/Strips.lean) · [Transcript](lean.txt)

Every bounded set of positive diameter in nine-dimensional Euclidean space admits a partition into **at most 88 sets of strictly smaller diameter**, according to this preprint. The argument applies to arbitrary sets by taking compact closures. The paper gives upper bounds through dimension 22. Here $b(d)$ denotes the smallest sufficient number in dimension $d$.

| $d$ | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $b(d)$ at most | 88 | 155 | 295 | 564 | 1101 | 2031 | 3629 |
| $d$ | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
| $b(d)$ at most | 6412 | 11665 | 21794 | 41355 | 78827 | 155041 | 281281 |

[OpenAI, Theorem 1.1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/A-nine-dimensional-counterexample-to-Borsuks-covering-assertion-September-23-2026/paper.pdf) yields the lower bound 11 in dimension nine. This leaves the exact value open. The preprint gives no counterexample or affirmative solution for dimensions four through eight.

## Argument

1. Normalize the minimum enclosing ball to radius one. Two contacts and its center give a plane. If two contacts realize the diameter, use the external theorem of NerimoZ recalled below. Otherwise choose a contact pair of inner product at most $-1/d$.
2. In the plane cut off one cap and two strips. The central part uses a spherical cover in the remaining $d-2$ dimensions with no negative inner product inside a cell.
3. Each strip has a separate spherical cover. The more negative the allowed inner products, the fewer cells may be needed. The two choices determine the heights of the strips. A single strict inequality ensures that the central part, including its boundaries, has no diameter pair sharing a label.
4. In dimension nine a coordinate cap and parity construction gives 78 central labels. One strip needs a single label and the other uses eight labels from a regular simplex. With the cap the count is 88. The paper displays all the scalar certificate coefficients in this dimension.
5. In larger dimensions products of spherical covers give the counts. Exact polynomial checks cover the continuous range of possible diameters in all 14 dimensions.

## Comparisons and dependencies

- [Tolmachev](https://arxiv.org/abs/2611.16775) gave upper bounds 157, 289 and 24337 in dimensions 9, 10 and 17 respectively. See also the [author's table](https://github.com/Alexandr-Tolmachev/borsuk-bounds). The present argument improves those numbers.
- [Tanaka](https://hexagonmath.org/2612.00805v1) used simplex cells for a cap and a separate cover for a lower layer of a lens.
- [NerimoZ (nayun)](https://github.com/NerimoZ/borsuk-two-contacts/tree/600b85e3ec883ebe7966b2624caccee198c6cb90) proved the two-contact reduction with three caps through dimension eight. We adapt the [contact-plane argument](https://github.com/NerimoZ/borsuk-two-contacts/blob/600b85e3ec883ebe7966b2624caccee198c6cb90/two_contacts.tex), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), by allowing two separately partitioned strips. We invoke the diametral-contact theorem from Sections 3 and 4 and Appendix A for all dimensions. The 44-cell theorem in Section 5 enters some product counts. Those results are external dependencies.
- [Petkov](https://hexagonmath.org/2612.02355v1) gives explicit contraction factors in dimensions six and eight. Our argument provides strict diameter reduction without specifying a numerical contraction factor.
- Searches included arXiv, web indexes, GitHub repositories and commits under Borsuk bounds, nine dimensions, two contacts, spherical partitions, nonobtuse cells and associated authors. These checks are incomplete. We make no claim of priority, optimality or an improvement over every existing estimate in each dimension.

## Reproduction

Use Python 3.10 or later with assertions enabled.

~~~sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
~~~

The verifier uses rational polynomial arithmetic to prove strict positivity on 41 closed intervals and checks every count. It assumes the reduction proved in the paper.

With Lean and Mathlib 4.33.1 on the search path, run

~~~sh
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
~~~

The four Lean theorems check positivity of the two dimension-nine polynomials, the deduction of the dimension-nine radical inequality, and two inequalities for the strips and central region. The geometry, the other thirteen parameter rows and the Borsuk theorem itself remain outside this formalization.

Run this command twice with TeX Live and Latin Modern.

~~~sh
pdflatex -no-shell-escape -halt-on-error -jobname=borsuk-strips main.tex
~~~

OpenAI Codex generated the manuscript and supporting checks. Independent review, full formal verification and comparison with further prior work remain outstanding.

## Formal scope

Lean checks the scalar inequality for dimension nine and two scalar steps for the side strips and central region. The geometric reduction remains on paper. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
