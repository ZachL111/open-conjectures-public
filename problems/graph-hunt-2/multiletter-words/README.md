# Finite alphabets and sharp bounds for words using many letters

**2026-12-15 · Candidate proof awaiting review.** [Paper](multiletter-words.pdf) · [LaTeX](main.tex) · [Residual cases](remaining.txt) · [Recorded checks](check.txt)

Let $K$ be the number of distinct letters in the word and $d\ge2$ the number of classical states. For words of deterministic complexity greater than $d$, the proposed sharp uniform maximum when $K=d$ is $8/27$. When $K=md+r>d$ with $0\le r<d$, it is $m^{-m(d-r)}(m+1)^{-(m+1)r}$.

For three and four states, the [binary bound](../small-state-words/main.tex) of $(d/(d+1))^{d+1}$ extends to all finite alphabets. The attaining words are exactly $a^d b a^j$ with distinct $a,b$ and $0\le j<d$. This concerns the uniform bound. The full comparison at every complexity remains open in higher dimensions.

## Equality in arbitrary dimension

- At $K=d$, the attaining words are exactly $P\,aab\,S$ up to the conditions of Proposition 2. Here $P$ contains neither $a$ nor $b$, $S$ contains no $b$ and permits $a$ only at its end, and letters other than $a,b$ each have at most one distinct successor in the full word.
- At $K>d$, assign the letters to balanced blocks. Only singleton letters can repeat. All successors of any repeated letter must lie in a common block. For $d<K<2d$, this reduces to filling $K-d$ pairs, some of which can be forced. For $K\ge2d$, every letter must occur only once.

The [decision procedure and clock construction](attainment.py) take linear time in the word length for indexed symbols, using direct-address arrays or expected constant-time dictionary operations. The remaining routines in the file are exhaustive test code.

## Sources and work on 2026-12-15

- [Vieira and Budroni, sections 2–4](https://arxiv.org/abs/2104.02467v2) give the binary model, deterministic complexity, conjecture and uniform bound. [Budroni, Vitagliano and Woods](https://arxiv.org/abs/2005.04241v2) give the attaining one-way construction. The finite-alphabet results here extend that setting.
- The [two-state manuscript](../two-state-words/main.tex) and the lead agent's ongoing extension to arbitrary alphabets motivated counting the letters by the states maximizing their emission probabilities. For exactly $d$ letters I showed that a product exceeding $1/4$ forces each subword to maximize at the state assigned to its first letter. Two different successors then force overlapping occurrences. Bounding the resulting three-letter subword gives $8/27$ in every dimension.
- I considered all binary relabelings. They do not always preserve excess deterministic complexity. The shortest examples at dimensions three and four include 01202 and 001202 respectively. A deterministic period followed by a differing symbol forces some binary image to violate the dimension once the period has repeated $d$ times. This leaves a finite enumeration. I used the many-letter estimate for three of the residual words and a ternary interval certificate for eight others.
- The blocked transition proof and interval procedure adapt the [binary three- and four-state argument](../small-state-words/main.tex). I extended its simplex constraints to the emission probabilities as well as the conditional transition probabilities. The same binary equality classification then forces equality for the original word.
- Searches before and after the work covered finite-state word probabilities on larger alphabets, hidden Markov sequence probabilities, deterministic complexity, binary relabelings, the $8/27$ value and the classical clock conjecture. I found no earlier proof of these extensions. Priority remains uncertain.
- The project lead derived the equality test by tracing the equality conditions in the maximizing row through the three-letter block, then matching repeated letters to forced successor blocks in the case of additional letters. A repeat search for maximum finite-alphabet word probabilities, clock bounds by symbol counts and the value $8/27$ did not locate a prior classification. The initial arguments above are the graph agent's.

## Verification

Run from this directory with Bash, Python 3 and a C++17 compiler.

~~~sh
set -o pipefail
bash check.sh | diff -u check.txt -
python3 -B attainment.py | diff -u attainment.txt -
python3 -B test_verifiers.py | diff -u test_verifiers.txt -
~~~

The [enumerator](cases.py) supplies the ternary words. The [generator](generate.cpp) streams the subdivision trees. The [verifier](verify.cpp) independently enumerates every exceptional prefix with all maps to two symbols, checks the cases covered analytically, and verifies every terminal box of the ternary cases by integer arithmetic. The recorded run used 300,191 terminal boxes. Floating-point calculations select where to split only. Both programs belong to the project and certify the finite steps only. The full result also depends on the mathematical reductions in the manuscript and the separate binary bound.

The [equality checks](attainment.txt) compare the linear test with all balanced partitions through length eight, up to renaming. Of 10,564 cases with more letters than states, 347 attained the bound. At equal counts the separate enumeration of clocks from the proof found 66 attaining words in dimensions two through five. Every constructed probability was recomputed with exact fractions.

[Verifier tests](test_verifiers.py) rebuild the binary three-state and ternary four-state checkers. Each accepted its full stream and rejected six deliberately malformed inputs, including truncation, a premature leaf and trailing data. These tests complement the full four-state binary run in the companion folder.

Next investigate the case of exactly one more state than distinct letters, where maximizing rows need no longer account for every state.
