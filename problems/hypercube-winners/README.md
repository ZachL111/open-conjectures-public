# Local majority winners on Boolean cubes

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Candidate solution · Unrefereed preprint · Version 1**  
Published 2026-12-17T11:35:22Z · Original manuscript completed 2026-12-17T11:07:40Z

[Paper (PDF)](hypercube-winners.pdf) · [LaTeX](main.tex) · [Rational verifier](verify.py) · [Transcript](verify.txt)

## The comparison

[Conitzer, Lang and Xia, IJCAI 2011, Section 6](https://www.cs.cmu.edu/~conitzer/hypercubewiseIJCAI11.pdf#page=4) compare two ways to decide a collection of binary issues by majority. In one model, voters independently rank the complete outcomes uniformly. In the other, every edge of the cube receives an independent fair orientation. A local winner beats every alternative that changes just one issue.

The proposed theorem gives a strict advantage in the first model for **all odd electorates and all dimensions at least two**. One issue gives equality. It concerns existence, allowing several local winners. A candidate need not beat every vertex of the cube.

| Issues | Lower bound from rankings | Upper bound from independent edges |
|---|---:|---:|
| 2 | 0.9200 | 0.8750 |
| 3 | 0.7800 | 0.7660 |
| 4 | 0.7044 | 0.7040 |
| 5 | 0.7100 | 0.6820 |
| At least 6 | 0.7300 | 0.7220 |

## How to check it

Only vertices at distance two can win simultaneously with overlapping neighborhoods. Their two shared neighbors give the square of a common-opponent probability. A second moment suffices from dimension five on. The small cases take three more arguments.

- A skew-symmetric integral operator bounds the probability of a directed square.
- For two opposite faces, a pair of face winners that both lose vertically must have different positions. For adjacent positions, each shared opponent must split its two contests. Product-measure correlation gives the required upper bound.
- In dimension four, a quadratic lower bound on the indicator of a positive integer improves the ordinary second moment. A correction from the third, fourth and fifth score moments controls the two-neighbor overlap. The decimal thresholds are exact rationals. The smallest remaining gap is here.

To reproduce the checks, run these commands in this directory with Python 3.10 or newer. The standard library suffices.

```sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
```

The verifier exhausts vertex subsets in dimensions two through four, checks every edge orientation in dimensions two and three, and enumerates all 13,824 full-ranking profiles of the three-voter square. It verifies the rational bounds for the Gaussian comparison, moments and all the numerical inequalities in the case split. Five rational evaluations check each polynomial identity of degree at most four. This is separate from the analytic proof.

To rebuild the PDF run the following command twice with TeX Live and Latin Modern.

```sh
pdflatex -halt-on-error -jobname=hypercube-winners main.tex
```

## Sources and priority check

- The [original paper](https://ijcai.org/proceedings/2011/38) gives the unrestricted CP-net model and lower bound for independent edges in Section 5. Section 6 gives the ranking comparison after Figure 3. Its other conjecture on the limiting probability in the independent-edge model is outside this claim.
- The [mxym/math proof at 42962df](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/condorcet-joint-growth/PROOF.md) already establishes the comparison in sufficiently high dimension. Its [scope note](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/condorcet-joint-growth/SOURCES.md) credits earlier asymptotic and packing arguments. These results leave individual finite dimensions open. The proposed contribution is an explicit proof for all dimensions.
- [Kim and Shin, Theorem 1.1](https://arxiv.org/pdf/2610.29904#page=2) is used as a prior result for ordinary elections on three and five candidates. The paper is a preprint. Its proof is not independently certified here. [Maassen and Bezembinder](https://doi.org/10.1007/s003550100129) give the conditional score representation. [Plackett](https://doi.org/10.1093/biomet/41.3-4.351) provides the orthant derivative method. The document gives the short calculation for the two specific dimensions.
- Web and full-text arXiv searches covered the authors, HCW, majoritarian CP-nets, impartial culture, hypercubewise preference aggregation, local majority winners, and independent random orientations. GitHub code, issue and commit searches included `"hypercube Condorcet" "probability"`, `"majoritarian CP-net" "impartial"`, `"hypercubewise" "Conitzer"` and `"local winners" "Condorcet" "hypercube"`. The relevant code search hits were the mxym/math notes, indexes of the original paper and bibliographic lists. No issue or commit matches were returned for those four combinations.

OpenAI Codex and parallel research agents developed and reviewed this argument internally. No earlier proof for the full finite comparison was found. These searches cannot establish priority and can miss nonindexed or unpublished work. The result awaits independent human or formal review.
