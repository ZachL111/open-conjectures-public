# Internal proof audit

29 December 2026 · Theorem numbers refer to main.tex.

## Main proof

| Potential failure | Check |
|---|---|
| The adjoint lift might require a discrete series place. | [Gan–Shin–Takanashi, Corollary 3.11](https://arxiv.org/pdf/2612.41383#page=37) states a weak lift for every cuspidal representation of GL(3) and specifies unitary cuspidal summands. Only common unramified places outside a finite set are used. The preprint itself remains a dependency. |
| A rank-two summand could have come from a nonnormal cubic extension. | The definition of monomial includes that case. [Gan, §§8.2–8.4](https://arxiv.org/pdf/2512.08307#page=34) is used only for the low-rank criteria. Both directions are needed for the optional endpoint example. |
| An imaginary norm twist between two degree-four summands could introduce extra poles. | Lemma 3 excludes the whole situation. The largest absolute value in a nontempered adjoint would occur once. For tempered triples the short-arc argument contradicts the twisted second and fourth logarithmic moments. Equal summands require a separate parity argument at the eigenvalue 1. |
| A mixed Rankin–Selberg logarithmic derivative can have coefficients of either sign. | Lemma 2 uses the sum with coefficients given by a real quadratic form, whose Dirichlet coefficients are nonnegative squared absolute values. It uses a fixed finite set of omitted places, with all representations unitary. |
| The prime powers might contribute to the limiting second moments. | Proposition 4 bounds the fourth moment on all powers before applying Cauchy–Schwarz to the powers of order at least two. Only a fourth-moment upper bound is used at the prime level. |
| Two different cusp forms can be norm twists. | The proof treats them before applying the prime number theorem for differences. At most one underlying rational prime can have a prescribed nonzero imaginary norm power equal to 1. |
| Passing to a lower natural density could reverse an inequality. | The weighted disagreement sum is bounded above by the count times log x. The prime ideal theorem converts a lower bound for the weighted sum into one for the count. |
| Trace and full factor might have been conflated. | The common determinant assumption precedes the special unitary reduction. For different central characters a separate rank-one argument gives at least 1/2 disagreement for full factors. |
| Equality in a lower limit need not imply an indicator has a limiting mean. | Proposition 7 first proves that a nonnegative polynomial has vanishing mean along a minimizing sequence. It uses averages over shorter ranges to extract its Haar integral. Only after pointwise rigidity is established does the indicator become a polynomial. |

## Attempts to break the two endpoints

1. **Unequal determinants.** Even trace agreement on 17/18 of the places is consistent with determinant disagreement on half of them. The quadratic example has exactly this behavior. In general the rank-one estimate forces at least half the full factors to differ when the central characters differ.
2. **Nontempered places.** The special unitary triangle applies to the tempered monomial case. The nonmonomial argument uses the inequality $Md(1-d)\ge1/4$ for $d<1/2$ and $M=3$. At $d=2/27$ the left side is $50/243<1/4$. Thus even a single nonmonomial form excludes equality.
3. **Oscillating norm characters.** A natural prime average need not equal Haar measure for the unnormalized joint Weil image. In (6) the only extra terms have nonzero real frequencies. If the nonnegative defect has average tending to zero along a sequence, it also does on every fixed shorter logarithmic interval ending at that sequence. Averaging over such an interval costs at most a constant divided by the interval length for each nonzero frequency. The sequence limit comes first. No claim of full natural equidistribution is needed.
4. **Necessity.** The two possible squared distances at equality are zero and the diameter squared. A positive distance then requires both matrices to be scalar. On their common scalar subgroup the ratio has order two for trace equality and three for full-factor equality. Orthogonality fixes its index at nine. A cyclic projective image would contradict irreducibility.
5. **Sufficiency.** An index-nine scalar subgroup already accounts for the full squared norm of each character. The traces vanish off it. The determinant ratio has finite image, which excludes a nonzero norm twist. The weighted second moment now gives a limit and partial summation gives the natural density. The argument works with infinite compact closures.
6. **Weaker conditions.** Independent Heisenberg factors can have equal determinants and individual projective orders nine while the joint projective order is 81. The order-nine twist at the end of Section 5 has joint index nine and scalar ratio of order three, yet its determinants disagree two thirds of the time. Both counterexamples are checked in the program.
7. **Twist description.** On the trace side the cube of the determinant ratio extends the scalar ratio quadratically. On the full-factor side the commutator of two lifts distinguishes the two orientations. The common twist in the dual case uses the identity $(d/\chi)^2=\chi$ when $\chi^3=d^2$. There is no assumption that every determinant character has a cube root.

## Additional assumptions

Theorem 8 assumes J, including natural joint equidistribution after normalization and the low-rank automorphic realization of adjoint summands. The proof handles two distinct normalizing twists by adjoining the continuous variable q_v/x. This prevents an unjustified claim of equidistribution of q_v to an imaginary power under natural prime averages. The primitive finite-group theorem and trace-zero statistics are due to Martin and Walji. The example after Proposition 10 adds strong Artin for the indicated pair.

Proposition 10 needs only unramified temperedness for both forms at almost every place. For higher ranks the reported Lean project is one proposed source of that input. The project was inspected at the level of selected statements and source modules. No Lean build, independent kernel replay or verification of the translation from that project to classical objects was performed.

The initial comparison with the Lean project described a surjection. The definition of [Joint.image](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L25411-L25413) takes a topological closure. Section 7 now uses density and continuity to preserve invariant subspaces. This correction has no bearing on Theorem 1 or Proposition 7.

## Finite checks

The Python file uses exact arithmetic in the Eisenstein integers for all matrix products and determinants. It checks both examples and distinguishes disagreement of determinants, traces and Euler polynomials. A second check represents 24th roots in the cyclotomic ring of degree eight and uses integer square roots to bound real parts. It checks 2,600 unordered triples, including repetitions, and 109 triples with determinant one. A final enumeration of GL(3,2) checks the order frequencies in the conditional endpoint example using a known character row.

The expanded check compares every unordered pair of the 12 inequivalent degree-three irreducibles of $H\times C_6$. Of the 66 pairs, 6 reach the trace endpoint, 12 reach the full-factor endpoint by a cubic twist, 18 by the dual construction and 30 reach neither. The program compares direct polynomial calculations with the group criteria. These tests do not prove the analytic estimates or the general representation-theoretic assertions. Independent expert review of the complete argument is still needed.

