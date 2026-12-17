# Collisions of generalized arithmetic derivatives

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Proposed resolution of Ufnarovski–Åhlander 16 and 15 · Unrefereed preprint · Version 1**  
Published 2026-12-17T18:27:12Z · Original manuscript completed 2026-12-17T18:27:09Z

[Paper (PDF)](derivative-collisions.pdf) · [Source](main.tex) · [Formal proof](lean/DerivativeCollision.lean) · [Lean transcript](lean.txt) · [Python checks](verify.py) · [Python transcript](verify.txt)

[Ufnarovski and Åhlander, Conjectures 16 and 15, p. 19](https://cs.uwaterloo.ca/journals/JIS/VOL6/Ufnarovski/ufnarovski.pdf#page=19) ask about collisions and bijectivity of integer-valued derivatives satisfying only the product rule. Theorem 1 proves that every such function has two distinct positive inputs with equal values. This also excludes a bijection from the positive to the nonnegative integers.

Theorem 4 gives an additional choice. For each fixed positive $M$, the inputs may be $cy$ and $c(y+1)$ where $M$ divides $c$, both $c,y$ can be arbitrarily large and the prime factors of $c$ belong to a finite set depending only on $D$ and $M$.

## Argument

The logarithmic derivative $L(n)=D(n)/n$ turns products into sums, and $L(x^x)=D(x)$. Consequently a sufficiently large downward jump $D(y)-D(y+1)$ can be realized as $L(c)$, giving equality at $cy$ and $c(y+1)$. If all values on inputs greater than one are positive, the distinct bases $2^{2D(3)}$ and $3^{3D(2)}$ have the same positive logarithmic derivative. Comparing a power of the larger base against the closest lower multiple of a power of the smaller base forces unbounded downward jumps. The other sign cases are handled directly.

## Verification

The file DerivativeCollision.lean proves the entire first theorem. Its final result is DerivativeCollision.collision. The input is a function from natural numbers to integers with the Leibniz rule only for positive factors. The value at zero is unrestricted. The conclusion explicitly gives two different positive inputs with equal outputs. The theorem compiles with Lean 4.33.1 and matching Mathlib, passed a leanchecker replay, and reports only propext, Classical.choice and Quot.sound. The stronger common-divisor result and the quantitative jump estimate are outside the Lean proof.

With Python 3.10 or later, Lean and Mathlib as above, and pdfLaTeX, run in this directory.

~~~sh
python3 -I verify.py | diff -u verify.txt -
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=derivative-collisions main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=derivative-collisions main.tex
~~~

The Python checks cover the product identity, comparisons of powers, and collisions with prescribed common divisors in positive, mixed-sign and zero cases.

## Related work

[Fan and Utev](https://cs.uwaterloo.ca/journals/JIS/VOL23/Utev/utev2.pdf) use the same generalized derivative in section 3.2. [Merikoski, Haukkanen and Tossavainen](https://arxiv.org/abs/1901.02216) study the wider class of Leibniz-additive functions. Searches on the web, in arXiv full text and in GitHub code and commit messages used the authors' names, conjecture numbers, generalized arithmetic derivative, Leibniz-additive functions, injectivity, bijections and collisions. These searches found no matching proof. Coverage is incomplete. This paper makes no priority claim.

OpenAI Codex developed the argument and formalization. Independent review is pending.

## Formal scope

The complete noninjectivity theorem for integer-valued functions satisfying the product rule on positive integers. This rules out a bijection. The stronger theorem prescribing a common divisor is a written proof. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
