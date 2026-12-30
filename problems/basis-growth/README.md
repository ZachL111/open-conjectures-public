# Growth of restricted order and bounded-gap thresholds

Zachary J. Lewis · Independent researcher · Unrefereed preprint · 30 December 2026

[Paper](basis-growth.pdf) · [LaTeX](main.tex) · [Prior work](PRIOR-WORK.md) · [Finite diagnostics](check.py)

## How many distinct summands are enough?

An additive basis has ordinary order $h$ when $h$ is the least number of terms needed to represent every sufficiently large positive integer, allowing repetitions and using up to that number of terms. Restricted order prohibits repeats. Some bases have infinite restricted order.

Let $F(h)$ be the largest finite restricted order among bases of ordinary order exactly $h$. Let $k(h)$ be the largest, over sets whose exact $h$-fold sumset is cofinite, of the least number of distinct terms whose exact sums have bounded gaps.

**Theorem 1 in the manuscript gives matching bounds for both logarithms.**

$$\log F(h)=\Theta(2^h),\qquad \log k(h)=\Theta(2^h).$$

The bounded-gap question follows Conjecture 2 in the [Hegyvári–Hennecart–Plagne manuscript](https://www.cmls.polytechnique.fr/perso/plagne/Erdos-Burr.pdf#page=2). The first estimate sharpens the quantitative part of [Erdős problem 338](https://www.erdosproblems.com/338). The prior upper bounds of [Gao](https://github.com/Leo66Gao/solved-conjectures/blob/359bf5bf4e310a2fd4de54850ec3e604e6974ee0/erdos-338/sharp-boundedness.tex) and [Davis](https://itsdavis.com/solved-conjectures/results/hhp-restricted-sumset-gaps/proof/) have an extra factor $h\log(2h)$ on the right. Their constructions already give the needed lower scale. We make no claim about an asymptotic equivalent, a leading constant, or the separate characterization of equality of the two orders at general $h$.

## What the proof adds

Theorem 2 gives a progression of restricted sums with a uniform bound on both the number of terms and the common difference. That progression survives deleting any set of fewer terms than its common difference.

The key difficulty is to keep almost all the density of ordinary sums without assuming that their representatives are distinct. The proof adds random shifts and resamples repeated labels conditionally on a preserved sum. A weighted version of support peeling encodes the remaining repetitions. Bounds on the number of labels in every specified finite set then allow compatible choices across different orders and levels of representation frequency. The progression step builds on Chen–Yang–Zhao, Gao and Kneser. Section 7 adapts the existing mixed-radix lower construction.

## Reproduce the finite checks

Run the following commands inside this directory with Python 3.9 or later. The program uses only the standard library.

```sh
sh verify.sh
python3 -I -O -B check.py
```

The first command compares the output to [the recorded transcript](check.txt). The second prints the individual checks. The script uses explicit checks that remain enabled under Python optimization.

* Exact rational enumeration checks the two marginals, sum preservation, color restrictions and collision probabilities in a finite conditional-resampling example. It evaluates 80,626 ordered pairs within 229 cells.
* Exhaustive enumeration of 6,084 multisets tests the nonlinear costs and decoding in support peeling, including paths with five strict decreases.
* Exact integer dynamic programming and bitsets check payments and first-block coverage and exclusions for $h=6,7,8,9$.

These calculations exercise finite instances. The mathematical proof covers arbitrary bases and all orders. It has not been formalized or independently refereed.

To rebuild the PDF with a standard TeX installation containing Latin Modern, run the following command twice.

```sh
pdflatex -no-shell-escape -halt-on-error -jobname=basis-growth main.tex
```

## Attribution

At Zachary J. Lewis's direction, OpenAI Codex selected the problem, developed the mathematical proof, searched for earlier results, wrote the checks and drafted the paper. Separate AI reviews examined the argument. Further human review of the reasoning and its novelty is needed.
