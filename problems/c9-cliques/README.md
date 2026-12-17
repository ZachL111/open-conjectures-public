# Clique covers and unique maximum codes in the nine-cycle cube

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Computer-assisted classification of restricted alphabets · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:29:56Z · Original manuscript completed 2026-12-17T17:16:42Z

[Paper (PDF)](c9-cliques.pdf) · [LaTeX](main.tex) · [Exhaustive program](verify.cpp) · [All representatives and covers](verify.txt) · [Independent example checks](check.py) · [Check transcript](check.txt)

## Exact restricted result

Consider an induced alphabet in the third strong power of the nine-cycle. Require a cover by 81 cliques and a unique independent set of size 81. The proposed maximum alphabet size is **643 of the 729 symbols**. There are 944,784 attaining alphabets in 27 orbits under translations, coordinate reflections and coordinate permutations. All have Shannon capacity 81. Every product of these alphabets has a unique maximum code.

Here is one example, with all coordinates taken modulo nine.

1. Start with the 81 points satisfying $x+2y+4z=0$.
2. Replace $(0,0,0)$ and $(0,2,8)$ by $(0,1,8)$ and $(0,3,8)$.
3. At each of the resulting points $p$ take the eight symbols in $p+\{0,1\}^3$. Their union has size 644.
4. Delete $(7,1,3)$. The unique maximum code in the remaining alphabet is $z=2x+4y+5$.

The upper bound requires an ordinary cover by 81 cliques. It leaves open the corresponding extremum for fractional covers, as well as the conjectured value $81^{1/3}$ of the unrestricted Shannon capacity of the nine-cycle.

## A product theorem

If each factor admits a partition into $q$ cliques and has a unique maximum independent set of size $q$, the strong product has the same uniqueness property. At deficit $t\ge1$, at most $(q-1)t(2t-1)$ words lie outside the unique maximum, independently of the number of factors. In particular every code one word below maximum is obtained by replacing one coordinate line by a code of size $q-1$ in that factor. The paper describes all choices when missing positions in the grid of clique labels have pairwise Hamming distance at least three.

## Proof and checks

An 81-clique cover extends to 81 translates of a two-by-two-by-two cube. The main computational step classifies arrangements of 81 such cubes leaving at most five units of overlap, measured as 648 minus the cardinality of the union. In each direction a nonnegative integer cost controls both the layer sizes and the area lost in projection. This lets the program enumerate consecutive layers even when their combined size exceeds 18.

The C++ search is needed for the upper bound and the completeness of the classification. The Python checker independently tests the explicit example and all 27 orbit representatives. The transcript uses a three-digit string per grid point. Each orbit line gives 86 holes followed by 81 cube origins. The Python checks count planes using the known classification and directly verify the covers. They do not establish exhaustiveness.

Use GNU C++17 with unsigned 128-bit integers, Python 3.10 or later and pdfLaTeX. Keep assertions enabled.

~~~sh
g++ -std=c++17 -O3 -Wall -Wextra verify.cpp -o verify
./verify | diff -u verify.txt -
python3 -I check.py | diff -u check.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=c9-cliques main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=c9-cliques main.tex
~~~

## Predecessors and priority

[Bohman, Holzman and Natarajan](https://holzman.technion.ac.il/files/2012/09/maxindejc.pdf) classify the 81-word codes. Their [2013 paper](https://doi.org/10.37236/2598) gives the capacity conjecture. [Mergen](https://github.com/gokhanmergen/agentic-information-theory/blob/dc0f70dc1e09eb274a1e27258265c4d704901e74/paper/shannon-capacity-c9-bounds/main.tex) studies near-maximum codes and local product rigidity. The companion [local exchange paper](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/c9-exchanges/) gives a 513-symbol example under strict fractional coverage. This paper reuses its maximum-square and strip enumeration techniques and supplies the new overlap cost, classification and product argument.

The 17 December searches included the web, arXiv full text, and GitHub file and commit results for combinations of C9, nine-cycle, cube, clique cover, 643, unique maximum, local rigidity and Shannon capacity. I found no previous classification of this extremal problem. The search is incomplete. No claim of established priority is made.

OpenAI Codex developed the argument and checks. Independent expert review is outstanding.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
