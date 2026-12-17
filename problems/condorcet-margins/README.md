# Condorcet winners and their narrowest victories

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Asymptotic results and partial solution · Unrefereed preprint · Version 1**  
Published 2026-12-17T11:35:22Z · Original manuscript completed 2026-12-17T11:03:09Z

[Paper (PDF)](condorcet-margins.pdf) · [LaTeX](main.tex) · [Exact checks](verify.py) · [Output](verify.txt)

## Main results

All voters submit independent uniform rankings. A strict Condorcet winner defeats every other candidate by a strict majority. The number of voters is $n$ and the number of candidates is $m$. Natural logarithms are used.

Theorem 1 gives a single asymptotic formula with relative error tending to zero whenever both sizes grow. The ordinary Gaussian prediction $\sqrt{8\pi\log m}/m$ is asymptotically correct **if and only if** $\log m=o(n)$. Theorem 1 also covers raising the required vote total against each rival by an integer $r=O(1+\sqrt{n/\log m})$ above strict majority.

The narrowest vote margin $M$ is the smallest difference between votes for and against the winner in a head-to-head comparison. Conditional on a winner existing, the proposed limits are as follows.

| Candidate growth | Narrowest victory |
|---|---|
| $\log m=o(n)$ | $M\sqrt{12\log m/n}$ converges in law to an exponential variable of mean one. |
| $\log m/n\to c$ strictly positive and finite | Above the minimum possible margin, the excess in units of two votes is asymptotically geometric. Its survival probability at integer $j$ is $e^{-2aj}$, where $(a/2)\coth(a/2)-1=c$. |
| $\log m/n\to\infty$ | The margin equals one for odd electorates or two for even electorates with probability tending to one. |

Section 5 also gives **partial progress** on Buckley and Westen’s voter-count comparison, [Gehrlein, Conjecture 4.5, p. 122](https://ub1.uvs.edu/site/local/ebooks/ER%20001045.pdf#page=130). For each fixed even $n$, adding two voters strictly increases the probability of a strict winner for all sufficiently large $m$ depending on $n$. The step uses the overlap of two independent weighted subsets. No general threshold or sign for all finite $m$ is claimed. The separate [candidate-count comparison](../buckley-westen/) concerns a different conjecture.

## Relation to earlier work and search record

The [existing GitHub note by mxym/math](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/condorcet-joint-growth/README.md) gives the exponent for arbitrary joint growth. Its [companion manuscript on logarithmic growth](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/condorcet-joint-growth/logarithmic-regime/PROOF.md) gives the same strict-majority constant at every fixed positive finite value of $\log m/n$, with its parameter corresponding to half the shift in our paper. We located the companion during the second GitHub check after deriving the expression. Its authors explicitly exclude the endpoint regimes. The shared shift, slice Jacobian at mean $n/2$, local limit idea and intermediate constant have precedent.

The proposed extension centers the shift at the actual integer threshold. Changing variables to the loss probability gives an exact beta weight. This lets the proof handle both endpoints, an unbounded ratio between the sizes, and a moving quota. No uniform remainder in a previously known fixed-ratio formula is assumed. The argument for consecutive fixed even electorate sizes is separate.

- [Pittel, Theorem 1.1(a), p. 3](https://arxiv.org/pdf/2506.20613#page=3) asks how the growth restriction in a Gaussian approximation can be relaxed. The result here characterizes *relative* Gaussian equivalence. It does not sharpen the absolute error term in Pittel’s claim. We use the classical leading formula recorded by [Hązła et al., Eq. (1.7)](https://doi.org/10.1007/s00440-020-00994-7), without relying on Pittel’s separate assertion in part (b).
- [Sauermann, Theorem 1](https://arxiv.org/pdf/2203.13713) treats fixed odd electorates. Section 5 adapts the scaling to fixed even electorates. The strict comparison between consecutive even constants requires the separate overlap argument. [Caizergues et al.](https://arxiv.org/abs/2505.06028) treat the opposite limit of fixed candidate count.
- [Kim and Shin](https://arxiv.org/abs/2610.29904) give odd-electorate monotonicity and useful log-odds derivative identities. [Maassen and Bezembinder](https://doi.org/10.1007/s003550100129) give the conditional integral. We use both methods with explicit attribution.
- The equivalent geometric problem concerns undominated points when at least half the coordinates determine dominance. [Hwang, Tsai and Chen](https://arxiv.org/abs/1111.6224) give a vanishing result in fixed dimension and a threshold for dominance in all but one coordinate. This differs from majority dominance at growing dimension.
- Searches covered web and full-text arXiv results on strict majorities, two additional voters, odd and even electorates, Sauermann’s constant, minimum winner margins, joint growth, logarithmic growth, and dominant skylines. GitHub code searches included `"Condorcet" "Pittel"`, `"Condorcet" "Sauermann" "constant"`, `"Condorcet winner" "elementary symmetric"`, and the names Buckley and Westen. In addition to mxym/math, the matches included a copy of Pittel’s paper, indexes and unrelated material. GitHub issues and commits were queried for Condorcet with Pittel, Sauermann, narrowest margin and joint growth. No earlier full proof of the proposed extensions was found.

## Reproduction and review

Run these commands in this directory with Python 3.9 or newer and the standard library.

```sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
```

The checks cover 288 exact evaluations of the Jacobian determinant and the tilt, derivative and beta density formulas. Independent enumeration checks the weighted overlap identity and its mean over 232,264 ordered subset pairs. The script also checks the inequalities for the small constants and the rational inequality through half-electorate size 1,000. These are finite checks of ingredients. The convergence claims depend on the analytic proof.

Run the following command twice with a standard TeX Live installation including Latin Modern.

```sh
pdflatex -halt-on-error -jobname=condorcet-margins main.tex
```

OpenAI Codex and parallel research agents derived and checked these arguments internally. The manuscript remains unrefereed and the search cannot certify priority. For independent review, prioritize the exceptional slice estimate on page 5, uniform integrability on page 6 and the weighted subset law on page 7.
