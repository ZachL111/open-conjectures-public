# Sharp local hitting-time bounds

**Candidate solution, 2026-12-15.** [Paper](surprise.pdf), [LaTeX](main.tex), [finite checks](check.py) and [output](check.txt).

[Norris, Peres and Zhai, Theorem 1.2 and Conjecture 7.1 in arXiv:1408.0822v1](https://arxiv.org/abs/1408.0822v1), published in [Combinatorics, Probability and Computing 26 (2017)](https://doi.org/10.1017/S0963548317000074), obtained a logarithmic upper bound for the probability of first hitting a given vertex at a specified time. They asked whether a square-root logarithm suffices. [Chiclana, arXiv:2605.17513v1, p. 2 and Remark 7.2](https://arxiv.org/abs/2605.17513v1) disproved the unrestricted assertion and explicitly left bounded-degree graphs open.

* For simple random walk on a connected graph with $n$ vertices and maximum degree $D\ge2$, every target set $A$ and every start $x$ outside it satisfy

$$t\,\Pr_x(\tau_A=t)\ \le\ C\min\{\sqrt{D\log n/\log D},\ (\log n)/\log\log n\}.$$

  This answers the bounded-degree question and gives the unrestricted asymptotic order, up to absolute constants. The earlier examples of Norris, Peres and Zhai at maximum degree four and Chiclana at unrestricted degree give the corresponding lower bounds even with one target vertex.
* Among finite irreducible reversible chains with $\log(1/\pi(x))\le h$ at the starting point, the supremum of $t\,\Pr_x(\tau_y=t)$ is asymptotic to $h/\log h$ as $h\to\infty$. The paper gives a uniform two-sided bound with a lower cutoff on positive transition probabilities and a corresponding simple-graph result for target sets. The [target-degree paper](../surprise-target/) gives joint sharp orders on simple graphs for singleton targets and intermediate degree caps.
* In continuous time an entropy estimate gives the square-root order for hitting-time densities without any rate bound.

## Derivation and provenance, 2026-12-15

I tried the generator identity for the continuous-time transition derivative, averaging over the time split and charging the two gradient terms to entropy dissipation and martingale variance. In discrete time a first estimate using two-step self-loops lost a factor depending on the degree cap. Rewriting the two-step difference as a sum of row covariances made the two costs telescope separately. Comparing squared density deviations with relative entropy gave the sparse estimate. A rowwise exponential inequality using the same two costs then removed all degree assumptions at the sharp logarithmic scale. Two signed copies of the complement of the target set avoid an entropy correction for killing. The lower examples use the biased level process behind Chiclana's construction, with its bias now chosen for the stationary-mass constraint.

The prior sources supply the questions, existing bounds, and examples as credited in the paper. Searches before and after the derivation checked the titles, author names, Conjectures 6.1 and 7.1, surprise probabilities, local hitting-time nonconcentration, bounded degrees, entropy, conditional variance, heat-kernel derivatives, total variation in two steps, log log, preprints, errata, 2026, GitHub, aiXiv and Zenodo. No earlier answer to this bounded-degree question or matching unrestricted upper bound appeared. Priority remains uncertain.

## Verification and next steps

~~~sh
python3 -B check.py
~~~

This compares direct killing with the signed extension on every connected simple graph up to isomorphism through five vertices, all nonempty proper target sets and every outside start. It also checks a reversible example with loops and twelve biased paths. Covariance, variance and survival identities use rational arithmetic. The logarithmic tests are numerical. Graph representative enumeration adapts the project's [consensus checker](../consensus/check.py). No external code was used. Next seek independent review of the time indices, the signed construction, and the asymptotic supremum with a transition cutoff.
