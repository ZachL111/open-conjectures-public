# Minimum Wiener entropy in trees and graphs

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Proposed eventual classification · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:56:12Z · Original manuscript completed 2026-12-17T10:27:47Z

[Paper (PDF)](minimum-wiener-entropy.pdf) · [LaTeX](main.tex) · [Exact checks](verify.py) · [Output](verify.txt)

## Question and result

For each vertex, sum its distances to all vertices. Normalize these sums into a probability distribution. Which trees and which connected graphs of a given order minimize its Shannon entropy?

Stijn Cambie and Yanni Dong conjectured two eventual minimizers in [Conjecture 31 of arXiv:2208.12209v3, p. 13](https://arxiv.org/pdf/2208.12209#page=13), also [Conjecture 5.2 of the journal article, p. 17](https://www.researchgate.net/publication/388431832_On_the_main_distance-based_entropies_the_eccentricity-_and_Wiener-entropy), [Ars Mathematica Contemporanea 26 (2026), P1.06](https://doi.org/10.26493/1855-3974.3042.4c5).

The proposed proof covers both parts and classifies all minimizers for sufficiently large orders. It also gives the additive constant in the minimum entropy. All logarithms here are natural.

| Class | Eventual minimizing shape | Asymptotic length of the attached path |
|---|---|---|
| Trees | A path attached at the center of a star | $\sqrt{2n\log n}$ |
| Connected graphs | A clique joined to a path by a single edge | $\sqrt{n\log n}$ |

The proof does not determine the exact path length at each order, uniqueness of that length, or a numerical threshold. In particular the authors’ tentative threshold of 1,270 is outside the claim.

## Why the reduction matters

The known leading estimate allows many competing graphs. Section 2 bounds the entropy through its constant term by using the sorted transmission gaps and the mass that must remain even at low-transmission vertices. This forces one shortest path to account for nearly all the remaining mass. The exact comparison in Section 3 then allows a separate argument for each class.

The hardest part is Section 5. A vertex midway up a second branch can have almost zero first-order gain when moved into the clique. The individual relative entropy term pays for moving it. Other vertices near the far tip are appended to the path. A comparison of partial sums of the weights forces the permissible distance profiles to correspond to edges of a path joined to a clique. Section 6 optimizes the number of joining edges inside that family. This last optimization alone would leave open the comparison with every other graph.

## Novelty search on 17 December 2026

* The [original paper](https://arxiv.org/abs/2208.12209) provides the conjecture, the shapes and their numerical evidence. Its Section 4 establishes the leading asymptotic. Section 5 discusses the range of possible handle lengths and experiments on the family with a variable number of joining edges. We also checked the published wording of Conjecture 5.2 via the journal copy linked above. The publisher DOI was inaccessible directly.
* [Yanni Dong’s thesis](https://ris.utwente.nl/ws/portalfiles/portal/310311626/YDong_PhD_thesis_cover.pdf#page=125) states the problem as Conjecture 6.5. [Petrov’s study](https://essay.utwente.nl/95929/1/PETROV_BA_EEMCS.pdf) concerns experiments. [MathDB](https://mathdb.com/p/355852/the-asymptotic-broom-and-g-n-k-1-conjecture-for-minimum-wien) listed the problem with no posted solutions when checked.
* Searches included both spellings of Wiener entropy, normalized transmission entropy, brooms, clique and path joins, minimization, the author names, theorem numbers, the log-log correction, and site-specific queries for arXiv, Zenodo and GitHub. No earlier classification or more general result implying it was located. Majorization alone bounds the score but does not identify the graph. Results about degree or eccentricity entropy change the vertex weights.
* GitHub code, repositories, commits and issues were queried with `"Wiener-entropy" "Cambie"`, `"Wiener entropy" "broom"` and `"minimum Wiener-entropy"`. The [authors’ repository](https://github.com/yndongmath/wiener-entropy) accompanies their computations. [Issue 32077](https://github.com/the-omega-institute/trureturing/issues/32077) concerns a different distance weighting. Other matches included an arXiv feed and unrelated data. These searches cover indexed material and cannot certify priority.

## Reproduction and status

Run the following from this directory with Python 3.9 or later and the standard library.

```sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
```

The checks enumerate all connected labelled graphs of orders 2 through 6, including 1,441 trees. They check three truncations per graph, compare path-clique transmission formulas to graph distances up to order 18, and certify the order-38 result in Table 1 of the source by integer bounds on logarithms. At that order four joining edges win within the family. These are consistency checks only. The proof uses no computational assumption.

To rebuild the PDF run the following command twice with TeX Live and Latin Modern.

```sh
pdflatex -halt-on-error -jobname=minimum-wiener-entropy main.tex
```

OpenAI Codex and parallel research agents derived the argument and scripts. The computations and internal reviews are separate from independent expert review or formal verification. Priority and the mathematical claim remain subject to external scrutiny. Reviewers should start with the truncation error in Section 2 and the accounting for vertex pairs in Section 5.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
