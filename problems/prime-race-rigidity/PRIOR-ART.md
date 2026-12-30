# Prior work and scope of the claims

Search and internal review on 29 December 2026. No matching proof of the uniform size criteria or the full classification of projected laws was located. This is a provisional assessment. These are written mathematical arguments and the prime-counting consequences assume GRH and linear independence.

## Ordering probabilities

1. [Rubinstein and Sarnak](https://doi.org/10.1080/10586458.1994.10504289), Proposition 3.1, characterize permutation symmetry of the full limiting vector. This gives the known order-three examples. Equal chamber masses alone are weaker than invariance of the entire law.
2. [Lamzouri](https://arxiv.org/abs/1101.0836), Definition 1 and Conjecture 1, states the ordering version used here. Theorems B and C give existence of biased races and cases with specified fixed representatives. The subrace observation and signed covariance estimate used here are prior work. The new proposed result requires a biased triple inside every sufficiently large set, with no restriction on its residue ratios.
3. [Lin and Martin](https://arxiv.org/abs/1908.10902), Section 9, write down the equivalent three-way normal orthant expression. The angle formula alone is not claimed as new. Section 5 obtains an error of order $(\log q)/V$ for the centered two-dimensional comparison, then uses the triangle's side lengths to infer covariance constraints.
4. [Harper and Lamzouri](https://arxiv.org/abs/1509.07188) and [Ford, Harper and Lamzouri](https://arxiv.org/abs/1711.08539) study asymptotic uniformity and construct exceptional orderings. Their existential estimates do not establish bias for every contestant set in the ranges here.
5. The character-sum estimate used in the prime-ratio count is Montgomery–Vaughan, Multiplicative Number Theory I, Theorem 13.7. The remaining issue is finding a pair with a smaller arithmetic contribution when the modulus has large reduction fibers. The proof separates those fibers by revealing one prime-power digit at a time.

## Distributions and zero multisets

- [Feuerverger and Martin](https://utstat.toronto.edu/andrey/pubs/PrimesRace2.pdf), p. 568, separate equality of distributions from numerical coincidences of ordering densities. Theorem 2 of the preprint concerns their first question. The numerical question is not settled.
- Rubinstein and Sarnak's first-zero argument for Bessel factors is credited. For one fixed scalar observable, equal products first recover a multiset of scaled ordinates. Labels are recovered using the extra separation theorem.
- [Banks](https://arxiv.org/abs/2302.07073), Theorems 1.1 and 1.2, supplies the fixed-frequency Landau formula and a comparison for two characters.
- [Hexagon 2612.00259v2](https://hexagonmath.org/pdf/2612.00259v2), Lemma 3.1, already uses character orthogonality, a prime in a prescribed class and Banks's estimate for arbitrary linear combinations at a common scale. That case and the frequency-selection method are prior work. The additional argument separates arbitrary positive scales of the transformed zeros by choosing an exceptional-prime-free frequency using the six exponentials theorem.
- The classification keeps the mean vectors explicit. The uncentered full law cannot generally be recovered from the separate pair differences alone. The modulo-seven example in Section 1 and the accompanying check give a counterexample to such a strengthening.

## Searches and limitations

Sources included arXiv and full-text literature searches, author-hosted papers, journal records, Hexagon, public GitHub repository descriptions, README searches, commit messages and web-indexed GitHub content. Search terms included “unbiased prime number races”, “Shanks Rényi”, “Rubinstein Sarnak conjecture”, “Lamzouri”, “three-way”, “rigidity”, “equality of distributions”, “projected”, “zero multiplicities”, “scaled zero sets” and “dilations”. Some GitHub searches were rate-limited and the review cannot exclude private or unindexed work.

The direct size proof in Sections 5–7 does not use the converse from equality of laws. The conjecture for general triples remains open in this work. No assertion of independent peer review or machine verification is made.

## Prime-power refinement

The last theorem uses both the size of the selected ratio and the size of its von Mangoldt weight. A generic divisor estimate loses a subpower factor. If the product of two selected prime powers has two prime divisors, its exponents are assigned up to swapping the factors. If it has only one prime divisor, the required ratio of the two weights allows at most five ordered splittings. The finite checks include all candidate factors through 1,024. The argument also gives a necessary congruence condition when some pair has a particularly large common difference divisor.

## Related preprint in this collection

[Positive lower density in the Shanks–Rényi prime number race](../prime-races/) treats specified small prime moduli and the existence of strict orders on sets of positive lower natural density. The present paper concerns logarithmic densities and limiting distributions, with the additional linear independence hypothesis.
