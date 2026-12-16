# Sharp word bounds in all dimensions for unifilar clocks

**2026-12-15 · Candidate proof awaiting review.** [Paper](unifilar-words.pdf) · [LaTeX](main.tex) · [Algorithm and comparison checks](check.py) · [Recorded run](check.txt)

A unifilar clock can choose its emitted symbol at random. Its state and emitted symbol determine the next state. For deterministic complexity $D>d$ and $k=\lceil D/d\rceil$, the proposed result bounds the maximum probability $U_d(w)$ of a word on such a clock by

$$J(k)=\frac1k(1-1/k)^{k-1}.$$

The cyclic model attains this value for the one-tick word at every complexity. This gives the comparison in Conjecture 1 of Vieira and Budroni for all dimensions in this subclass and extends the estimate to every finite alphabet. For an individual word the maximum either equals $J(k)$ or is at most $J(k+1)$. The manuscript gives a combinatorial criterion for equality and a polynomial-time algorithm to optimize exactly above any fixed positive fraction of $J(k)$.

In an unrestricted clock the same bound applies to the combined probability of all successful paths using a consistent successor for each state and letter. A full solution of the unrestricted conjecture would also need to account for paths violating that condition.

## Sharp examples below the maximum

For $0\le t<d$ and $L>d-t$, put $t$ distinct fresh letters before $0^{L-1}1$. Proposition 4 gives the exact unifilar optimum $J(\lceil L/(d-t)\rceil)$. If $s\ge k\ge2$, taking $d=s-1$, $t=s-k$, $L=(k-1)s$ gives complexity $kd$ and probability $J(s)$, showing that the gap is sharp as a function of $k$ alone over finite alphabets.

## Derivation and sources on 2026-12-15

- [Vieira and Budroni, sections 2–4](https://arxiv.org/abs/2104.02467v2) give the deterministic complexity, one-tick comparison and Conjecture 1. [Budroni, Vitagliano and Woods](https://arxiv.org/abs/2005.04241v2) give the cyclic construction. [Marzen and Crutchfield](https://doi.org/10.3390/e24010090) discuss the unifilar condition. [Dębowski, equations (26)–(29)](https://doi.org/10.3390/e23091148) studies this same maximum likelihood and discusses the cost of exhaustive search over transition tables.
- I used incompatibility of the suffixes starting at the first $D$ positions. Some state occurs at least $k$ times there. Tracing these suffixes together through their common prefix transfers all $k$ occurrences to a state emitting different letters. The empirical likelihood at that state has a sharp upper bound, and its discrete alternatives give the gap.
- A bound on the total number of emissions differing from the most frequent symbol at their respective states suggested a shorter enumeration. Between exceptions, the state path follows one common forward map. Each new orbit either joins an old orbit or introduces its own path and cycle. This yields polynomially many possibilities for any fixed relative threshold.
- For the unrestricted model I sampled one destination per state and letter and held it fixed for the whole path. This can only increase the total contribution of paths respecting a single destination at every repeated pair. A nonunifilar clock can still outperform the bound on other paths.
- Searches before and after the argument covered unifilar word probabilities, finite-state source maximum likelihood, probabilistic deterministic automata, the one-tick conjecture, exact optimization algorithms and empirical transition counts. I found no earlier proof of the bound, gap or threshold algorithm. Priority remains uncertain.
- The project lead derived the fresh-letter inequality from the change in empirical likelihood when the initial state is reused. Reserving states one at a time gave the exact formula and gap examples. A second search for unifilar maximum likelihood, deterministic complexity, sharp gaps, prefixes and single-tick examples located no matching earlier result. The initial argument and algorithm above are the graph agent's.

## Checks

~~~sh
set -o pipefail
python3 -B check.py | diff -u check.txt -
python3 -B fresh.py | diff -u fresh.txt -
~~~

The program compares the orbit search at half the upper bound with a separate exhaustive search of successor tables. It checks 1,330 eligible binary and ternary word and state-count pairs, including the gap and all below-threshold decisions, by exact rational arithmetic. The optimization function returns a realizing state path when the threshold is met. The emission frequencies and deterministic successors on that path specify an attaining clock.

I checked the orbit count at each join, the exception estimate and the sampling comparison. A separate [state-path enumerator](fresh.py) checks Proposition 4 and the one-letter reservation inequality without any truncation of the number of exceptions. The [transcript](fresh.txt) records 180 and 762 exact tests. The finite checks support the analytic argument. Extending the comparison to unrestricted transition rules remains a separate problem.
