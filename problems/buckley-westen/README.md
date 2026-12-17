# Strict Condorcet winners and the number of candidates

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Candidate solution · Unrefereed preprint · Version 1**  
Published 2026-12-17T10:56:09Z · Original manuscript completed 2026-12-17T10:24:11Z

[Paper (PDF)](buckley-westen.pdf) · [LaTeX](main.tex) · [Proof audit and tests](audit.md) · [Sources and novelty search](sources.md)

If four voters rank two candidates independently and uniformly, a strict Condorcet winner exists with probability $5/8$. The probability drops to $4/9$ with three candidates and $197/576$ with four. Theorem 1 says that **adding one candidate always lowers the probability**, for every fixed electorate of at least two voters under impartial culture.

An extra candidate can beat all the existing candidates even when none originally won. So comparing the two probabilities takes more than deleting a name from the ballot.

## What the paper covers

| Result | Status | Where |
|---|---|---|
| Strict-majority winner, even number of voters | Proposed proof of the outstanding case of the 1979 Buckley–Westen comparison in [Gehrlein, Conjecture 4.3](https://ub1.uvs.edu/site/local/ebooks/ER%20001045.pdf#page=130) | Sections 1–3 |
| Strict-majority winner, odd number of voters | [Kim and Shin, Theorem 1.2](https://arxiv.org/html/2610.29904v1). Their proof is included for completeness. | Section 3, final case |
| Any larger pairwise quota, including unanimity | Same argument as for even electorates | Section 3 |
| Sums of independent Bernoulli variables with arbitrary success probabilities | Proposed Gaussian intersection inequality using the Cramér transform of the sum | Section 2, Theorem 2 |

The four-voter values with three or more candidates also appear in [Maassen and Bezembinder, Table 2](https://www.math.ru.nl/~maassen/preps/condorcet.pdf#page=18).

A strict winner must defeat every rival. Kelly's version allows pairwise ties, which changes the question for even electorates. The paper holds the number of voters fixed throughout the candidate comparison.

## What to check first

Theorem 2 bounds the upper tail by a Gaussian probability. For two common shifts of log odds that give the same mass at the threshold, the Gaussian bounds add up to one. This is Corollary 4. It supplies the sign in the last integral in the first case of Section 3. Lemma 3 is the main analytic step behind that comparison.

The same comparison is used in the [companion proof for two-by-two tables](../hypergeometric-intersection/). That proof also needs a separate estimate because the table divergence and the ordinary Cramér exponent can differ.

## Reproduction and status

Run `sh verify.sh` in this folder with Python 3.11 or later, a POSIX shell, `mktemp` and `diff`. No external Python packages are needed. Run the following command twice with a standard TeX Live installation including Latin Modern to build the paper.

```sh
pdflatex -halt-on-error -jobname=buckley-westen main.tex
```

OpenAI Codex and research agents derived the proposed extension, wrote tests and reviewed the argument internally. No external referee or proof assistant has validated the claims. The search found prior results for the odd case and limiting regimes. It found no earlier proof for the full finite even-electorate comparison. This is a provisional assessment of priority.
