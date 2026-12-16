# How often is a bipartite maximum linear arrangement optimal?

[Paper (PDF)](tree-arrangements.pdf) · [Complete proof](proof.md) · [Referee and priority audit](audit.md) · [Recorded output](verification.txt)

**Verdict — Weak bipartition proved. Slow decay disproved.** Internally checked on 15 December 2026. The manuscript awaits independent review.

## The problem

Give the vertices of a tree the positions $1,\ldots,n$ in some order. Maximize the sum, over edges, of the distance between their endpoints in the order. A linear-time algorithm restricts the search to arrangements that put one entire color class before the other. How often does it obtain the unrestricted maximum?

Choose uniformly among unrooted, unlabelled trees of order $n$, counting each isomorphism class once. Let $p_n$ be the proportion on which the two maxima agree. Ties count. This is [Alemany-Puig, Esteban and Ferrer-i-Cancho, arXiv:2312.04487v1, §5.3, equation (23)](https://arxiv.org/pdf/2312.04487v1#page=14), first posted [7 December 2023](https://arxiv.org/abs/2312.04487v1).

### Conjecture 5.4 (Weak bipartition)

> Same as Conjecture 5.3, with $c>0$.

The referenced display in Conjecture 5.3 is

$$
\lim_{n\to\infty} p_n=c.
$$

### Conjecture 5.5 (Slow decay)

The authors also pose an alternative, repeated as [Conjecture 4.4 in the 9 July 2024 version, p. 16](https://arxiv.org/pdf/2312.04487v5#page=16).

> $p_n$ decays “slowly”. We conjecture $p_n=\Theta(n^{-b})$ for some $b\in(0,1)$.

**Open-status check, 15 December 2026.** The numbered conjectures above come from the dated preprints. The [2026 journal article, §7](https://doi.org/10.1007/s10878-026-01454-z) omits these numbered alternatives and still asks for the frequency of success at zero thistles. The searches described in the [audit](audit.md) found no prior resolution. Priority remains subject to independent checking.

## Answer

$$
\boxed{\displaystyle\lim_{n\to\infty}p_n=c,\qquad \tfrac12<c<1.}
$$

Consequently the fast algorithm succeeds on a strict majority of trees at every sufficiently large order, while a positive limiting fraction require a different arrangement. The proof also gives a distributional limit for the gain from unrestricted optimization divided by the number of vertices. It does not compute $c$ numerically or give a threshold order for the majority statement.

## Proof idea and relation to prior work

Express the gain from a new orientation as the reduction in a sum of squared color imbalances, less a penalty for mixing incoming and outgoing edges. Each change of the majority sign costs at least twice the leaf count in the normalization of the proof. A change at a degree-two vertex attains this cost to leading order.

The argument groups two generations of a random rooted tree, then tracks both the tree shape and the signed degree counts along a traversal. Every relevant limiting cut can be realized at a degree-two vertex. This identifies a limiting optimization problem. A separate argument excludes equality at the critical cost, which is necessary to pass from approximate scores to the probability of an exact answer. An orbit count transfers the result to the uniform free trees in the question.

Known scaling limits for trees describe their shape. Earlier results on bipartition sizes control particular signed counts. Neither supplies the cost identity, simultaneous realization of the limiting cuts, or the exclusion of a boundary mass for the maximum over those cuts. The [audit](audit.md) details these comparisons.

## Reproduction

Run in this directory with Python 3.10 or newer and assertions enabled.

~~~sh
python3 -I verify.py > actual.txt
diff -u verification.txt actual.txt
~~~

[verify.py](verify.py) runs the [rational certificate](covariance.py), compares the sampling model to automorphisms, tests cut identities and calls the [free-tree enumerator](small.py). All dependencies are in the Python standard library. The proof of the strict half bound uses the finite rational calculation in §8. The other enumerations serve as stress tests.

Run the following twice with [main.tex](main.tex) and [proof.tex](proof.tex) in the same directory to rebuild the manuscript. The diagram uses TikZ.

~~~sh
pdflatex -jobname=tree-arrangements main.tex
~~~

OpenAI Codex and parallel AI reviewers performed the internal checks. This work has no human peer review or formal proof-assistant certification.
