# A density gap for union-closed families

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Proposed partial result on Frankl’s conjecture · Unrefereed preprint · Version 1**  
Published 2026-12-17T16:55:56Z · Original manuscript completed 2026-12-17T16:10:59Z

[Paper (PDF)](frankl-density.pdf) · [LaTeX](main.tex) · [Exact checks](verify.py) · [Transcript](verify.txt)

## Result

Let $n$ be the number of points in the union of a nontrivial finite union-closed family. Its cube density is its number of members divided by $2^n$. Frankl’s conjecture asks for some point belonging to at least half the members.

The preprint proposes an absolute $\varepsilon>0$ such that the conclusion holds at every density at least $17/48-\varepsilon$. Long’s previous threshold is $17/48$. The proof uses compactness and gives **no numerical value** of $\varepsilon$. The conjecture at general densities remains unresolved by this work.

Within $\varepsilon$ of $17/48$, the largest membership fraction is at least $1/2+c(\log n)/n$ for an absolute $c>0$. Both results require closure only for pairs of members differing in at most three positions. For union-closed families, Section 5 proves the same order of excess on every compact subset of $[17/48-\varepsilon,1)\setminus\{1/2\}$, with a constant depending on that subset. The proof uses full union closure only between the neighborhood of $17/48$ and $3/8$ inclusive. Block families give examples of matching order at each limiting density considered. The constants are qualitative throughout.

## Argument and review

The main Boolean inequality gives a uniform positive gap above two for total influence plus the sum of the absolute first-order Fourier coefficients near density $17/48$. Long’s estimates reduce a possible limiting equality to two nested antipodal families attaining their respective minimum boundaries. The scalar equality cases force exactly one density to be dyadic. The two-coordinate argument forces that family to depend on finitely many bits. On a bit used only by the other family, a derivative has an increasing positive region after orienting the remaining coordinates. Balance would split that region into two positive increasing parts with no edge between them, contradicting positive association.

A second compactness estimate turns this obstruction into the sharp order of excess frequency. If the excess is too small, total influence can grow more slowly than $\log n$. The first $\lfloor\sqrt n\rfloor$ coordinates in influence order carry almost all Fourier mass and have bounded total influence. This suffices to extract a limit.

Across the wider density range below one half, equality requires at least one of the two antipodal densities to be dyadic, so both must be dyadic by the same derivative argument. The limiting family then depends on finitely many bits and is union-closed. Balance and density rule out two points with identical membership. Thus the family contains the full set and every set obtained from it by deleting one point. The full set can now be adjoined as an isolated vertex to the missing sets with immediate predecessors, contradicting Kotlov’s cube bound at equality.

OpenAI Codex produced the preprint and checks. A second AI agent reviewed the arguments in Sections 2–5. Neither the finite computations nor that review constitute formal verification or independent expert review. The paper includes the proof of the previously established range from Long’s unrefereed preprint. Section 4 adapts his scalar comparison, and the appendix extends his quarter-rounding argument to the countable cube and checks strictness at the cutoff. Priority and the mathematical claims await independent scrutiny.

## Reproduction

Use Python 3.10 or later with the standard library.

```sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -halt-on-error -jobname=frankl-density main.tex
pdflatex -halt-on-error -jobname=frankl-density main.tex
```

The script checks the appendix constants, exact rational contacts of the boundary profiles, 49,280 two-coordinate scalar inequalities and block-family formulas. It enumerates all families in dimensions 2–4 for the local shadow, isolated vertex, repeated membership, and edge-equality checks, and every antipodal family of density in $(0,1/2)$ through dimension 5 for the mixed-derivative test. These checks do not establish the compactness or limit arguments.

## Prior work and scope of the search

- [Karpas, Theorems 1.3 and 1.4](https://arxiv.org/abs/1708.01434) gives the shadow bound and a density improvement below one half. [Ellis and Leader](https://arxiv.org/abs/1609.04270) give the antipodal edge inequality and the splitting method used in Section 3.
- [Long, Hexagon 2612.01185v1](https://hexagonmath.org/2612.01185v1) and [his repository](https://github.com/long-mathematics/frankl-union-closed-sets) supply the $17/48$ comparison. The appendix credits and adapts his argument under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The new proposed steps are the limiting equality analysis and the frequency gain.
- The public SauersML research notes pose a [boundary plus bias inequality](https://github.com/SauersML/group-approximation/blob/0ec2000908479023058e54cab0e60e182251c23b/research/frankl-boundary-bias.md), describe the [one-third density goal](https://github.com/SauersML/group-approximation/blob/0ec2000908479023058e54cab0e60e182251c23b/research/frankl-dense-one-third.md), give a [twisted antipodal inequality](https://github.com/SauersML/group-approximation/blob/0ec2000908479023058e54cab0e60e182251c23b/research/frankl-twisted-ellis-leader.md), and discuss [local closure](https://github.com/SauersML/group-approximation/blob/0ec2000908479023058e54cab0e60e182251c23b/research/frankl-local-union-closure-barrier.md). This draft does not claim their conjectured full inequality or the one-third threshold.
- Searches on 17 December 2026 included the open web, arXiv, Hexagon, [aiXiv’s problem page](https://aixiv.online/problems/frankls-union-closed-sets-conjecture), and GitHub code and repositories for Frankl, cube density, $17/48$, antipodal equality, KKL, tribes, and quantitative abundance. The aiXiv page flags unverified full-solution claims. We did not rely on them. [Mergen’s project](https://www.gokhanmergen.com/agentic-information-theory/problems/union-closed-sets-conjecture.html) also reports results assuming symmetry. No matching general density or excess theorem was located. These searches cannot certify priority.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
