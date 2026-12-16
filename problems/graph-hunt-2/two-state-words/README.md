# Word probabilities with two classical states

**2026-12-15 · Candidate proof awaiting independent review.** [Paper](two-state-words.pdf) · [LaTeX](main.tex) · [Finite certificate](certificate.txt) · [Verifier](verify.py) · [Generator](check.py) · [Output](check.txt)

Let $D>2$ be the minimum number of states needed to produce a prescribed word on a finite alphabet with certainty. The proposed two-state upper bound is $8/27$ for $D=3$ and $(1-1/k)^{k-1}/k$ for $D\ge4$, where $k=\lceil D/2\rceil$. The one-tick word of length $D$ attains this bound. This covers every binary word at dimension two in Conjecture 1 of Vieira and Budroni. Section 6 extends the theorem to arbitrary finite alphabets. The same threshold is attained over any alphabet with at least two symbols. Thus a probability above $8/27$ forces the existence of a two-state deterministic realization. The comparison for arbitrary words at dimensions three and above remains open here.

## Sources and status checked on 2026-12-15

- [Vieira and Budroni (2022), sections 2–4, Conjecture 1 and Observation 3](https://arxiv.org/abs/2104.02467v2) give the binary model, deterministic complexity, enhanced multicyclic comparison and supporting numerical evidence. [Budroni, Vitagliano and Woods (2021)](https://arxiv.org/abs/2005.04241v2) give cyclic constructions. The formulas agree with [Vieira Barbosa's 2024 thesis, equations (2.36) and (2.37)](https://doi.org/10.25365/thesis.76733).
- The [project's one-tick manuscript](../one-tick-range/main.tex) already established the comparison when the tested word itself has just a final one after a run of zeros. Its two-state section uses affine dependence on the first-step probability, the two eigenvalues, and the integral in the proof of [Yu, Theorem 5](https://arxiv.org/abs/0909.4570). I adapted that analysis to bound probabilities before and after an extra run.
- Searches before and after the derivation covered the conjecture by name, deterministic complexity in temporal correlations, two-state hidden Markov word probabilities, enhanced multicyclic models, and run and alternation bounds. I found no prior proof for all two-state words. Priority remains uncertain.

## Derivation on 2026-12-15

The lead project agent suggested classifying the first prefix of complexity greater than two by a constant run breaking, an initial symbol followed by such a run breaking, or an alternation breaking. The first two families contain a one-tick substring. That observation gives a uniform bound but loses dependence on the full complexity. I obtained a sharper estimate when a run of length $n$ has opposite symbols on both sides, and another for a run followed by one opposite symbol and a longer repeat of the run. These use the eigenvalues and the feasible interval for the first row sum.

For an alternating prefix I found that when the largest row sum $M$ of $AB$ exceeds $1/4$, the same row maximizes the row sum of $AA$, so the latter is at most $1-M$. This gives the exact scale by maximizing $M^k(1-M)$. Splitting off the shortest violating prefix repeatedly lets the estimates multiply. The case of a single split requires controlling the final tail. This reduces to 84 short words or prefixes where the stated inequality follows from the certificate.

I checked the binary estimates and strengthened the 84 comparisons to strict inequalities. This took six more boxes than the original non-strict certificate. I then extended the proof to words on any finite alphabet. Merging labels does not generally preserve the complexity. Instead, I used merging only for bounds on a short factor. Assigning each letter a maximizing row gives product estimates for the remaining symbols. A convex interpolation in (7) and the use of a common row in (8) handle the cases when one new symbol occurs only once.

A further search on 2026-12-15 covered the [published paper](https://quantum-journal.org/papers/q-2022-01-18-623/), its [Conjecture 1](https://arxiv.org/pdf/2104.02467v2#page=6), later work on time-ordered processes, classical word probabilities, deterministic complexity, and finite-alphabet versions of the comparison. The original measurement model has binary outputs. The arbitrary-alphabet statement is an extension proposed here. No earlier proof was located. Priority remains uncertain.

## Exact finite verification

Run from this folder.

~~~sh
python3 -B verify.py
~~~

The verifier independently generates the required cases from deterministic path and cycle descriptions and checks 7,803 terminal boxes by exact rational arithmetic. Each tree partitions six conditional probabilities into boxes. On a terminal box, interval bounds on the two possible suffix probabilities are propagated backwards. The check covers the whole parameter cube, including arbitrary initial laws and zero-probability conditioning events.

To regenerate the certificate and compare the reported counts, run the following commands. The generator rewrites `certificate.txt`.

~~~sh
python3 -B check.py | diff -u check.txt -
python3 -B verify.py
~~~

The finite verification is part of the argument and covers only the 84 retained cases. Neither implementation formally checks the general reductions or the spectral estimates. The internal review checked the negative eigenvalue endpoint, the tails of complexity at most two, and regeneration of the subdivision trees. Independent mathematical review remains outstanding.

The separate [alphabet diagnostic](alphabets.py) generated all 820,987 symbol patterns of lengths one through eleven up to renaming. It tested the reduction for the 818,940 patterns with at least three symbols, using a separate path and cycle search for complexity. Compare `python3 -B alphabets.py` against [alphabets.txt](alphabets.txt). This diagnostic tests the cases, leaving the matrix estimates and the passage to arbitrary lengths to the paper.
