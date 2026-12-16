# A sharp finite-memory bound for the first tick

**2026-12-15 · Candidate proof awaiting independent review.** [Paper](one-tick.pdf) · [LaTeX](main.tex) · [Exact checks](check.py) · [Transcript](check.txt)

For any time-homogeneous classical clock with $d$ internal states and any $L>d$, the proposed bound is

$$\Pr(0^{L-1}1)\le \left(\frac d{d+1}\right)^{d+1}< 1/e.$$

The bound is attained precisely at $L=d+1$ by the known one-way model, up to relabeling and the choice of where to go after emitting the first tick. This gives the one-tick case of the conjectural strict $1/e$ bound and an exact answer at the first length beyond deterministic memory. The comparison for arbitrary words and the exact one-tick optimum at each larger length remain open in this work.

## Sources and derivation on 2026-12-15

- [Budroni, Vitagliano and Woods, Phys. Rev. Research 3, 033051 (2021)](https://doi.org/10.1103/PhysRevResearch.3.033051), [arXiv:2005.04241v2](https://arxiv.org/abs/2005.04241v2), Section VI and Appendix B. The one-way clock and its probability are theirs.
- [Vieira and Budroni, Quantum 6, 623 (2022)](https://doi.org/10.22331/q-2022-01-18-623), [arXiv:2104.02467v2](https://arxiv.org/abs/2104.02467v2), Conjecture 1 and Observation 3. This supplies the comparison with enhanced multicyclic models and the proposed $1/e$ consequence. The theorem in this folder resolves only the stated cases.
- [Norris, Peres and Zhai, arXiv:1408.0822v1](https://arxiv.org/abs/1408.0822v1), Section 4. Their loop-erased path conditioning gives independent lists of excursions.
- [Yu, arXiv:0909.4570](https://arxiv.org/abs/0909.4570), proof of Theorem 5, gives the negative binomial mixture for independent geometric counts. This project's [reversible hitting-window study](../holroyd/main.tex) also uses Yu's mixture.
- I first considered a compound Poisson count of loops, since a strictly positive length can occur at only one index of a sequence of partial sums. For a finite-memory refinement I used the negative binomial mixture on the **counts of first returns** along the erasure. The proposed step is retaining excursion types, and therefore independent positive lengths, after mixing. Their partial sums still hit a fixed positive excess at most once. Equality forces unit self-loops at every state of a full-length erasure.
- Searches before and after derivation covered classical one-tick clocks, enhanced multicyclic models, the exact $d+1$ optimum, the strict $1/e$ bound, finite automata and first-hitting probabilities, including newer papers and errata. I located no earlier general proof for these cases. Priority is uncertain.

## Verification and next action

~~~sh
python3 -B check.py | diff -u check.txt -
~~~

The checker compares direct transition propagation with the full loop-erased path expansion through time nine in 3,203 clock/start cases. It enumerates all no-tick transition rows plus tick probability on the denominator-two grid for one and three states and denominator-three grid for two states. It checks the proposed extremal clocks through seven states and 720 successive negative binomial peak comparisons. Integer arithmetic is used for all path weights. These tests cannot certify the general proof.

The conditional independence of the marks and the equality classification have passed a second internal reading. Next investigate the memory needed for simultaneous return lengths and how that limits the probability at fixed larger times.
