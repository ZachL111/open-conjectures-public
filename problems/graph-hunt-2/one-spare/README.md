# Sharp word probabilities with one more state than letters

**[Paper](one-spare.pdf)** · [LaTeX](main.tex) · [Certificate runner](check.sh) · [Overlap and equality checks](overlap.py)

**Candidate theorem, December 15, 2026.** A fixed probabilistic clock has $d\ge3$ states and may randomize the next state even when the emitted letter is known. Let $K(w)$ count the distinct letters in a word and let $D(w)$ be the fewest states for producing it with certainty. I obtain the bound

$$ M_d(w)\le 81/256\qquad\text{if }K(w)=d-1\text{ and }D(w)>d. $$

The attaining words in this range are exactly $P a^3 b S a^j$ for $0\le j\le2$, with $a\ne b$. The strings $P,S$ use only outside letters, and each outside letter has at most one immediate successor across the entire word. For instance, $aaab$ followed by $d-3$ distinct fresh letters attains the bound.

Lemma 2 applies in every dimension. If $s$ letters occur outside a contiguous subword $v$ and are absent from $v$, put $r=d-s\ge1$. When $D(v)>r$, the full word has probability at most $\max\{1-1/\sqrt{2},M_r(v)\}$. The variant in Section 3 removes states even when they are assigned to the same outside letter at different positions. The bound addresses a uniform probability question with a specified alphabet size. General probabilities at a fixed deterministic complexity remain under study.

## Sources and derivation on 2026-12-15

1. [Vieira and Budroni, Sections 3–4](https://arxiv.org/pdf/2104.02467v2#page=6) supply the deterministic complexity, classical model, binary comparison conjecture and proposed $1/e$ consequence. The attaining three-state clock is the one-way construction of [Budroni, Vitagliano and Woods](https://arxiv.org/abs/2005.04241v2) with an appropriate destination after its tick.
2. The project graph agent's [binary result](../small-state-words/) gives the needed sharp three-state bound by combining a one-tick theorem and an integer certificate. The [many-letter paper](../multiletter-words/) supplies row comparisons, the motivating case $K=d$ and both four-state certificate programs. The [unifilar paper](../unifilar-words/) supplies the incompatibility of the first $D$ suffixes and my earlier state reservation argument for deterministic successors.
3. I first tried conditioning on a final unique letter. This would lose words whose last symbol repeats. I instead renormalized the rows assigned to outside letters and counted paths avoiding them or using just one of them. Merely bounding the sum of these classes by one gives too much slack. If the combined probability $H$ exceeds one half, maximizing incompatible suffixes identifies a time when every retained state has suffix probability at most $1-H$. This gives $AH\le(1-H)^2$. Taking the two largest row losses and interpolating between zero and $1-1/\sqrt{2}$ gives Lemma 2.
4. Maximizers for incompatible suffixes can coincide only when the first disagreement overlaps their starting positions. Splitting their last two equal periods forces all but the leading letter of the period to use multiple maximizing states. Only one letter can do that here. A remaining three-letter block allows a separate estimate at the row that maximizes the weighted continuation. If that row is also used for a different occurrence of the same letter, incompatibility after the next symbol supplies the extra bound. Equality follows by redirecting transitions away from the states of the outside letters.
5. Searches before and after the work covered classical clock probability, finite-alphabet and hidden Markov bounds, the one-tick comparison, number of output symbols, one more state than letters and the value $81/256$. I found no earlier classification at $K=d-1$. Priority and independent mathematical review remain open.

## Verification

Use Bash with a C++17 compiler and Python 3.9 or later. Run from this folder.

~~~sh
set -eo pipefail
./check.sh | diff -u check.txt -
python3 -B overlap.py | diff -u overlap.txt -
(cd ../small-state-words && bash check.sh)
~~~

The first command that runs a checker uses the [generator](../multiletter-words/generate.cpp) and [integer verifier](../multiletter-words/verify.cpp) with the list of three words selected at compile time. All [660,056 terminal boxes](check.txt) passed. The generator's scores choose subdivisions and can vary between machines. The verifier checks the coverage and inequalities on the integer grid.

The [supplementary enumeration](overlap.txt) checks the case split on all 25,242 eligible words through length nine up to renaming and computes exact probabilities for 115 equality examples. The counts of assignments and the counts of words have different meanings. The last command repeats the earlier binary calculation, including the 17 three-state cases needed here. No finite search over examples establishes the universal statement by itself.

Next investigate two extra states. A repeated interval can then use two different letters with nonunique maximizing states, so the reduction to the three short words no longer applies.
