# Local factors and refined strong multiplicity one

[Preprint](local-factors.pdf) · [LaTeX](main.tex) · [Checks](verify.py) · [Transcript](verify.txt)

Prepared for Zachary J. Lewis · 29 December 2026 · Unrefereed

## Main result

Let $q$ be the **largest prime divisor** of $n>1$. For two inequivalent irreducible unitary representations of degree $n$ of a compact group, the probability of different characteristic polynomials is at least $(q-1)/(qn^2)$. Equality occurs in some pair exactly when $n$ has at most one odd prime divisor. Otherwise the bound increases to $q/((q+1)n^2)$. In prime degree $p$ with one infinite projective image the sharp bound is $(p-1)/p^2$.

At degree ten the minimum is $1/125$. The construction combines two degree-two inductions with a common degree-five Heisenberg factor. The powers detecting a discrepancy for the induced pair have exponents coprime to ten. A nonscalar Heisenberg matrix can have nonzero power trace only at multiples of five.

## Dependencies and scope

| Statement | Status |
| --- | --- |
| Theorem 1, Proposition 7 and Theorem 8 | Compact representation theory. The exact minimum for degrees divisible by two odd primes is left open here. |
| Corollary 5 | The joint Zariski closure and algebraic Chebotarev. |
| Attainment | Cyclic induction for prime degree and Arthur–Clozel III, Proposition 7.2 for the finite examples. |
| Corollaries 6 and 9 | The general automorphic bounds require the joint compact distribution of Hypothesis A. |
| Theorem 10 | Comparison with the [degree-three companion preprint](https://github.com/ZachL111/open-conjectures-public/tree/88d9065668dbbc39a2e2016760dd8523b744d197/problems/sharp-densities-gl3/). The application uses A and B. |
| Proposition 11 | A test of the formulation of Rajan 2(a) using classical dihedral forms. No priority claim is made for this example. |

## Review notes

The main issue is whether a trace bound already implies the result. The quadratic twist in odd degree changes the determinant on half the elements even when traces disagree on only $1/(2n^2)$. The full polynomial test is stable under taking powers. That property and a count of commuting elements of coprime orders enter the new argument. The count using a basis of translates is adapted from Goldstein, Guralnick and Isaacs. The finite primitive degree-three bound is due to Martin and Walji. The all-rank implication from Ramanujan is classical and is excluded from the priority claim.

I found no earlier proof of the largest-prime gap, the mixed equality construction or the prime-rank infinite-image classification in the literature and public code screened. This is an internal priority assessment. Independent review remains outstanding.

## Reproduction

Run `sh verify.sh` here with Python 3.9 or newer. Two passes of `pdflatex -no-shell-escape -halt-on-error main.tex` build the paper. The tests compare exact spectra in 72 Heisenberg cases and ten mixed degrees, verify all six rows of the order-168 character table and check five finite diagonal grids. The general arguments require mathematical review. The script does not run Lean.

OpenAI Codex developed the arguments, wrote the manuscript and carried out internal adversarial checks. The source references and release time appear in the PDF.
