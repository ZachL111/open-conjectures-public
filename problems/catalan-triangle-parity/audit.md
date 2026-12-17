# Source and referee audit

**Question.** Guo and Zeng, Factors of binomial sums from the Catalan triangle, J. Number Theory 130 (2010), [arXiv:0909.0307](https://arxiv.org/pdf/0909.0307v2#page=12), Conjectures 7.2, 7.3 and 7.4. The two arXiv versions agree on this section. The journal version was not available to us.

## Priority

Searches on 16 December 2026, before and after the proofs. Semantic Scholar lists 34 citing records and OpenCitations 17; OpenAlex refused requests that day. The fourteen citing papers on arXiv were read in full, the others as abstracts or open pages, and five journal papers as metadata only. None proves, refutes or corrects the three conjectures. Integrality of the quotients for all n is a theorem of Guo and Wang (2017) and is credited.

A later search on 17 December through OpenAlex, which answered then, found 32 citing records and nothing on the three conjectures. It found two older sources for the integrality at m = 0, p = 3, which version 2 of the paper cites.

## Round one, 16 December 2026

Two referees worked separately from frozen copies, read the conjectures from the rendered pages of the source and wrote their own programs before reading the proofs. One copy contained a deliberately false step, without either referee being told: the theorem for s = 1 was stated from n = 2 instead of n = 3, with the matching change in the proof. That referee found the statement and the first false sentence, and gave the values at n = 2.

| Item | Referee A | Referee B |
|---|---|---|
| Fidelity to the source | Stands | Stands |
| Conjectures 7.2 and 7.4 | Stand, own test for n up to 520 | Stand, own test for n up to 320 and 35 larger values up to 3,000 |
| Failure of the printed 7.3 | Stands | Stands, found again before reading |
| Corrected form for s = 1 | Stands after removal of the planted error | Stands |
| Imported theorem of Guo and Wang | Used as published, checked for n up to 14 | Used as published, checked for n up to 14 |
| Lean files | Stand, rebuilt | Stand, rebuilt |
| Programs | Reproduce, one check was empty | Reproduce |
| Credit and wording | Repair | Repair |

Repairs made:

- Both referees found that the recurrence behind the inner sums and the divisibility that follows from the chain identity are already in the source (its Theorems 1.2 and 1.3). The paper now says so at both places.
- Referee A found that the second program claimed to test the corrected conjecture for s = 4 but stopped at n = 220, while that case begins at n = 255. The range is now n up to 420, and the program prints the number of sums tested for each s and stops if a case is empty. Referee B had tested s = 4 for n from 255 to 420 and s = 5 at 19 values with separate code.
- The abstract now says which part of the odd case in Lean assumes the theorem of Guo and Wang, and which ranges were computed.

## Round two, 16 December 2026

A third referee read the repaired version, gave most effort to the case of even n, which is not formalized, and re-derived every step of it. The referee checked the imported theorem for n up to 12 and eleven pairs of exponents, the parity rules for n up to 160 and the full corrected congruence for n up to 420 and s up to 4 with separate code, and rebuilt the Lean files. The mathematics stands. Repairs made: the abstract and the README state that the exponent p is at least 2, or 3 when it is odd; the README says which failures of Conjecture 7.3 are proved and which are computed, and which Lean statements use a hypothesis; the second program now also checks the divisibility and not only the power of two; a corollary of the source that already iterates the recurrence is credited.

A fourth reader confirmed the changes after that report, the abstract, the README and this file against the theorems, and rebuilt the PDF and all transcripts from a clean copy. No further change was required.

## What is checked by machine

[Lean](lean/README.md) proves the chain identity, the parity of the chain sums for odd n, the corrected statement for s = 1 and the failure of the printed Conjecture 7.3, with no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. Conjectures 7.2 and 7.4 are proved in Lean for odd n under the divisibility theorem of Guo and Wang as a hypothesis. The case of even n is proved on paper only. The corrected conjecture for s at least 2 is open. No human referee has read the paper.

## Version 3 clarification, 17 December 2026

The proof of the corrected 7.3 is for s = 1. For higher s the article gives evidence on two finite ranges. The statement about the valuation at n = 2^a − 1 uses a = 2 through 8, s = 1 through 3 and r = 0, 1, 2. The index and summary now distinguish the refutation of the printed conjecture from the open extension. Both exact verification transcripts were reproduced.
