# Unambiguous nondeterministic excursions

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Candidate solution · Unrefereed preprint · Version 1**  
Published 2026-12-17T10:11:18Z · Original manuscript completed 2026-12-17T09:53:57Z

[Paper (PDF)](nondeterministic-excursions.pdf) · [LaTeX](main.tex) · [Proof audit and tests](audit.md) · [Sources and novelty search](sources.md)

Élie de Panafieu and Michael Wallner ask whether the generating function of N-excursions is always algebraic. They describe this as the [main conjecture of their paper](https://arxiv.org/pdf/2311.03234v2#page=46). We take a finite alphabet, as in their Section 7.

Each letter gives a set of allowed integer steps. Count a word once if some choice of steps stays nonnegative and ends at zero. For example, the word $\{0,1\}\{0,-1\}$ admits both $(0,0)$ and $(1,-1)$. Our rule keeps only $(1,-1)$.

| Question in [de Panafieu and Wallner, v2](https://arxiv.org/abs/2311.03234v2) | Proposed answer | Where to check |
|---|---|---|
| Conjecture 6.7 | Algebraic for every finite alphabet, also with letter weights. The meander series can simultaneously mark the minimum and maximum reachable heights. | Theorem 1 and its proof in Sections 2–3 |
| Sections 1.2 and 7 | Unambiguous grammars exist for excursions, bridges and meanders. | Section 3 |
| Conjecture 6.4 | Finitely many types suffice for the reachable sets of meanders. | Theorem 5 and Lemma 6 in Section 4 |
| Conjecture 6.6 | A deterministic automaton can assign those types using only the permitted comparisons. | End of Section 4 |

The distinction between counting words and counting paths matters whenever several choices encode the same input. For combinatorialists the result gives a generating function with both endpoint markers. For researchers in formal languages it gives a way to recognize the successful words with exactly one accepting computation per word.

## What to check first

**Lemma 3 is the key to the main result.** Minimize the final height, breaking ties by taking the lexicographically largest step sequence. If a guess loses, a better choice stays within $3M^2+M$ of the guess at every prefix, where $M$ bounds the spread of each letter. This lets a machine with one height counter detect all losing guesses. The bound depends only on the alphabet. Remark 4 shows why a linear bound cannot work.

The separate proof of Theorem 5 describes reachable heights by their distances below the largest height. It uses deletion and a splice of two feasible sequences. Neither proof depends on the conclusion of the other.

## Reproduce

From this directory, with Python 3.9 or later, a POSIX shell, `mktemp` and `diff`, run

```sh
sh verify.sh
```

The script runs [verify.py](verify.py) and [second.py](second.py) and compares their output to [verify.txt](verify.txt) and [second.txt](second.txt). No Python packages or downloads are required. To rebuild the paper with a standard TeX Live installation including Latin Modern, run the following command twice.

```sh
pdflatex -halt-on-error -jobname=nondeterministic-excursions main.tex
```

## Status

OpenAI Codex and parallel research agents derived the arguments, wrote the tests and conducted internal reviews. No external referee or proof assistant has verified these claims. The search found no earlier solution or general theorem giving these conclusions directly. Priority remains uncertain. The next step is independent expert review of Lemma 3, the grammar construction and the large-height transitions in Theorem 5.
