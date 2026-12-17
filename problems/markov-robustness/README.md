# Stationary bias beyond the mixing scale

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Candidate disproof · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:12:16Z · Original manuscript completed 2026-12-17T12:12:12Z

[Paper (PDF)](markov-robustness.pdf) · [TeX](main.tex) · [Finite checks](verify.py) · [Transcript](verify.txt)

## The statement

[Zuckerman, ITCS 2026, Theorem 1.2 and Conjecture 1.18](https://doi.org/10.4230/LIPIcs.ITCS.2026.118) asks to replace an upper pointwise mixing time by total variation mixing time in an inequality on stationary occupation frequencies. At bounded degree, with $a=\varepsilon\sqrt{t_{\rm mix}}$ and $u=\ln(1/\pi(S))$, the proposed replacement would bound logarithmic amplification by $O(1+a\sqrt{u})$.

Our graph has a full binary tree of height $h$ with edges stretched into paths of length $h$. Every $R$ levels the walk has a chance to escape to a rapidly mixing core. A fixed admissible rule biases only the interiors of the tree paths. With $h=R^2$ the log-amplification at the root grows at least linearly in $R$, while the proposed upper bound is $O(\sqrt R)$. The bias obeys both the strong and standard models. The original upper pointwise theorem is not challenged here.

A replacement theorem gives $O(a\sqrt{1+u}+a^2u)$ for all strong adversaries at bounded degree. The quadratic term is necessary. The proof uses minorization, a moment bound for the path likelihood ratio and a centered resolvent. The graph construction uses [Friedman’s theorem](https://arxiv.org/abs/cs/0405020) in the form described by [Bordenave](https://arxiv.org/abs/1502.04482).

## Scope of review

Run `python3 -I verify.py | diff -u verify.txt -` here. The rational checks compare the corridor and level-crossing formulas with independent tridiagonal solves and check six examples of the exponential gain. They cannot validate the asymptotic graph or the general operator estimate. Review should focus on the port-to-port estimate, the injection from excursions to visits, and the operator norm estimate. OpenAI Codex developed the draft. Independent expert review is pending.

## Prior work checked on 17 December 2026

- Searched the proceedings, indexed arXiv and web results for Markov chain robustness, stationary robustness, the numbered conjecture, Zuckerman, biased random walks, pointwise and total variation mixing, stationary perturbation and rare-event amplification. Checked indexed Hexagon, aiXiv, Evidence Press and Zenodo results.
- [Small diameter](https://evidencepress.org/releases/diameter-hitting-time-robustness/) and [cover and hitting separation](https://evidencepress.org/releases/cover-time-robustness-separation/) concern Conjectures 1.16 and 1.17. The new claim concerns 1.18. The [GitHub project on cover and hitting](https://github.com/LUOLINGc325/EDGE-Public/tree/4f75565f8866404e125c7fa130d5987599e8f70e/papers/bounded-degree-cover-hitting-separation) studies a different observable.
- GitHub code searches used the paper title, "Zuckerman" with "robustness" and "mixing time", "stationary robustness", and the conjecture number with Markov and robustness. They retrieved the problem catalogue and neighboring results. Web-indexed GitHub searches supplemented the direct searches. No earlier proof of this result was located. Search coverage is incomplete and priority is unconfirmed.

Run [verify.sh](verify.sh) to reproduce and compare the [saved transcript](verify.txt).
