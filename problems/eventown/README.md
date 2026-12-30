# Exact supersaturation for Eventown

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[PDF](eventown.pdf) · [Lean proofs](lean/) · [Manuscript source](main.tex) · [Statements](Statement.md) · [Prior work](PRIOR-WORK.md) · [Finite checks](verify.py) · [Transcript](check.txt)

## Result

For every $n$ and every feasible family size $M$, the manuscript determines the minimum number of unordered pairs with odd intersection among $M$ distinct even subsets of $[n]$. This gives [O'Neill's conjectured bound](https://arxiv.org/pdf/2109.09925#page=2) throughout its stated range. At $n=5$, for example, the largest family with no odd pairs has size four. The minima at sizes five through eight are two, four, six and ten.

The proof starts from an integer inequality for Walsh transforms. A descent argument makes it applicable to the binary symplectic form obtained from intersection parity. Changing the multiplicity at the isolated zero vector locates the successive changes in slope. A finite-field spread attains the bound at every size.

## Reproduction

The [Lean project](lean/) proves the all-size formula including the equality construction and a separate theorem for O'Neill's conjecture. Its guide matches each statement to the manuscript and gives reproduction commands.

Compile `main.tex` with pdfLaTeX three times for the cross-references. Run `python3 verify.py` with Python 3.8 or later and assertions enabled. Only the standard library is needed. The script enumerates every family of even subsets through $n=5$, checks Walsh residues through dimension four, verifies 297,313 integral quadratic inequalities, and tests every nonempty prefix of spread constructions through quotient order $32^2$ with both possible radical sizes. The finite examples supplement the mathematical proof.

Zachary J. Lewis directed the investigation. OpenAI Codex and parallel agents developed the proof, drafted the manuscript, checked examples and searched for prior work. External human review and definitive priority assessment remain outstanding.
