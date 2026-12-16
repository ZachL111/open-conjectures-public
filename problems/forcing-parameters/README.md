# Global and complete forcing on subcubic bipartite graphs

[Manuscript (PDF)](forcing-parameters.pdf) · [Proof](proof.md) · [Referee and literature checks](audit.md) · [Recorded output](verification.txt)

**Verdict — Proved.** The argument and finite tests were checked internally on 15 December 2026. This research draft is under review. It has no formal proof certification or external human review.

## Question

Huazhong Lü, Kai Deng and Tingzeng Wu, [*On the Complexity of Forcing and Anti-Forcing Parameters of Graphs*](https://arxiv.org/abs/2612.13418v1), [§8, p. 26](https://arxiv.org/pdf/2612.13418v1#page=26), ask the following.

> It remains to determine whether the maximum degree bound of five for Global-Forcing and Complete-Forcing can be lowered.

Their Theorems 1.1 and 1.2 concern $\Sigma_2^P$-completeness on connected matchable bipartite graphs. The decision threshold is an upper bound in both problems. **Open-status check, 15 December 2026.** The authors pose this question explicitly. Searches before and after the proof found no earlier resolution of both bounds. The [search record](audit.md) gives the scope and remaining priority uncertainty.

## Answer

Yes. Both problems remain $\Sigma_2^P$-complete at **maximum degree three**. Both have polynomial algorithms at maximum degree at most two. The hard instances can be 2-connected and bipartite, with every edge in some perfect matching and the length of the shortest cycle above any prescribed fixed bound.

A single graph can encode two independent questions. Given arbitrary languages $L_A,L_B$ in $\Sigma_2^P$ and inputs $x,y$, the construction computes a graph $G$ and thresholds $b_g,b_c$ in polynomial time with

$$
gf(G)=b_g+\mathbf 1[x\notin L_A],\qquad
cf(G)=b_c+\mathbf 1[y\notin L_B].
$$

For global forcing, observations of the selected edges must distinguish all perfect matchings. For complete forcing, **each ordered pair** of distinct matchings must have an observed edge belonging to the first and absent from the second.

## Proof idea and relation to earlier work

Moving the original global forcing block inside a path gives a short route to that degree bound alone. We do not count that observation separately. An internal edge of a path may test the absence of an original edge. This can lower the complete forcing number, already from six to five on replacing one edge of $K_{3,3}$ by a three-edge path.

The proof prices positive and negative observations together. A direct edge in one local construction prevents a surplus of internal observations from helping in the wrong direction. A separate argument shows why negative observations on crossed edges cannot rule out a straight cycle corresponding to a satisfying assignment. We compute **both** costs on each of two graphs adapted from Lü, Deng and Wu. A join using two additional edges then preserves the required cycles and puts every edge in a perfect matching. The earlier separate reductions give neither the simultaneous identities nor these lower bounds in the presence of negative tests.

## Reproduction

Run the following in this directory with Python 3.10 or newer. The scripts use only the standard library and require assertions.

~~~sh
python3 -I verify.py > actual.txt
diff -u verification.txt actual.txt
~~~

[verify.py](verify.py) builds the expanded graphs and optimizes small examples from all their perfect matchings. [cores.py](cores.py) checks the Boolean conditions, computes the costs on the two intermediate graphs and tests their join. The large expanded examples receive structural checks. See the [verification scope](proof.md#verification-scope).

To rebuild the PDF, run the following twice with [main.tex](main.tex) and [proof.tex](proof.tex) in this directory.

~~~sh
pdflatex -jobname=forcing-parameters main.tex
~~~
