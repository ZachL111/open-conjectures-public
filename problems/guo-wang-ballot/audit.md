# Source and referee audit

**Question.** Guo and Wang, [arXiv:1705.06236](https://arxiv.org/pdf/1705.06236v1#page=15), Conjectures 7.7, 7.9 and 7.10. The printed journal text was not accessible. The arXiv text has one version.

## Priority

**Correction, 17 December 2026.** [ProbXiv, comment 1 on Guo and Wang's problem](https://probxiv.com/problems/factors-of-sums-and-alternating-sums-of-products-of-q-binomial), dated 17 August 2026, contains a model-generated argument for 7.9. The indexed text was readable during this review. The original page was offline. Its statement includes all positive lengths and exponents of odd total, both weights and every nonnegative j. Its use of q-Lucas and reflection within a block overlaps the proof here. The linear-phase case of 7.9 is a rediscovery. The phase extension for 7.9 follows by the same symmetry. The post does not address 7.7 or 7.10. No general claim of priority is made.

### Original search record

Two searches on 16 December 2026, the second after the proofs and aimed at the method: works citing the source and its companions in Semantic Scholar, OpenAlex and zbMATH, and papers on sums of q-binomial and q-ballot numbers at roots of unity. No proof or refutation of the three conjectures was found. The cancellation of reflected terms at a root of unity is a standard device and is credited.

## Round one, 16 December 2026

The draft of 15 December was first audited line by line and rewritten as a self-contained paper. Two referees then worked separately from frozen copies and wrote their own programs from the source. One copy contained a deliberately false step, without either referee being told: a hypothesis on the residue of the summation limit was dropped from the cancellation lemma. That referee found it, with the smallest counterexample, and noted that the theorems only use the lemma where it is true.

| Item | Referee A | Referee B |
|---|---|---|
| Fidelity to the source | Stands | Stands |
| Lemmas and both case tables | Stand after removal of the planted error | Stand |
| Interpolation argument and double roots | Stands | Stands |
| Imported theorem at j = 0 | Used as published | Used as published |
| Programs | Stand | Stand, labels to be corrected |

Own computations: referee A 1,120 cases of Conjecture 7.7, 1,200 of 7.9 and 10,752 of 7.10, with 4,820 cases of general integer polynomials; referee B 1,120, 1,668 and 36,432 cases. No failure.

## Round two, 16 December 2026

A third referee, on a different model, read the revised version and reported that the mathematics needs no repair. The cancellation lemma was tested on 60,000 random instances and the tables on every residue for d up to 600. Two sentences on the ranges covered by the second program were corrected, and a recent paper that uses the same device was added. The referee confirmed the final text.

## Scope

No part of this paper is formalized. The proofs use no computation. No human referee has read the paper.

## Version 3 verification, 17 December 2026

The ranges in Part P and the transcript were checked against the loops. For 7.9 there are 2, 4, 4 and 8 admissible exponent lists of lengths 1 through 4. The 18 lists, 12 values of n and two weights give 432 cases. The programs reject runs with assertions disabled. The proof for the cyclic sums still uses Guo and Wang's Theorem 1.2 at j = 0, with a separate argument at double roots.
