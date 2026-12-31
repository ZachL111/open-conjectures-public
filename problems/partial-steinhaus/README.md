# Partial Steinhaus sets in three dimensions

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Manuscript](partial-steinhaus.pdf) · [LaTeX](main.tex) · [Statements](Statement.md) · [Prior work](PRIOR-WORK.md) · [Check transcript](check.txt)

[Goldstein and Mauldin, Section 4](https://arxiv.org/pdf/1304.8047#page=7) leave open the existence of a 5-partial set. Their independent-permutation heuristic suggests that there are no examples at primes from eleven onward. The proof gives explicit partial sets at 5, 7, 9 and 11. The construction at eleven uses icosahedral symmetry and gives at least 3,797,498,335,832,410 partial functions at that prime.

The paper also proves a divisibility theorem, an upper bound by entropy, and a sharp degree theorem for the associated line functions. Among odd primes, only three and five allow solutions with all line permutations affine.

Goldstein and Mauldin’s Conjecture 3.5 concerns sufficiently large primes. These results leave that conjecture and the existence of a set meeting every isometric copy of the three-dimensional integer lattice in one point unresolved.

## Checks

Run `sh verify.sh` with standard Python 3.9 or newer.

- [five.py](five.py), [seven.py](seven.py), [nine.py](nine.py) and [eleven.py](eleven.py) verify distinct residues and all unordered pairs in the original sum-of-squares coordinates. Each runs independently of the search that produced the seeds.
- [orbit.py](orbit.py) checks the finite counts used in the lower bound at eleven.
- [degrees.py](degrees.py) tests the formula for unrestricted sections on all lines for primes from 5 to 23 and replays the tables at five and seven. The degree theorem has a symbolic proof.

Compile `main.tex` with Tectonic or run pdfLaTeX three times.

OpenAI Codex generated the proofs, constructed and tested the examples, screened the literature and helped prepare the manuscript. Independent human review of the arguments and priority remains outstanding.
