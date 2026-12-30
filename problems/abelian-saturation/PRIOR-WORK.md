# Scope and prior work

This internal search record covers material checked through 30 December 2026.

## Existing results

* [Avgustinovich, Cassaigne, Karhumäki, Puzynina and Saarela, *On abelian saturated infinite words*](https://doi.org/10.1016/j.tcs.2018.05.013), [open manuscript](https://www.utupub.fi/server/api/core/bitstreams/9803e595-5cc3-4db7-b2f9-22fbfd548cda/content). Their definition in §2 uses a lower bound in every sufficiently long window. They construct binary examples for every power below two and rule out exponent two. Theorem 5.1 reduces the binary palindromic question for every $k\ge2$ to the ternary question. Their §6 asks for the full alphabet and $k$ classification.
* [Fici and Puzynina, *Abelian combinatorics on words*, §9.3](https://arxiv.org/pdf/2207.09937v2#page=36) ask in Problem 99 for existence over alphabets larger than two.
* [Graham, *An abelian quadratically saturated infinite word*](https://hexagonmath.org/2612.01689v1), [paper, pp. 1–2](https://hexagonmath.org/pdf/2612.01689v1). This December 2026 work already answers the existence question on 1,025 letters. It expressly leaves the range 3 through 1,024 open. We credit its collision-counting argument and do not claim the first example on any alphabet.

## What changes here

The new ternary theorem supplies every remaining positive alphabet case. Merely merging letters of a larger example can identify many different vectors. For a fixed morphism to three letters the linear map on counts has rank at most three and has a nontrivial integer kernel even on differences of equal-length vectors over 1,025 letters. A count of distinct input vectors alone therefore does not supply the required lower bound after coding. The ternary construction obtains a summable two-coordinate estimate directly, with a single selection of digit weights serving every window at a given finite depth.

The binary criterion decides rates strictly between any fixed power below two and the quadratic scale, including the logarithmic threshold. The constants and words in the earlier separate power bounds may depend on the exponent. Allowing that exponent to tend to two does not give a single word with the required uniform bound. The proof supplies both a necessary summability inequality and one construction for each admissible rate.

The palindromic consequence uses the published reduction. It is included to answer the original question in its full form. We make no separate priority claim for the reduction.

## Search record

Searches paired the authors and the problem number with variants of *abelian saturation*, *quadratically saturated infinite word*, *ternary*, *binary*, *Parikh vectors* and *palindromic saturation*. We checked the papers above, web and arXiv results, public GitHub material, and direct searches on [Hexagon](https://hexagonmath.org/), [aiXiv](https://aixiv.online/) and [OpenAlex](https://openalex.org/). Several direct Zenodo search requests were rate limited or rejected. Related Zenodo records were also discoverable through other indexes. No earlier result establishing the ternary case or the dyadic equivalence was identified in the material checked. This does not exclude a differently named, unindexed or contemporaneous proof.
