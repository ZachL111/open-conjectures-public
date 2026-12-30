# A five-letter word without weak abelian squares

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Preprint](five-letter-walk.pdf) · [Manuscript source](main.tex) · [Seed](word.txt) · [C++ verifier](prefix.cpp) · [Python continuation](finish.py) · [Literature check](PRIOR-WORK.md)

## Statement

Start with 0. Replace every symbol $j$ by the [133-letter word](word.txt) with $j$ added to every letter modulo five. The iterates are nested prefixes of an infinite word.

**Any two adjacent nonempty blocks have different letter frequencies, even if the block lengths differ.** Equivalently, starting at zero in $\mathbb N^5$ and reading letter $i$ as a step by the $i$th positive standard basis vector gives a walk without three collinear vertices.

In fact, if $m$ is the shorter length, the Euclidean distance between the frequency vectors is at least $10^{-24}\,m^{-\beta}$, where

$$\beta=1-\log_{133}\sqrt{(4383-49\sqrt{5})/2}=0.216106\ldots.$$

This exponent is sharp for this particular word. The smallest distance achieved in the first $N$ symbols has order $N^{-\beta}$. To prove the upper bound we use a two-dimensional projection and an intermediate value argument to cancel the two fastest expanding Fourier modes of the centered walk.

This answers the dimension-five question in [Cambie, Kalviainen and Shallit, §6](https://arxiv.org/pdf/2609.20366#page=14). The dimension-four question remains open here. The original [Erdős problem 193](https://github.com/q5m-ai/erdos-193) on bounded integer steps was already solved. No claim about their specific length-fourteen word is needed.

## Proof and reproduction

Run `sh verify.sh` here with Clang supporting signed 128-bit integers and Python 3.9 or newer. This script compiles and runs the two search passes in a temporary subdirectory and compares the output to [the transcript](check.txt). It also runs an [exact check](check_plane.py) of the word as printed in the paper and the projection intervals used in Section 5.

The proof interpolates the integer vertices by a continuous self-similar curve. After scaling, a hypothetical triple of collinear points lies over two consecutive substituted words. A lower bound on centered slopes excludes very short time gaps. For all remaining triples a linear projection, checked at the eight corners of a box of possible times, either certifies separation on the box or leads to a subdivision. The computation terminates with every box covered.

To run just the separation calculation, put `prefix.cpp`, `word.txt` and `finish.py` in a clean directory and run

~~~sh
clang++ -O3 -std=c++17 -ftrapv prefix.cpp -o prefix
./prefix < word.txt > boxes.txt
python3 finish.py < boxes.txt
~~~

Each command must succeed. The C++ pass writes its counts to standard error. The temporary file carries the unresolved boxes and an end marker to the Python pass. The expected record is

~~~text
Distinct normalized factors 44370
Boxes by depth 3677567 175697982 75250912 7489275 680612 254652 44132
Boxes for finish.py 503
Counts (64, 17, 16, 19, 17) Gram entries (5291, 3075, 3124) whole radius 4651
Slope boxes by depth [(0, 71816), (1, 4330)]
Continued boxes by depth [(6, 503), (7, 30516), (8, 26602), (9, 10152), (10, 122)]
All 503 residual boxes separated
~~~

Both passes use integer computations. An interrupted run, an assertion failure or a missing end marker leaves the verification incomplete. The mathematical reduction to these checks appears in the manuscript. This is a computer-assisted proof and has no proof-assistant certification.

Zachary J. Lewis directed the investigation. OpenAI Codex and its parallel agents developed the construction, wrote the proof and programs, performed internal checks and searched for prior work. Independent human review of the proof and priority remains outstanding.
