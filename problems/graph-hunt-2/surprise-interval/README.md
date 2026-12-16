# Interval bounds for hitting times in finite Markov chains

**2026-12-15 · Candidate proof awaiting review.** [Paper](surprise-interval.pdf) · [LaTeX](main.tex) · [Checker](check.py) · [Transcript](check.txt)

Holroyd's original interval conjecture was disproved by Chiclana. This note proposes the sharp order replacing it on all finite Markov chains, including nonreversible ones. For integers $n\ge2$ and $t>n$, the supremum over all time-homogeneous chains on $n$ states and distinct states $x,y$ is

$$\sup_{X,x,y}\Pr_x(t\le\tau_y\le t+n)\asymp\min(1,n^{3/2}/t).$$

For windows $[t,t+L]$ with $L\ge n^{1/2+\varepsilon}$ the corresponding order is $\min(1,L\sqrt n/t)$, with constants depending on $\varepsilon$. The upper bounds allow arbitrary target sets, including a positive chance never to reach the target. In continuous time the density satisfies $t f_x(t)\le\sqrt{n-1}/2$ on every such chain.

## Sources and derivation on 2026-12-15

- [Norris, Peres and Zhai, arXiv:1408.0822v1](https://arxiv.org/abs/1408.0822v1), [2017 journal publication](https://doi.org/10.1017/S0963548317000074). Holroyd's question appears as Conjecture 7.2 in this preprint. Proposition 1.1 gives a general point bound and Theorem 1.3 a stronger bound under reversibility. The directed periodic example is their Claim 2.1, credited there to Kozma and Zeitouni. Sections 3 and 4 use the geometric sums underlying the other elementary lower example.
- [Chiclana, arXiv:2605.17513v1, Appendix B](https://arxiv.org/abs/2605.17513v1). Proposition B.1 disproves the proposed $O(n/t)$ interval bound even on bounded-degree trees. The result sought here is the largest possible order across all finite chains. The project's [separate reversible analysis](../holroyd/main.tex) addresses sharp constants under that additional assumption.
- A search before and after the argument covered the original conjecture and its numbering in both versions, Chiclana's appendix, general hitting intervals, anti-concentration in nonreversible chains, continuous phase-type density bounds, Markov clocks, paired martingales, recent papers, errata and preprint repositories. I found no earlier proof of the stated general-chain order or density estimate. Priority is uncertain.
- I first tried to control occupation in the product of two independent chains. For a fixed deadline, each chain's conditional probability of success is a martingale. When the copies coincide, the absolute difference starts at zero. In continuous time its expected increase pays for the hitting density at that state. The discrete estimate fails in one step on a deterministic edge. I smoothed the deadline over the window, charged states with few returns directly, and used a dyadic return interval for the other states. The second martingale, for the smoothed mass at the deadline, controls all weights skipped while waiting for a return. The proof in the manuscript gives each estimate and the stopping argument.

## Verification

~~~sh
python3 -B check.py | diff -u check.txt -
~~~

The checker uses exact rational arithmetic for a two-sided geometric kernel with ratio $L/(L+1)$ to test the identities valid for general geometric smoothing. It enumerates all chains with two or three outside states, one absorbing target, and row probabilities in multiples of one half. Each outside start and $L=2,3,5$ is used, giving 9,216 cases. The tests check deadline recursions, a truncated occupation identity and, in 3,898 high-return cases, a dyadic return estimate and paired conditional inequalities at three residual deadlines. Elimination adapts [the target-degree checker](../surprise-target/check.py). These finite tests do not verify the general bounds.

**Next action.** Remove the remaining logarithmic loss when the window width is of order $\sqrt n$. The dyadic return lemma and the conditioning at successive observation times have passed a second internal reading. The optimal continuous-time constant also remains open in this notebook.
