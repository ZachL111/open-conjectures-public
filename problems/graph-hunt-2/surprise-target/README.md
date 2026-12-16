# Local hitting probabilities with a bound on the target degree

**2026-12-15 · Candidate solution awaiting review.** [Paper](surprise-target.pdf) · [LaTeX](main.tex) · [Exact checks](check.py) · [Transcript](check.txt)

For simple random walk from $x$ to $y\ne x$ in a connected locally finite simple undirected graph, let $\tau_y$ be the first hit, $n$ the graph order (possibly infinite), and $d_y$ the target degree. Write $\Lambda(u)=\log(2+u)/\log(2+\log(2+u))$. The proposed result is

$$t\Pr_x(\tau_y=t)\le C\left(\sqrt{\log(2+\min(n,t))}+\Lambda(d_y)\right),\qquad t\in\mathbb N,\ t\ge1.$$

Thus bounding only the target degree suffices for the square-root logarithm in Chiclana's question. Theorem 2 gives matching orders under simultaneous upper bounds on graph order, time, maximum degree and target degree, including the separate case of paths and cycles.

## Sources and derivation on 2026-12-15

- [Norris, Peres and Zhai, arXiv:1408.0822v1](https://arxiv.org/abs/1408.0822v1), [journal DOI](https://doi.org/10.1017/S0963548317000074). Theorem 1.2 supplies the earlier logarithmic upper bound. Conjecture 7.1 asks for a square-root bound. Claim 2.2 and Remark 2.4 supply the spine with binary trees and its concentration argument. I changed the attachments to permit maximum degree three and gave a direct recursion for the crossing variances.
- [Chiclana, arXiv:2605.17513v1](https://arxiv.org/abs/2605.17513v1), page 2 and Remark 7.2. Chiclana disproves the unrestricted conjecture and asks about bounded degrees. His example gives the large-target term unchanged.
- [Companion draft](../surprise/main.tex). The signed copies and shorter entropy estimate are from this project's earlier proof. That argument involves the largest degree or an unrestricted logarithm divided by a double logarithm. It does not by itself give the singleton interpolation.
- I split the two-step Dirichlet form by factoring the density difference through square roots. The resulting squared drift can be bounded by the earlier estimate at the intermediate states. This makes the long-time argument depend on the second moment of logarithmic inverse stationary mass. A discounted hitting transform then bounds that moment in terms of time and target degree alone. The change of measure is a standard positive-function transform, derived directly in the paper. The proposed new step is combining its mass and reciprocal estimates with the drift estimate.
- Searches before and after derivation covered the named conjecture, Chiclana's bounded-degree question, target degree, individual first-hitting probabilities, logarithmic dependence on time, and discounted changes of measure. I did not locate an earlier proof of this interpolation or a correction resolving the bounded-degree question. Priority remains uncertain.

## Reproduction and limits

Run `python3 -B check.py` here. The exact tests cover all connected labeled simple graphs of orders two through five with target zero, thus covering every target up to relabeling. At times 1, 2, 5 and 9 the code uses the rational discount $t/(t+1)$ for the identities valid at any discount in $(0,1)$. It checks detailed balance, total mass, reciprocal drift and the first-hit change of measure. For the modified spine it computes moments at $m=2,\ldots,6$ and compares with separate first-step systems for both raw moments at $m=2,3$. The tests do not verify the asymptotic inequalities or substitute for an independent review.

**Next action.** Audit the time indices in the two variance telescopes, the discounted normalization and the simultaneous-cap quantifiers. The sharp numerical constants remain a separate question.
