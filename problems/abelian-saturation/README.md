# Abelian saturation on two and three letters

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Paper](abelian-saturation.pdf) · [LaTeX](main.tex) · [Lean 4 proofs and replay](lean/) · [Literature check](PRIOR-WORK.md)

## Which alphabet sizes work?

For an infinite word $w$, let $S_w(a,n)$ be the number of different letter-count vectors among all nonempty contiguous subwords of the length-$n$ window beginning at $a$. For instance, the words 010 and 100 count once together, since each contains two copies of 0 and one copy of 1.

**Three letters are necessary and sufficient for a uniform quadratic lower bound.** Theorem 1 constructs a ternary word with $S_w(a,n)\ge 2^{-44}n^2$ simultaneously for all starts and lengths. This resolves the smallest remaining alphabet case in [Avgustinovich et al., §6](https://www.utupub.fi/server/api/core/bitstreams/9803e595-5cc3-4db7-b2f9-22fbfd548cda/content#page=8). [Peter Graham](https://hexagonmath.org/2612.01689v1) had already established existence on 1,025 letters.

**Theorem 2 characterizes the binary rates.** For every nondecreasing nonnegative $f$, one binary word and one $c>0$ satisfy $S_w(a,n)\ge c f(n)$ at every position and every positive length if and only if

$$\sum_{k=0}^\infty \frac{f(2^k)}{4^k}<\infty.$$

Thus a logarithmic loss of exponent one is insufficient, whereas every exponent strictly greater than one works. The palindromic consequence in the paper follows by the 2019 authors' reduction.

## Proof and review

The ternary construction averages collision counts at multiple scales. Cyclically adjacent digit weights let a single random variable control an entire interval that crosses a digit boundary. For binary words the proof bounds variation inside densest windows, then builds a word for every summable rate by rounding the accumulated weights of binary digits.

[The formal project](lean/README.md) proves both main theorems, including an independent identity between two ways of counting binary factors. A fresh Lean kernel replay passed. The elementary corollaries in the paper are outside that formalization except for the impossibility of binary quadratic saturation.

Zachary J. Lewis directed this investigation. OpenAI Codex and its parallel agents developed the arguments, wrote the manuscript and Lean proofs, searched for prior work and performed internal checks. Independent human review of the proofs and priority remains outstanding.
