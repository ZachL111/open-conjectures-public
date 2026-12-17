# Fractional covers and product stability

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Fractional covers and stability in strong products · Unrefereed preprint · Version 1**  
Published 2026-12-17T18:27:12Z · Original manuscript completed 2026-12-17T18:27:09Z

[Paper (PDF)](c9-fractional.pdf) · [LaTeX](main.tex) · [Finite checks](verify.py) · [Check transcript](verify.txt) · [Lean](lean/Competition.lean) · [Lean transcript](lean.txt)

## Product theorem

Suppose each graph in a strong product has a unique maximum independent set and its fractional clique cover number equals the size of that set. The product has a unique maximum independent set too. If all factor maxima are at most $q\ge2$ and a code falls $t\ge1$ short of the product maximum, the number of words outside that maximum is at most

$$
2ct\left\lceil2\log_2(2ct)\right\rceil^{1-1/c}-t,
\qquad c=2q-1.
$$

The bound is independent of the number of factors and of all denominators in the fractional covers. When $t=1$ all changes occur along one coordinate line. The previous [ordinary clique result](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/c9-cliques) gave a quadratic bound in $t$ and required a partition into cliques.

The proof replaces each symbol by its set of labels in a fractional cover with denominators cleared. Codewords give disjoint boxes in a product of label sets. At each uncovered point, witnesses for two changed directions must differ in one of those directions. This gives a counting inequality for words with few changed coordinates. Conditional entropy controls the other words.

## The nine-cycle

In the third strong power of the nine-cycle write $d=z-4y$ modulo nine. Prescribe all eighteen coordinate lines with $d\in\{0,2\}$, require a plane and a fractional clique cover of weight 81, and impose invariance under $(x,y,z)\mapsto(x,y+1,z+4)$.

| Additional requirement | Sharp alphabet size |
|---|---:|
| At least one maximum code | 630 |
| Exactly one maximum code | 621 |

There are 810 alphabets of size 630. Of these, 450 contain two planes, 270 contain four, and 90 contain six. None can be enlarged while retaining the fractional cover bound, even if the larger alphabet has no symmetry.

For a concrete example omit the following values of $d$ at each $x$.

| $x$ | Omitted values |
|---|---|
| $1,3$ | $3,4$ |
| $2$ | $3$ |
| All others | $4$ |

This gives 630 symbols. Delete $(0,0,8)$ to obtain **629 symbols**, losing translation symmetry. The remaining alphabet has a unique maximum code, the plane $d=2x$. Its Shannon capacity and fractional clique cover number are both 81, and its ordinary clique cover number is 90. Every fractional cover of weight 81 must be tight along the eighteen prescribed lines. Thus the product theorem applies even though no ordinary cover of size 81 or strictly stronger fractional coverage of all off-plane symbols is possible.

The unrestricted nine-cycle capacity conjecture remains open. The preprint gives no improvement to the known unrestricted fourth- or fifth-power bounds. The maximum alphabet size under a fractional cover of weight 81 and uniqueness alone is also unresolved.

## Evidence and prior work

- [Bohman, Holzman and Natarajan (2009)](https://holzman.technion.ac.il/files/2012/09/maxindejc.pdf) classify the maximum codes in the cube. Their [2013 paper](https://doi.org/10.37236/2598) gives the capacity conjecture.
- [Mergen](https://www.gokhanmergen.com/agentic-information-theory/papers/shannon-capacity-c9-bounds.html) studies local product rigidity. Earlier papers give [strict fractional coverage examples](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/c9-exchanges) and the [ordinary clique classification](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/c9-cliques).
- On 17 December 2026, searches covered the web, arXiv full text, GitHub files and GitHub commits. Terms included Shannon capacity, nine-cycle, C9, 629, 630, fractional clique cover, product stability, rigidity, strong products and unique maximum independent sets. The searches were incomplete and priority is uncertain.

## Reproduction

Use Python 3.10 or later, pdfLaTeX and Lean 4.33.1 with Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`. Run from this directory with Mathlib on the Lean search path.

~~~sh
python3 -I verify.py | diff -u verify.txt -
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=c9-fractional main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=c9-fractional main.tex
~~~

Python directly checks all three examples and the count of 810 alphabets from the classification. The proof of completeness is in the paper. Lean checks the one-line extra-anchor inequality, the pointwise witness count and the final summation given the corresponding hypotheses. The reduction to those hypotheses, the entropy estimate and the nine-cycle application remain outside Lean. All four axiom reports use only standard Lean axioms.

OpenAI Codex developed this preprint and its checks. Independent expert review is outstanding.

## Formal scope

Counting and competition lemmas for witnesses and the resulting summation. The product theorem and classification are not fully formalized. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
