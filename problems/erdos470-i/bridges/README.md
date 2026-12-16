# Erdős 470(i) — excess two and deficiency two

**Candidate computer-assisted proof of a partial result, 15 December 2026.** The existence of odd weird numbers remains open.

Let $n>3$ be odd and $|\sigma(n)-2n|=2$. The [paper](bridges.pdf) ([LaTeX](main.tex)) claims all three restrictions.

- At least seven distinct primes divide $n$, with no bound on the exponents.
- If exactly seven primes divide $n$, one of the first three has exponent at least four.
- If $3\nmid n$, at least ten distinct primes divide $n$.

An odd number of excess two is automatically weird. [Li, Ma and Zhang](https://doi.org/10.5486/PMD.2013.5125) had shown this requires at least six distinct primes. [ProofAtlas](https://www.proofatlas.ai/collaboration/odd-weird-numbers/) reports finite exponent searches for six and seven prime bases. See [notes](notes.md) for the provenance, relation to part II and search log.

Run **./verify.sh** with Python 3.9 or later. This repeats the two complete integer calculations in about two minutes on the development machine. Both check unbounded exponents, use different terminal routines and compare output to saved transcripts. Both programs are by the same author and share the main mathematical bounds. There has been no outside review or formal verification.
