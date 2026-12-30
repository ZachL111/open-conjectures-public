# Prime divisors in saturated disjoint covering systems

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Manuscript](beebee.pdf) · [LaTeX](main.tex) · [Finite checks](check.py) · [Transcript](check.txt)

## The questions

Can residue classes of distinct moduli at least five partition the integers with the sum of the reciprocal moduli equal to one? Can such a partition with distinct moduli greater than one and reciprocal sum one have greatest common divisor one, or use infinitely many different prime factors?

These are Questions 1, 2 and 4 on page 6 of [Fraenkel and Simpson](https://doi.org/10.1090/S0002-9939-1993-1148023-8). They attribute Questions 1 and 2 to [Beebee](https://doi.org/10.2307/2323066). [Filaseta and Kalogirou](https://arxiv.org/pdf/2407.15280#page=27) discuss the minimum-modulus question after proving the Davenport conjecture for finite covers.

## Result

The proof gives a negative answer to all three questions. For a finite or countable pairwise disjoint family of distinct moduli $m_i\ge2$, put

$$
\Delta=1-\sum_i\frac1{m_i},
\qquad
\Delta_3=1-\sum_{i:\,m_i=2^a3^b}\frac1{m_i}.
$$

Theorem 1 proves $\Delta\ge e^{-1460}\Delta_3$. If every modulus is at least five, the reciprocal sum is at most $1-e^{-1500}$. The constants are explicit and were chosen for simplicity.

For a saturated family, meaning one with reciprocal sum exactly one, the inequality forces every modulus to be supported on two and three. Coprime congruence classes always meet, so all the moduli have a common prime divisor. For saturated exact systems this makes the classification already given by Fraenkel and Simpson in their Theorem 1 exhaustive.

The statement concerns reciprocal sums. The density of an infinite union can exceed the sum of its constituent densities. Infinite exact systems with reciprocal sum less than one are outside the classification.

## Method and scope

Expose the prime-power coordinates of a finite common period in increasing order. At a fixed point a class in the layer for $p$ is compatible when its congruence already holds on all earlier coordinates. If a smaller prime has a compatible class, every compatible class at $p$ must include that smaller prime in its modulus. Otherwise two classes would meet by the Chinese remainder theorem.

The proof uses this restriction to control all later layers by one weighted moment bound. Conditioning on the coordinates at two and three retains the factor $\Delta_3$, even when this initial deficit is very small. Theorem 2 permits bounded repetition of individual moduli. Theorem 3 controls reciprocal sums by largest prime factor under bounded overlap, and Corollary 10 gives a compactness consequence.

[Simpson](https://doi.org/10.1016/0012-365X(86)90079-8) and [Rogers](https://terrytao.wordpress.com/2026/01/19/rogers-theorem-on-sieving/) provide the compression principle used for initial prime layers. Moment estimates in the [distortion method](https://doi.org/10.1007/s00222-021-01087-5) motivate the later analysis. The proof uses uniform measures on finite cyclic groups. It passes to countably many classes by taking limits of finite reciprocal sums.

Section 6.2 gives an alternative proof of the qualitative implication $\Delta_3>0\Rightarrow\Delta>0$ by combining the estimates of [Filaseta–Kalogirou](https://arxiv.org/pdf/2407.15280), [Balister and coauthors](https://arxiv.org/pdf/1811.03547#page=10), and [de la Bretèche–Ford–Vandehey](https://doi.org/10.4064/aa157-4-5). This combination gives much weaker dependence on the initial deficit. The main proof establishes a uniform linear inequality and treats repeated moduli and bounded overlap.

## Verification

Run `sh verify.sh` in this directory with Python 3.9 or later. It uses the standard library and compares its output with the transcript. The checks cover the explicit constants, coset compression and gcd sums on 4,950 nonempty sets, the exponent-tuple encoding, all 33,867 ordered graphs through six vertices, and 5,544 small congruence families. It also tests examples with multiple prime powers, repeated moduli and coprime moduli. These are checks of proof ingredients. The universal theorems have mathematical proofs independent of the program.

Compile `main.tex` with pdfLaTeX three times, or run `tectonic main.tex`. The accompanying PDF is `beebee.pdf`.

At Zachary J. Lewis’s direction, OpenAI Codex selected the problem, developed the mathematics, searched the literature, wrote and ran the checks and drafted the manuscript. Separate AI passes checked the argument and contributed to the simplification and bounded-overlap extension. Independent human review of the proofs and priority is outstanding.
