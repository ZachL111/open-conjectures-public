# The largest modulus in a disjoint covering system with one repeated modulus

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Manuscript](hashimoto.pdf) · [LaTeX](main.tex) · [Exact calculator](maximum.py) · [Finite checks](check.py) · [Transcript](check.txt)

## Question and result

Suppose residue classes of moduli at least three partition the integers. The largest modulus $n$ occurs exactly $m$ times, and each smaller modulus occurs at most once. Let $M(m)$ be the maximum $n$ when at least one smaller modulus occurs, with value zero for an empty class.

Theorem 1 proves $8n \le (2m-1)^2$. Every maximizer in the nontrivial class has $n=2^a3^b$ with both exponents positive. If systems with all moduli equal are included, the class remains empty at two repetitions. The maxima at three and five repetitions become three and five. The all-equal system at five is the single exception to the restriction to primes two and three under this convention.

Theorem 2 gives the exact maximum by testing at most five candidates. It also gives the sharp limiting constants

$$
\liminf_{m\to\infty}\frac{M(m)}{m^2}=\frac{24}{121},
\qquad
\limsup_{m\to\infty}\frac{M(m)}{m^2}=\frac12.
$$

For example, $M(13)=72$ and $M(14)=36$. Requiring exactly $m$ copies can make the maximum decrease when the multiplicity increases. Section 9 derives a lower bound on the uncovered density of disjoint distinct residue classes in terms of their common period.

## Relation to previous work

[Yu Hashimoto](https://arxiv.org/pdf/2603.26043v2#page=13) proved finiteness for fixed multiplicity and asked for the optimum in Problem 4.1. Conjecture 4.2 concerns a maximizer supported on two and three. The manuscript answers the question and proves the conjectured restriction for every nontrivial maximizer. The all-equal exception at five follows already from the small cases of [Porubský](https://www.dml.cz/handle/10338.dmlcz/126521).

The projection uses the classical compression of [Rogers](https://terrytao.wordpress.com/2026/01/19/rogers-theorem-on-sieving/) and [Simpson](https://doi.org/10.1016/0012-365X(86)90079-8). Section 4 bounds the coset sizes available in the projected complement using an order-three block and a row with only one free binary position. Sections 5 and 6 compare every nonsmooth period with a larger smooth period at exactly the original multiplicity, with the exception above.

[Ekhad, Fraenkel and Zeilberger](https://arxiv.org/pdf/1511.04293#page=2) tabulated systems through 32 repetitions. The bound gives $n\le496$ throughout that range. Section 10 checks that all 395 nontrivial lists of moduli agree with the authors’ [Maple output](https://sites.math.rutgers.edu/~zeilberg/tokhniot/oBFF1.txt). Different residue assignments with the same list of moduli count once.

The proof uses disjointness. Covering problems allowing overlaps, including the Erdős–Selfridge odd covering conjecture, lie outside the theorem.

## Verification

Use Python 3.9 or later. All programs use the standard library.

```sh
sh verify.sh
python3 -B maximum.py 13 --witness
python3 -B maximum.py 1000000
```

The calculator returns the nontrivial optimum. With `--witness` it gives all smaller moduli and one assignment of residues. Fill the unused residues of the indicated period with the repeated classes.

The verification script compares its output with `check.txt`. It checks the numerical comparisons and sample subset intervals, enumerates all nontrivial records through 32 repetitions within the proved bound, and cross-checks the five tests and the constructed witnesses against independent subset sums through 4,096 repetitions. The general mathematical proofs are independent of the software.

The default run checks a saved digest of the reference records. To compare each record directly, save the linked Maple output as `oBFF1.txt` and run

```sh
python3 -B check.py --maple oBFF1.txt
python3 -B check.py --list
```

Each normalized record is the tuple of multiplicity, period and smaller moduli in increasing order. The digest is SHA-256 of the numerically sorted tuples in ASCII decimal, comma separated without spaces, one line per tuple ending in LF.

Run `tectonic main.tex` to build `main.pdf`. The accompanying copy is named `hashimoto.pdf`.

At Zachary J. Lewis’s direction, OpenAI Codex selected the problem, developed the mathematics, searched the literature, wrote and ran the programs, checked the argument in separate AI passes and drafted the manuscript. Independent human review of the proofs and priority is outstanding.
