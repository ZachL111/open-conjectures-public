# Divisibility and positivity of alternating q-Narayana sums

**[Paper](guo-jiang.pdf)** · [LaTeX](main.tex) · [Sources and derivations](attempts.md) · [Runner](verify.sh)

December 15, 2026. **Candidate results pending independent review.** See [main.tex](main.tex) for the arguments and [attempts.md](attempts.md) for provenance and the search limits.

| Source | Scope |
|---|---|
| [Guo and Jiang §3](https://arxiv.org/pdf/1703.00003#page=4) | Candidate proofs of 3.1, 3.2 and 3.4. Integrality in 3.3 for all lists. Positivity for two nodes, equal endpoints, last entry one above the first and two more families given by endpoint divisibility. General positivity is unresolved here. |
| [Guo and Wang 6.4](https://arxiv.org/pdf/1701.07016v2#page=8) | Additional checks on the exact pole criterion in [the companion draft](../guo-wang/guo-wang.pdf). The two developments share a residue proof. |

Run **./verify.sh** in this directory with Python 3 and assertions enabled. The tests import the [companion](../guo-wang/) polynomial and transfer routines. They cover the explicit expansions, alternating residue sums, individual poles and a search over failed and promising merge orders. The proofs in the manuscript are independent of these computations. The logs also include exploratory tests beyond the proven cases.
