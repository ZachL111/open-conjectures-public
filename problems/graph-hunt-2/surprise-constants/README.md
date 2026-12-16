# Leading constants for first visits on simple graphs

**Candidate proof, 2026-12-15.** [Paper](surprise-constants.pdf) · [LaTeX](main.tex) · [Checker](check.py) · [Output](check.txt)

Take the supremum of $t$ times the probability that simple random walk first reaches a target at exactly step $t$. The proposed leading constants on connected simple graphs of order $n$, in units of $\log n/\log\log n$, are $1/2$ for one target, $K/(K+1)$ for at most a fixed $K$ targets and $2$ with arbitrary target sets.

More generally cap the degree by $D$, the number of targets by $K$ and time by $T$. For $H=\log(DK)$ and $S=\min(T,H/\log H)$, the answer is asymptotic to $KS/(K+1)$ if $S\to\infty$, $S=o(D)$, and $\sqrt{\log(2+\min(n,T))}=o(S)$. Both caps $D,K$ are at most $n-1$. The time cap may be infinite.

## Development and sources, 2026-12-15

* [Norris, Peres and Zhai, Conjecture 7.1 in the preprint](https://arxiv.org/pdf/1408.0822#page=21) proposed the square-root logarithm. [Chiclana, §7](https://arxiv.org/pdf/2605.17513#page=13) disproved the unrestricted conjecture. The common last vertex on a branching tree is his mechanism. Our earlier [reversible-chain bound](../surprise/) and [target-degree bound](../surprise-target/) give orders of growth. This paper asks a follow-up about the constants.
* The final jump has chance at most $K/(K+1)$ once there has been a previous outside step. A direct stationary-mass bound loses this factor. I conditioned a walk to succeed at the specified time and measured the relative entropy of its reversal. Testing the reversed steps by a survival martingale gives Lemma 3. The event must be survival **past** the deadline so the shifted difference includes the successful atom.
* For later times I adapted the other two papers' entropy and discounting estimates. A second variance identity under the tilted row distribution gives a short proof and works with sets. For examples, increasing both the sizes and the degrees along a sequence of layers realizes the extra factor possible with many targets. A separate branching phase permits unequal caps.
* Follow-up searches on surprise probabilities, local hitting-time bounds, exact constants, first visits, target sets, reverse paths, entropy and martingales found no earlier matching result. Priority is uncertain. The graph construction and conditional path checks were written for this project.

## Verification

~~~sh
python3 -B check.py | diff -u check.txt -
~~~

The script enumerates 7,164 successful paths in 2,796 positive cases. It checks exact likelihood ratios, conditional probabilities, time indices and variance bounds. It compares the logarithmic divergence numerically. Ten examples test all three construction cases with up to 9,001 vertices. The tests are separate from the analytic proof. Independent review is pending. The leading constant remains to be determined when the square-root term matters.
