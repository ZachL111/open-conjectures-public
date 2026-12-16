# Sharp uniform bounds for binary words with three and four states

**2026-12-15 · Candidate proof awaiting review.** [Paper](small-state-words.pdf) · [LaTeX](main.tex) · [Certificate generator](generate.cpp) · [Verifier](verify.cpp) · [Recorded run](check.txt)

For every binary output word of deterministic complexity above the number $d$ of classical states, the proposed uniform probability bound is

$$B_d=(d/(d+1))^{d+1}.$$

The manuscript proves the bound at $d=3$ and $d=4$. It gives a strict $1/e$ bound in those dimensions as proposed in Observation 3 of Vieira and Budroni. Equality in $B_d$ is attained exactly for the words $0^d1\,0^j$ with $0\le j\le d-1$ and their bit exchanges. This also gives Conjecture 1 at complexity $d+1$ in these two dimensions. At higher complexities the conjectured comparison can be stronger.

## Derivation and source searches on 2026-12-15

- [Vieira and Budroni, sections 2–4, Conjecture 1 and Observation 3](https://arxiv.org/abs/2104.02467v2) specify the model, deterministic complexity, probability comparison and numerical evidence. [Budroni, Vitagliano and Woods](https://arxiv.org/abs/2005.04241v2) give the clock construction. [Vieira Barbosa's thesis](https://doi.org/10.25365/thesis.76733) also discusses the conjecture.
- The [first-tick estimate](../one-tick/main.tex) uses path erasure from [Norris, Peres and Zhai, section 4](https://arxiv.org/abs/1408.0822v1) and a negative binomial mixture based on [Yu, proof of Theorem 5](https://arxiv.org/abs/0909.4570). I included its proof in the manuscript so the reduction and equality case can be checked together.
- Following the [two-state proof](../two-state-words/main.tex), I considered the first prefix that cannot be generated deterministically. It breaks a deterministic period. When at least $d$ copies of that period precede the break, treating each complete copy as a single step gives the one-tick bound. This leaves only prefixes of length at most $d^2$. Equality in the one-tick argument forces a single-letter period and fixes which continuations can occur with certainty.
- One difficult short prefix was a run of $d-1$ zeros followed by a one and then $d$ zeros. I removed its highest-survival state by conditioning on whether it is reached before the first one. The resulting bound $B_{d-1}$ is strict relative to $B_d$.
- I extended the earlier interval method to conditional transition rows of arbitrary size. Splitting by immediate improvement in the endpoint bound produced excessive subdivision of nearly fixed emission probabilities. Propagating mass along the maximizing transitions gave a more useful way to select coordinates. The search heuristic has no role in accepting a certificate.
- Searches before and after the argument covered classical finite-state generators, deterministic complexity, the $1/e$ bound, three- and four-state models, periodic prefixes, and the one-tick comparison. I did not locate an earlier proof of these uniform word bounds or their equality classification. Priority remains uncertain.

## Reproduction

Run the following from this folder with Python 3, Bash and a C++17 compiler.

~~~sh
bash check.sh
~~~

The [case enumerator](cases.py) considers deterministic paths and possible breaks. The generator sends the trees directly to the verifier, avoiding a large stored certificate. Floating-point arithmetic only selects coordinates to split. The verifier separately enumerates all binary words up to the proved cutoff, runs the stated reductions, reconstructs the covering boxes for every initial state and checks each leaf with integer arithmetic rounded upwards. It rejects missing or unused tree data. The output gives each prefix, the number of terminal boxes and maximum depth.

| States | Required words | Terminal boxes in the recorded run |
| --- | ---: | ---: |
| 3 | 17 | 90,903 |
| 4 | 117 | 141,862,134 |

The hardest prefix, 010100 at four states, accounts for 111,245,711 terminal boxes. Different floating-point choices can alter the tree size. The test of each leaf is exact. Both programs are project implementations. They cover only the finite inequality step and do not formally verify the complete argument.

The project lead checked the mapping from the broken period to the finite list, the conditioning used for the separate run, and the equality conditions for a block. The verifier uses an independent simulation of all possible stem lengths. Both streams were regenerated and the output matched the recorded counts. See the [finite-alphabet extension](../multiletter-words/) for the treatment of the remaining ternary prefixes. The dependence on the full deterministic complexity in these dimensions remains under study.
