# Source and referee audit

**Question.** [arXiv:2612.11603](https://arxiv.org/abs/2612.11603), version 1 of 7 December 2026, Conjecture 5.2. Formalized in the formal-conjectures repository as `Arxiv.«2612.11603».gcdCoprimeBand_odd`.

## Priority

**Correction, 17 December 2026.** The searches recorded below missed two earlier sources. [TrureTuring pull request 41819](https://github.com/the-omega-institute/trureturing/pull/41819) merged on 8 December. Its Lean refutation uses 3^21 + 3^6 + 3 = 10460353935 and the same ternary obstruction as the first member of Theorem 4. A [manuscript dated 11 December](https://github.com/FlareZ123/sniper/blob/ec436cd6304a65cf404f0cbc6f7b869e13f1aefb/problems/chung-central-binomial-extra-exponent/im-results/unbounded-every-prime-agent50.md) reports unbounded excess valuations at each fixed odd prime on odd rows, which would also give infinitely many odd exceptions. The present paper gives the smaller witness 4782975, evaluates its gcd, checks minimality and constructs two explicit families. A [companion manuscript](https://github.com/FlareZ123/sniper/blob/e40a4532901db769b32147be0b123534153fa885/problems/chung-central-binomial-extra-exponent/im-results/exact-every-prime-agent111.md) claims exact excess valuations. None of these earlier results is needed in the proofs here.

### Original search record

Searches on 16 December 2026 (17 December, 05:06 to 05:20 UTC), after the counterexample was found: the issues and pull requests of formal-conjectures, whose main branch still listed the statement as open; OpenAlex; Zenodo; the arXiv listings of math.NT and math.CO for 10 to 16 December; the Left to Solve registry. No earlier refutation was found. One Zenodo note of 12 December 2026 (Zixuan He, 10.5281/zenodo.25128932) answers a different question of the same paper, on even n, with a similar construction; the paper cites it. The third referee repeated the search on 17 December, 06:29 to 06:32 UTC, with the same outcome; OpenAlex was not part of that repeat.

## Round one, 16 December 2026

Two referees worked separately from frozen copies of the manuscript, the programs and the Lean file, and wrote their own code from the source before reading the proofs.

One of the two copies contained a deliberately false step, without either referee being told: a hypothesis of the first family was dropped and replaced by a misapplied factorization. That referee found the step, named the first false sentence and gave the counterexample s = 10.

| Item | Referee A | Referee B |
|---|---|---|
| Fidelity to the source and to the formal statement | Stands, definitions identical | Stands, definitions identical |
| Counterexample, exact value, infinite family | Stands | Stands |
| First family | Stands | Stands after removal of the planted error |
| Imported results of the source | Re-derived, stand | Re-derived, stand |
| Programs | Stand, one bound in a comment corrected | Stand, same remark |
| Lean file | Stands | Stands, a broken copy fails to build |

Both wrote their own searches and found 4782975 as the only odd failure up to 10^8, among 44,237,166 values. Referee B also computed the gcd from scratch, without any result of the source, for all odd n up to 150,000 and at 4782975, and for all n up to 20,000, where the 43 exceptions for even n reported in the source reappear.

Repairs made: two sentences in the discussion of the examples were false and are corrected; the range of the deterministic primality test is now covered by the bases used; the abstract states the hypotheses of the first family; an example shows that its second hypothesis is needed.

## Round two, 16 December 2026

A third referee received the repaired manuscript, re-derived every result by hand from the source and wrote separate programs: the gcd of the binomial coefficients themselves for odd n up to 1,500, a scan of all 2,550,874 indices at 4782975, and a third search up to 10^8, which again found 4782975 alone. All theorems, the corollary, the computed proposition, the programs and the Lean file stand.

Two repairs were required and made. The abstract did not state the condition s = 2 mod 4 of the first family, although round one had asked for its hypotheses; without it the sentence is false, for example at n = 87. The paper did not credit the source for the idea of listing the few admissible indices, and did not cite the note on even n.

One change went beyond the report. The source's reduction uses the bound b(n) at most n/4, which the paper's programs had not tested. `search1.cpp` now tests it at each of the 44,237,166 values and was run again up to 10^8 with the same single failure.

A fourth referee read that version as the last step before publication, with its own programs, its own search up to 10^5 and its own reading of the source, of the note on even n and of the Lean file. No mathematical repair. One count was worded wrongly: 2,550,874 is the number of indices k, and each member of the set occurs twice. This is corrected in the paper and in the programs. Its suggestions were also taken up, among them that `verify.sh` compares the complete output of both searches and not only the last line. The stricter script was tested against a changed transcript, which it rejects. Its repeat of the priority search found nothing new.

A fifth reader confirmed the changes after that report, the abstract, the README and this file against the theorems, rebuilt the PDF, and ran both searches up to 10^8 from a clean copy.

## What is checked by machine

The negation of the formal statement, and of the statement with the gcd taken over a set as in the paper, is proved in [Lean](lean/README.md) with no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. The exact value of the gcd at 4782975 and the two families are proved in the paper. Minimality is computed by two separate searches and uses two results of the source. No human referee has read the paper.

## Version 2 verification, 17 December 2026

The direct computation through 2401 covers the 819 odd integers above 2 that are not prime powers. At n = 3 the gcd would be 3 and np would be 9. The example s = 10 belongs in the proof of Theorem 3. The single index k = 4 excludes divisibility by 9 there. A separate upper bound follows from the five admissible indices 4, 7, 19, 37 and 29527, whose coefficients have gcd 3487374915. Corollary 3.6 gives the matching lower bound.

At 4782975 the Lean theorem proves the refutation. The exact gcd, the computed minimality statement and the families each have the different scope specified in the paper.
