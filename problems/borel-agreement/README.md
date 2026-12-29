# Local agreement of sums of Hecke characters

[Manuscript](borel-agreement.pdf) · [LaTeX](main.tex) · [Exact checks](verify.py) · [Output](verify.txt)

Prepared for Zachary J. Lewis · 29 December 2026 · Unrefereed preprint

At rank three the lists $A=\{1,\alpha,\alpha^2\}$ and $B=\beta A$ for independent cubic characters agree locally on a set of density $7/9$. [Rajan’s Conjecture 3](https://repository.ias.ac.in/95366/1/Refinement.pdf#page=8) gives a cutoff of $3/4$ using the integer part convention. Proposition 2 shows that these are all extremal triples up to a common twist.

## The proposed replacement

At rank $n$, form a list of candidates for the least density of local disagreement.

- Enter $1/(2m)$ for every power of two $m\le n$.
- Enter $2/(3m)$ for every $m=2^a3^j\le n$ with $a\ge0$ and $j\ge1$.

Theorem 1 gives the minimum of the list. The proof uses all power traces to compare spectra. In particular the projection to a primary factor can detect a disagreement even when a first trace vanishes.

## What to check

The new part of the lower-bound argument is the shape of functions on 3- and 5-groups satisfying both support restrictions in Lemma 4, followed by the zero-sum argument at exceptional mass 15 in Lemma 5. The numerical tests check the inequalities and examples directly. A proof in all ranks needs the induction in the paper.

## What is new here

Rajan supplies the reduction to finite characters. The first support estimate also follows from the divisor-chain uncertainty theorem. A balanced integral function on the cyclic group of order six can have Fourier support proportion $1/6$ at mass three, strictly below $2/9$. Its all-powers discrepancy is $1/2$. Thus even optimal first-trace estimates alone do not settle the multiset problem. The proof also uses the shape of near-minimal supports on 3- and 5-groups, the integer constraints and a separate argument at mass 15. The trace triangle used in rank three also appears in the [degree-three companion paper](https://github.com/ZachL111/open-conjectures-public/tree/88d9065668dbbc39a2e2016760dd8523b744d197/problems/sharp-densities-gl3/).

The initial draft conflated a subgroup of order nine with the ambient group in a rank-nine example. The independent cubic character makes the ambient order 27. The verification script now checks that exactly two of the 27 elements give a discrepancy.

An internal review found no earlier resolution of the exact all-rank question in the literature and public code screened. Independent review and priority checks remain outstanding.

## Reproduction

Run `sh verify.sh` here using Python 3.9 or newer. Two passes of `pdflatex -no-shell-escape -halt-on-error main.tex` build the paper. The script counts the 72 residue classes modulo 91 and tests 1,423,276 pairs of character lists across ten group and rank choices, 19 constructions and the numerical estimates. The all-rank induction is a written proof.

OpenAI Codex developed the arguments, wrote the manuscript and performed internal adversarial checks. The release time and references appear in the PDF.
