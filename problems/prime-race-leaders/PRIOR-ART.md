# Prior work and scope of the claims

Search and internal review on 29 December 2026. The aim was to find a previous proof or a general theorem giving these statements by substitution. The searches did not establish priority. The manuscript is conditional and unrefereed.

## What was already known

| Source | Overlap | Further argument in the preprint |
|---|---|---|
| [Rubinstein and Sarnak, Chebyshev's bias](https://doi.org/10.1080/10586458.1994.10504289) | The random model and fixed-dimensional equidistribution. | Relative estimates for events whose probabilities tend rapidly to zero with a growing number of competitors. |
| [Lamzouri, Prime number races with three or more competitors](https://arxiv.org/abs/1101.0836), Proposition 5.1 and Lemma 5.3 | Signed arithmetic covariance formula. | A decomposition into reduction averages, ordinary multiplications and imprimitive terms. The latter terms require bounds at composite moduli. |
| [Harper and Lamzouri](https://arxiv.org/abs/1509.07188), Q3, Theorems 1.4, 1.6 and 1.7 | Leadership up to a small power, ordering of leading places and examples of bias. Their correlation estimates are inputs here. | Theorem 1.5 of Harper and Lamzouri already handles the Gaussian single-leader asymptotic with their correlation estimate. Section 2 supplies the full-range relative arithmetic comparison. Section 3 also treats a fixed number of leading places. The relative replacement works with singular covariance and controls errors using a tilt of only the selected leading block. |
| [Ford, Harper and Lamzouri](https://arxiv.org/abs/1711.08539), Theorems 1.2 and 1.3 and Section 3 | Multiplicative replacement, extreme orderings and averaging over extensions. The broad Ford–Lamzouri transition had already been proved under GRH and LI. | The critical scales within that transition, with constants at prime and power-of-two moduli. The soft ordering probability has derivatives independent of the outsider count. The conductor estimate uses conditional entropy. |
| [Leung, Joint distribution of primes in multiple short intervals](https://arxiv.org/abs/2401.04000), Corollaries 3.4–3.6 and p. 10 | Sharp threshold in the short-interval analogue. The paper explicitly distinguishes the outstanding refinement for residue classes. | The residue-class problem has an arithmetic covariance matrix whose conductor term contributes different scales for different modulus families. |

## Attempts to disprove or subsume the result

- The leadership result concerns a fixed, specified contestant and permits all reduced classes in the race. A uniform marginal does not force a uniform joint distribution for two leaders. The ratio for the pair $1,-1$ was checked using the signed antipodal covariance.
- A Gaussian approximation with an additive error alone does not give the claimed relative result. Section 2 compares smoothed probabilities multiplicatively and gives a lower bound for the probability being approximated.
- The full covariance is singular at full participation. Only the leading block is inverted in Sections 2 and 3. Section 4 inverts the full matrix solely in the smaller range of Theorem 2.
- The extremal ratios are over ordered tuples, so the constructions may choose the participant set. The result does not say that every set shows an extreme bias.
- The cited phase transition for short intervals does not transfer the necessary conductor bounds. The entropy estimate and matching constructions constitute separate arithmetic steps.

## Scope of the search

Searches covered arXiv metadata and full text, public author copies, journal records, Hexagon, indexed GitHub pages and GitHub repository and commit searches. Terms included “prime number races”, “Harper Lamzouri”, “leader”, “many contestants”, “sharp phase transition”, “extreme biases”, “Shanks Rényi”, “first k” and spelling variants. GitHub returned numerical investigations, weighted races and other prime-distribution problems. Some later searches hit a rate limit. Private work, unindexed uploads and papers under unrelated titles may have been missed.

## Langlands input

The pinned [challenge file](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637) formulates a grand Riemann hypothesis. The intended rank-one connection is through Hecke characters over the rationals and Dirichlet L-functions. The file alone is a statement of targets. Checking that file does not verify a solution in a different file or identify all formal objects with classical ones. Neither the preprint nor the local declaration check uses the upstream project to discharge GRH or linear independence.

## Related preprint in this collection

[Positive lower density in the Shanks–Rényi prime number race](../prime-races/) treats specified small prime moduli and the existence of strict orders on sets of positive lower natural density. The present paper concerns logarithmic densities and limiting distributions, with the additional linear independence hypothesis.
