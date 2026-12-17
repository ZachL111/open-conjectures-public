# Source and referee audit

**Question.** Guo and Zeng, [arXiv:1008.3316](https://arxiv.org/pdf/1008.3316#page=10), Conjecture 6.2. Versions 1 and 2 of the arXiv text agree on it. The journal text was not accessible.

## Priority

A search on 16 December 2026 of the works citing the source in Semantic Scholar, OpenAlex and zbMATH, and of MathOverflow, GitHub and several registries of recent results, found no treatment of Conjecture 6.2. Related conjectures of the same authors in [arXiv:0909.0307](https://arxiv.org/abs/0909.0307), Conjectures 7.2 and 7.4, concern different sums and are cited.

## Round one, 16 December 2026

Two referees worked separately from a frozen copy and wrote their own code from the source before reading the proofs. The two used different models.

| Item | Referee A | Referee B |
|---|---|---|
| Fidelity to the source | Stands | Stands |
| Every lemma, the chain identity, the parity criteria | Stands | Stands |
| Imported facts | Stands | Stands, wording repairs |
| Programs | Stands, ranges to be stated | Stands |
| Lean project | Stands | Stands |
| Overstatement | Two sentences to be corrected | Two sentences to be corrected |

No mathematical error was found. Referee A rebuilt the Lean project from source, read all five modules, and proved separately in Lean that the main theorem gives the literal statements of the source, with the congruences modulo 2 and with b and c ranging over the nonnegative integers. Referee B rebuilt it as well. Their own computations cover n up to 600 for two parameter pairs, 300 random cases with n up to 200, and selected n up to 4,095.

Repairs made: the abstract and the verification section now say exactly which statements are formalized and which ranges the programs cover; the conjecture is introduced as restated in the notation of the paper; a remark that announced a second proof without giving it was removed; the description of the related conjectures was corrected; the last step of the chain identity and one summation identity were written out; a page range was added.

## Round two, 16 December 2026

A third referee read the revised version and found no mathematical error. The referee compared the proof with the source line by line and asked for a correct attribution: the recurrence in r, the values at r = 0 and the recurrence behind the chain identity are already in Sections 2 and 4 of the paper of Guo and Zeng. The introduction now says so and lists what is added here. The description of one program was also corrected. The same referee then checked the final text against the requested changes and reported that nothing remains to be fixed.

## What is checked by machine

The main theorem, the chain identity for odd exponents at least three, and the two counterexamples are proved in [Lean](lean/README.md) with no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. The remark on even exponents is proved on paper only. No human referee has read the paper.
