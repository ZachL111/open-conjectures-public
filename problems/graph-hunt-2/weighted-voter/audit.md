# Source and referee audit

**Question.** Ganesh, Hauert and Valla, [Swarm Intelligence 19 (2025)](https://doi.org/10.1007/s11721-025-00248-z), Section 2.1, Conjecture 1. The statement was compared with the open access text of the article on 16 December 2026, including the definition of complete graphs with loops, the ordering of the rates, the requirement that every option is held by at least one vertex, and the degree condition.

## Round one, 16 December 2026

Two referees worked separately from a frozen copy of the manuscript, the programs and the Lean file. Each wrote code for the model from the source before reading the proofs. One of the two copies contained a deliberately false step, without either referee being told, to test whether a wrong step would be noticed. The false step dropped a factor r in the coupling estimate. That referee found it, named the sentence and gave the correct constant.

| Item | Referee A | Referee B |
|---|---|---|
| Fidelity to the source | Stands | Stands |
| Urn law, recursion, Lemma 2, generator formula, strictness | Stands | Stands |
| Coupling, limits, open interval | Stands | Stands after removal of the planted error |
| Other regular graphs and the five-cycle | Stands, wording repair | Stands, same remark |
| Imported facts | Stands, page number not confirmed | Stands, page number not confirmed |
| Lean file against the text | Stands | Stands |

Changes made after round one: the number of frozen vertices is stated after each adoption; the abstract and the last section say that the direction on the five-cycle depends on the arrangement, with the other three arrangements added to the second program; the unconfirmed page number is replaced by a section number.

Referee A checked the chain of inequalities exactly for N up to 12. Referee B checked it on 1,055 exact cases and the generator formula at 3,640 states.

## Round two, 16 December 2026

A third referee, on a different model from the first two, read the revised version. No mathematical error was found. The referee checked 602 states and 1,804 identities exactly, and every state with positive i, j, k at N = 20 and N = 40 for six pairs of rates in floating point as an additional search for violations. Repairs requested and made:

* The sentence on loops in the source was unsupported. It now says only that loops would not matter.
* The two-option formula was credited to the source, which itself calls it not new. The paper now credits the biased voter model and the Moran model, following the source's own references.
* One value on the five-cycle came from a program only. It is replaced by a short argument that covers all three other arrangements.
* The continuity argument, not the coupling, gives the upper endpoint. The text now says so.
* The introduction states what is refuted and that the same expression remains in use as an approximation.
* Clearer wording for the table, the coupling, and the symbols.

## Round three, 16 December 2026

A fourth referee read the revised version from the source upwards and reported no error that has to be fixed. The report covers 2,520 states with three options and about 950 more with three or four options in exact arithmetic, the generator formula on 259 random states, and extreme rates. Optional wording changes were made. After a wider search for prior work two passages were added, on Moran processes with several types and on a linear identity for the consensus probabilities. The same referee checked them, confirmed the identity on 24 further random instances, and asked for one more attribution: the identity is the discrete form of equation (60) of Yuzbashyan, Feigel and Morozov (2026). The text now says so.

## Priority

Searches on 16 December 2026, before and after the proofs: citing works of the source in several indexes, registries of recent results, and the literature on Moran processes with several types, fixation probabilities and Pólya urns. No earlier treatment of Conjecture 1 was found, and no source for the urn average as a bound or for the exact range. Conjecture 1 appears in the journal version only, not in the 2023 preprint. A separate release on the noisy two-option conjecture of the same paper does not concern Conjecture 1.

## Scope

The comparison theorem on complete graphs is proved in the paper and is not formalized. The Lean file covers the triangle. No human referee has read the paper.

## Version 2 verification, 17 December 2026

The comparison with Yuzbashyan, Feigel and Morozov now specifies the quantity being overestimated. The ratio in the interval tests uses the error probability minus the urn average as its numerator. The first program checks the bound in 350 cases. The second tests 44 strict interval comparisons and reports this ratio for the 40 three-rate cases. It asserts the direction of all four five-cycle comparisons. Both transcripts were reproduced. The triangle proof and the theorem on complete graphs are unchanged.
