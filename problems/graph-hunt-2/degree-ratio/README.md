# Signless Laplacian radius divided by the degree-ratio Sombor index

**Candidate solution, 2026-12-15.** [Paper](degree-ratio.pdf), [LaTeX](main.tex), [integer checks](check.py) and [output](check.txt).

[Wang and Jahanbani, Conjecture 1 on pp. 395–396](https://match.pmf.kg.ac.rs/electronic_versions/Match98/n1/match98n1_379-396.pdf) proposes that a path for $3\le n\le6$ and a suitably chosen balanced spider for every $n\ge7$ maximize $q(T)/I(T)$ among trees of order $n$, with optimal hub degree tending to infinity. Here $q$ is the largest eigenvalue of the signless Laplacian, and $I=\sum_{uv}\sqrt{(d_u/d_v)^2+(d_v/d_u)^2}$. Table 1 checks orders three to ten. The journal PDFs for the 2027 issues were available by the search date.

* The first failure is at 15. Take a degree-five hub with ordinary legs of lengths two, two, two and three. Give its fifth neighbor two legs of length two. Its quotient exceeds 0.21829. The best spider is below 0.21824.
* For every larger order some tree also beats every spider. A finite comparison covers orders 15 to 100. The proof from 101 onward uses only inequalities, and the order-15 witness also has a stand-alone rational certificate.
* The maximum quotient is asymptotic to $c n^{1/\phi-1}$ with an explicit sharp constant, where $\phi$ is the golden ratio. Every maximizing sequence has maximum degree asymptotic to $x_* n^{1/\phi}$ with the constant in Theorem 2. Among spiders the optimal hub degree grows as $\sqrt{2\sqrt2\,n}$.

* For every order the best spider has degree $L-1$ or $L$, where $L=\lfloor(8(n-1)^2)^{1/4}\rfloor$. Section 6 selects the unique winner by a radical comparison. The unrestricted winners at 16 and 17 have one fork with the remaining ordinary legs of lengths $(2,2,3,3)$ and $(2,2,2,2,3)$, respectively.

## Derivation and source log, 2026-12-15

The first approach used the sum of endpoint degrees to bound the spider's spectral radius. Allowing the hub's neighbors to have degree three saved a quadratic term in the index and produced the family from 101 onward. Repeating the tradeoff further down suggested subtracting $\sqrt2$ on each edge and minimizing the remaining cost of a branch with a given external degree. Following a path to its first degree drop proved the exact recurrence. Balancing its two leading terms gave the golden-ratio power, and the contraction of the normalized recurrence fixed the constant and showed there is room to pad the minimizing trees to the required order. Finally I tested mixed branches and used exact matrix pivots to locate the first failure. Diminishing increments along a leg extend the comparisons to unbalanced spiders.

* [Wang and Jahanbani, MATCH 98 (2027), 379–396](https://doi.org/10.46793/match.98-1.26326) supplies the target, numerical baseline, and Lemma 5 on the edgewise lower bound.
* [Nyauli and Buragohain, MATCH 97 (2027), 135–164](https://doi.org/10.46793/match.97-1.04126) defines the index. [Ali et al., MATCH 97 (2027), 639–656](https://doi.org/10.46793/match.97-2.10926) studies the fixed-order index alone. Searches also returned [Gutman's extremal-index article](https://www.researchgate.net/publication/408072472_Extremal_Degree-Ratio_Sombor_Index_Trees) and [Shao and Jahanbani's corrections and bounds](https://match.pmf.kg.ac.rs/electronic_versions/Match97/n2/match97n2_657-675.pdf). These address related index questions.
* [Feng and Yu, Lemmas 2.9–2.10](https://doiserbia.nb.rs/img/doi/0353-8893/2007/0353-88930718046F.pdf) gives an earlier Laplacian path recurrence and balancing argument. I found this overlap in a follow-up search and give the calculation for the needed parameter range. No originality claim for the spectral estimates or leg balancing.
* Before and after derivation I searched the exact title, authors, conjecture, balanced spider, DRSO, maximum degree and minimum index, signless Laplacian radius quotient, degree-ratio tree extremals, symmetric division degree, golden ratio, counterexamples, errata, 2026 and 2027, arXiv, GitHub and Zenodo. I found no answer to this conjecture or matching unrestricted asymptotic result. Priority remains uncertain.

### Additional derivations, 2026-12-15

The second computation replaces the original multiset generation and pivots with leaf extension and exact determinant polynomials. For a fixed hub degree I first replaced the balanced spider's eigenvalue by its infinite-leg limit. The resulting function has explicit crossings. To decide the last two degrees, the row deficit at the leaves bounds the error exponentially, while the product of the signed radical sums bounds the separation from below by a power of the degree. A finite check joins these estimates to the small orders. A second literature search for the optimum degree, starlike and balanced trees, the spectral quotient, citations, counterexamples and errata again found only the original question and related extremal index papers. Priority remains uncertain.

## Verification and next action

~~~sh
python3 -B check.py | diff -u check.txt -
python3 -B polynomials.py | diff -u polynomials.txt -
python3 -B spider_rule.py | diff -u spider_rule.txt -
~~~

All three scripts use only the Python standard library. Rooted multiset generation adapts this project's [triplet index checker](../triplet-sombor/check.py). The spectral pivot and interval code was written here. The first script covers all centroid-rooted trees of orders 3 to 15, compares explicit witnesses with all balanced spiders through 101, and independently checks the branch excess lower bound on every centroid-rooted tree through 13. The manuscript explains coverage and strict comparisons. These checks are part of a proposed proof, pending independent review. The [second checker](polynomials.py) independently reproduces the first threshold and extends the enumeration to 17. The [degree comparison](spider_rule.py) checks the finite ranges of Section 6 and supplies the function `spider_degree(n)`. It imports the first checker's spectral bounds only for comparisons through order 43. The two implementations were produced within the same project. Next steps are a separate mathematical review and determining the structure of the unrestricted maximizers beyond order 17.
