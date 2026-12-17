# Six summands and generalized Sidon sets

[Paper](erdos866.pdf) · [LaTeX source](main.tex) · [Finite checks](check.py) · [Expected output](check.txt)

This unrefereed preprint concerns [Erdős Problem 866](https://www.erdosproblems.com/866). We use **distinct integer summands**, including zero and negative integers. Given a subset of $[1,2N]$, we ask whether it contains all pairwise sums of $k$ such integers. The summands need not lie in the subset.

Write $g_k(N)$ for the smallest surplus above $N$ that guarantees a witness. Among avoiding sets containing both even residue classes modulo four, let $M_k(N)$ denote the largest attainable surplus. The function $F_s(D)$ is the maximum size of a subset of $[1,D]$ avoiding all pairwise averages of $s$ distinct integers. In particular, $F_4$ is the usual $B_2[2]$ extremum, allowing at most two unordered representations per sum, including doubles.

| Quantity | Proposed estimate |
|---|---|
| Unrestricted threshold $g_6(N)$ | $F_4(\lceil N/2\rceil)+O(1)$ |
| Mixed maximum $M_6(N)$ | $F_4(\lfloor N/6\rfloor)+O(1)$ |
| Mixed maximum $M_7(N)$ | $F_5(\lfloor N/6\rfloor)+O(\sqrt N)$ |

At six, using both even classes costs a positive multiple of $\sqrt N$. A largest avoiding set eventually has all its evens in one class modulo four and omits only a bounded number of odd elements. The sharp constant at six and the order of growth at seven remain unresolved here.

## Proof and prior work

The square-root order for six is classical. [Choi, Erdős and Szemerédi, Theorem 4](https://www.renyi.hu/~p_erdos/1975-39.pdf) used equal-sum pairs and a Sidon construction. [Van Doorn](https://arxiv.org/abs/2605.00040) distinguishes integer summands from positive ones. [Koch](https://doi.org/10.5281/zenodo.24543678) treated the half-sum comparison. [Cinna Davis](https://itsdavis.com/solved-conjectures/results/erdos-866-pairwise-sums/) obtained a [bounded-error unrestricted reduction at seven](https://itsdavis.com/solved-conjectures/results/erdos-866-pairwise-sums/rigidity/) and excluded mixed sets close to the maximum. This note uses those methods, in particular the interior extension and the cube incidence estimate.

The new step proposed here uses a half-value of the exceptional parity together with two members of the main class. Varying both members tests the whole interval. Just beyond the one-third cutoff, a lower group supplies fixed summands while the two variable members come from the upper group. This leads to a separate estimate of the mixed maximum and a matching construction up to the errors shown above.

Searches on 17 December 2026 included GitHub code, issues, arXiv, the original problem and paper, aiXiv and the linked research notes. The Koch deposit's PDF was unavailable in this search. Its scope was checked through its abstract, Davis's [source comparison](https://itsdavis.com/solved-conjectures/results/erdos-866-pairwise-sums/sources/) and the [GitHub discussion](https://github.com/1337isnot1337/solved-conjectures/issues/1364). Priority is uncertain.

## Reproduction and scope

Run the following in this directory with Python 3.10 or later and pdfLaTeX.

~~~sh
python3 check.py
pdflatex -jobname=erdos866 main.tex
pdflatex -jobname=erdos866 main.tex
~~~

The script checks the four-average equivalence on all 2,048 subsets of $[1,11]$. It checks the single-class examples for $2\le N\le16$ and the mixed examples for $12\le N\le43$, enumerating all permitted base subsets in those ranges. The graph search allows arbitrary integer summands by bounding the smallest and largest using the bounds on the pair sums. These finite checks do not establish the asymptotic theorems. The analytic proof has not been independently peer reviewed or formalized. OpenAI Codex assisted with mathematical exploration, writing and checking.
