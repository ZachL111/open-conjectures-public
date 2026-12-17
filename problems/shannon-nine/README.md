# The fourth and fifth strong powers of the nine-cycle

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Computer-assisted partial result · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:56:12Z · Original manuscript completed 2026-12-17T11:51:52Z

[Paper (PDF)](shannon-nine.pdf) · [LaTeX](main.tex) · [Exhaustive verifier](verify.cpp) · [Expected output](verify.txt)

The proposed upper bounds for the maximum number of distinguishable messages with four and five uses of a nine-cycle channel are **342** and **1,539**. The standard product construction gives 324 messages in four uses. The exact value and the asymptotic Shannon capacity remain open.

## What changes at 77 points

Consider a set of at least 77 mutually distinguishable three-letter messages. Restrict one coordinate to two consecutive symbols modulo nine, then erase it. The resulting two-letter code can be compared with two types of 18-point patterns. A single 77-point code can give conflicting evidence about which type to use. The key certificate shows that this can happen on at most one of the 27 choices of erased coordinate and pair. The proof then uses two colours to show that the exceptional choices cannot account for 343 messages in four uses.

The search counts every labelled independent set of size 77 in the third power, giving 482,644,656 sets and 91,364,112 inclusion-maximal ones. The verifier recovers the previously reported counts at sizes 78 through 81. It uses exact integer operations and requires no solver.

## Reproduction

Run from this directory with GNU C++17 and support for unsigned 128-bit integers. Keep assertions enabled.

```sh
g++ -std=c++17 -O3 -march=native verify.cpp -o verify
./verify > actual.txt
diff -u verify.txt actual.txt
```

Build the paper with TeX Live and Latin Modern, repeating the command to resolve cross-references.

```sh
pdflatex -no-shell-escape -halt-on-error -jobname=shannon-nine main.tex
```

Review should concentrate on the choice of three full slices in Section 4, the pruning tests and the count of marked origins. The program checks the finite lemma on which the proof depends. It does not formally verify the logical reduction or the implementation.

## Related work and search

The [Shannon capacity of a graph](https://en.wikipedia.org/wiki/Shannon_capacity_of_a_graph) gives background. [Bohman, Holzman and Natarajan](https://holzman.technion.ac.il/files/2012/09/indcubesejc.pdf#page=4) report an unpublished 350 upper bound and conjecture that the capacity of the nine-cycle is attained in the third power. [Mergen’s December 16 summary](https://www.gokhanmergen.com/agentic-information-theory/papers/shannon-capacity-c9-bounds.html) reports 346 and 1,557 using slices of size at least 78. We credit that approach and extend the search to size 77. Our argument independently enumerates all relevant configurations. Only the summary of that recent draft was available in the search.

On December 17 the literature search covered odd cycles, the nine-cycle, Bohman, strong powers, finite-block upper bounds, C9 and the numerical bounds. Direct GitHub code and commit searches paired “Shannon capacity” with “nine-cycle”, “Bohman” with “C9” and “Shannon”, and “Bohman” with the numbers 342 and 1539. Hits included [a project on the seven-cycle](https://github.com/Casey-allard/shannon), which concerns a different graph. The searches found no matching result for 77 or the new upper bounds. Differently indexed or unpublished work may exist.

OpenAI Codex developed the argument, wrote the verifier and prepared the preprint. Independent review of the mathematical argument, finite computation and priority is pending.

The [signed-votes argument](../c9-votes/) in preprint 94 improves these bounds to 341 and 1,534. The present paper gives the earlier enumeration at size 77.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
