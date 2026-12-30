# Covering subsets by consecutive letters of a cyclic word

This unrefereed manuscript is a proposed solution of Problem 2 and the covering part of Problem 3 from [Dębski and Lonc (2016)](https://doi.org/10.1007/s00373-016-1727-6). It also gives asymptotics for two stricter minima discussed by [Stevens et al. (2002)](https://doi.org/10.1016/S0012-365X(02)00298-4).

Read [the paper](covering-cycles.pdf) or [its TeX source](main.tex). [The prior-work note](PRIOR-WORK.md) describes the overlap and the limits of the priority check. The proofs require no computer search. The claims still need independent human review.

## Statements and proof map

The symbols of a word belong to an alphabet of size \(n\). A set of size \(k\) is covered if its members appear in some order in \(k\) consecutive positions. A strict covering also requires every window of that length to have distinct symbols, including across the join of a cyclic word.

* Theorem 1 gives the minimum cyclic length \((1+O(n^{-1/4}\sqrt{\log n}))\binom nk\) uniformly for \(1\le k<n\). The same holds for strict cyclic coverings except when \(k=n-2\). For unrestricted coverings with fixed \(s=n-k\ge2\), the relative error is \(O_s(n^{-1/2})\). Sections 2–6 give the constructions and estimates.
* At \(k=n-2\), Theorems 2 and 3 give respective leading constants \(3/4\) and \(2/3\) times \(n^2\) for strict cyclic and strict linear words. Sections 7–9 give matching upper and lower bounds. In the strict convention the difference contradicts the first inequality in Stevens et al., Lemma 13. The argument does not challenge Dębski and Lonc's unrestricted convention.
* Proposition 4 gives the finite lower bound \(n^2/2+n-3\) for strict cyclic coverings with \(k=n-2\) and even \(n\ge8\). Section 8.2 gives an elementary proof independent of the asymptotic argument.

The manuscript makes no claim to the fixed-complement packing part of Problem 3 or to exact universal cycles in the general case.

## Reproduction

Run the following commands from this directory. The checks require Python 3.9 or later with the standard library. Use an ordinary TeX Live installation with pdfLaTeX and Latin Modern for the paper.

~~~sh
sh verify.sh
pdflatex -interaction=nonstopmode -halt-on-error -jobname=covering-cycles main.tex
pdflatex -interaction=nonstopmode -halt-on-error -jobname=covering-cycles main.tex
pdflatex -interaction=nonstopmode -halt-on-error -jobname=covering-cycles main.tex
~~~

The supplied [transcript](check.txt) records the four exact checks.

* [check_gaps.py](check_gaps.py) constructs and checks the marked Euler tours, composition counts and all windows for \(2\le k\le n\le15\).
* [check_slots.py](check_slots.py) verifies the orbit formula and every output window for examples with two, three and four moving centres. It also checks rearrangements with a fixed random seed.
* [check_translations.py](check_translations.py) checks the full table of omitted pairs in the first block for every admissible parameter pair through \(n=160\), and the complete cyclic word through \(n=50\).
* [check_linear.py](check_linear.py) checks the strict linear construction for \(5\le n\le160\). It reconstructs the signed displacements, crossings, upper bounds on incoming multiplicities and level inequalities in both time directions through \(n=80\).

These finite checks illustrate and test parts of the arguments. The asymptotic, probabilistic and geometric steps are mathematical proofs in the manuscript.

Zachary J. Lewis directed the investigation. OpenAI Codex and its parallel agents developed the proofs and constructions, performed internal checks and prepared the text.
