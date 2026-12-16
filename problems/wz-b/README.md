# Unimodality and its exceptions for a two-parameter q-factorial ratio

**[Paper](wz-b.pdf)** · [LaTeX](main.tex) · [Certificate runner](verify.sh) · [Separate expansions](audit.py)

2026-12-15. **Candidate solution of the (6b) case** of [Warnaar and Zudilin, *q-rious unimodality*, equation (6b), Conjecture 5 and the remark after Lemma 7](https://arxiv.org/pdf/2502.03993#page=5). For integers $m\ge n\ge0$ put
$$
B(m,n)=\frac{[2m]![n]!}{[m]![m-n]![2n]!},\qquad [j]=1+\cdots+q^{j-1}.
$$
The specific conjecture says $(1+q)B(m,n)$ is unimodal. Their stronger prediction is that $B$ itself is unimodal except at $(4,1),(5,1),(7,1),(8,1),(8,3)$ and $(2a+1,2a-1)$ for $a\ge1$.

Each exceptional pair is coprime. Consequently the candidate also gives unimodality without the extra factor for every simultaneous dilation by an integer at least two, as predicted in the same remark.

The positivity and polynomiality are already known by [Warnaar and Zudilin, *A q-rious positivity*, Proposition 3](https://arxiv.org/pdf/1003.1999) and the three-term recurrence in (7) of the first paper. [Qin, *Unimodality of the q-super Catalan polynomials*](https://arxiv.org/pdf/2611.38062) resolves the neighboring family (6c). An initial search on 2026-12-15 for “Warnaar”, “Zudilin”, “6b”, “B(m,n;q)”, “Bober”, “height one”, “factorial ratios”, “Qin” and “unimodality” in combination found no proof for (6b). This is a restricted problem. The status of the general conjecture is separate. Priority remains uncertain.

## Candidate proof and verification

Write $k=m-n$, $B_{k,n}=B(n+k,n)$, $D=k^2+3kn$. Factorial cancellation yields
$$
B_{k,n}=\prod_{j=1}^k\frac{(1-q^{2n+2j-1})(1+q^{n+j})}{1-q^j}.
$$
It suffices by reciprocity to show $[q^t](1-q)B_{k,n}\ge0$ for $t\le D/2$. The [standalone draft](main.tex) gives the complete argument, including the finite certificates and instructions for checking them.

| Region | Argument |
|---|---|
| $k\le1$ | Direct interval products |
| $2\le k\le4$ | Exact residue classes and Newton differences in two coordinates |
| $5\le k\le49$ | [Cyclotomic lower polynomials](fixed.md) and homogeneous expansion for $n\ge57$, direct comparison for $n<57$ |
| $k\ge50,\ m<600$ | 151,525 exact first-difference comparisons of whole rows |
| $k\ge50,\ m\ge600$ | Low coefficients by partition comparison, then a tilted integral with rigorous frequency bounds |

Run `./verify.sh` with Python 3.9 or newer, assertions enabled, and a C++17 compiler supporting signed and unsigned 128-bit integers and overflow trapping. Select the compiler with `CXX` and one to six worker threads with `JOBS`. Saved results are in [small.log](small.log), [fixed.log](fixed.log), [analytic.log](analytic.log) and [finite.log](finite.log). The separate diagnostic `python3 -B audit.py` compared 861 direct expansions from the original factorials and tested 273,032 lower-bound inequalities against direct series coefficients. These additional comparisons passed on 2026-12-15. They check the routines on examples, without certifying the entire proof.

## Development and originality record

2026-12-15. The first difficulty was that the periods in the partial fractions of a fixed difference $k$ grow rapidly. Taking the minimum separately in each power of the index at each cyclotomic factor keeps the full main polynomial and bounds the errors without enumerating the joint period. The first version required $n\ge k^2$ to cut off a central sum. A cumulative upper bound on the omitted terms brought the threshold down to at most 57 throughout the required range. For $k=3,4$ these lower polynomials were insufficient. Exact finite differences on residue classes handle those cases and the exceptional parity at $k=2$.

For large differences the Fourier method draws on Qin §§2–3 and our local and harmonic estimates in the [first](../super-narayana/unimodality/full.md) and [second](../super-narayana/unimodality/c2/main.tex) companion drafts. This family admits a separate prefix identity for all frequency profiles. A squared sector weight and a Cauchy derivative bound handle the imaginary part uniformly as $m/k$ becomes unbounded. The proof gives all the estimates and credits the reused code. The first harmonic grid had one starting endpoint misaligned with its mesh. The grid now starts at $.30$ in that row, ensuring the terminal cell at 1 covers all larger ratios.

Before finalizing the candidate on 2026-12-15 I repeated searches for the exceptional pairs, height-one factorial ratios, the equivalent Gaussian quotient, cyclotomic corrections and Fourier proofs. The identity
$$
B(m,n)=\frac{G(2m,2n)G(2k,k)}{G(m,n)},\qquad G(a,b)=[a]!/([b]![a-b]!),
$$
gives an additional search formulation. I found no solution for this family.

A later scope check on 2026-12-15 located [A q-rious counterexample, Corollary 6.1](https://projectdiderot.com/papers/ae0f59f5-0adf-4644-8fc3-9962ffac8876) and [Correia, Theorem 1](https://doi.org/10.5281/zenodo.24997906). The preprints report counterexamples to the unrestricted conjecture and to eventual positivity and unimodality under dilation. We checked their statements in the papers. Their proofs have not been independently verified here. The positive claim in this folder is confined to the stated family.

In a second internal reading on 2026-12-15 we checked the residue cutoffs, the carry recurrence, the frequency ranges, the sector derivative and the coverage of the exceptional list against the original statement. The displayed envelope for the squared sector weight gives $(1.01+16^2)^2<66055$. We replaced 66049 by this safe upper bound and reran the scalar comparisons. The resulting integral bound still passes.

This is a candidate proof awaiting independent mathematical review and a priority check. A high-value next check is to reconstruct the periodic lower polynomials and harmonic bounds independently for the full parameter range.

## Phase correction on 2026-12-15

The original phase test in the shared program used an unscaled length as an index on its grid. This made the phase upper bound $1.80$ through $t=6$ invalid. The revised paper uses $12$, which preserves the cost bound $.001$. See the [correction record](../../VERIFICATION.md#3-fourier-phase-verification) and [regression test](../super-narayana/unimodality/test_phase.py).
