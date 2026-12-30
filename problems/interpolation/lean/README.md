# The finite interpolation problem in Lean

[Manuscript](../interpolation.pdf) · [Entry point](Erdos1131.lean) · [Rational equations](Equation.lean) · [Replay](replay.log)

This project proves the uniqueness of the optimal nodes, the classification up to permutation, and a value rule at a uniquely specified real algebraic system. The degree estimate, matrix signature formula, sample minimal polynomials and decimal tables are separate arguments outside Lean.

## How to read the answer

[Erdos1131.lean](Erdos1131.lean) uses the definitions of `Admissible`, `functional`, `values` and `M` from the [Formal Conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1131.lean). The nodes are embeddings of `Fin n`, and the integrand is the sum of squares of evaluations of Mathlib's Lagrange basis. The adapted statement retains the [Apache 2.0 license](LICENSE.txt).

* `Erdos1131.erdos_1131.parts.i` proves the value identity for all natural `n`. The empty and one-node values are 0 and 2.
* For at least two nodes, `Erdos1131.nodes n` gives the ordered tuple of length `n+2`. Classical choice picks the unique solution of `Nodes1131.Balanced`, which uses only order constraints, endpoint conditions and rational equations. `Nodes1131.rationalValue` evaluates a finite expression there. The [definitions](Equation.lean) expand products into monomials by summing over subsets. They involve no infimum, integral or derivative. The Lean answer is implicit and noncomputable.
* `Nodes1131.unique_balanced` in [Minimum1131.lean](Minimum1131.lean) proves existence and uniqueness for the equations. `Erdos1131.erdos_1131.unique` gives a separate existence and uniqueness theorem stated just in terms of the original integral on ordered embeddings. `Erdos1131.minimizing_permutations` handles arbitrary order and `Erdos1131.erdos_1131.symmetry` gives reflection symmetry.

## Proof map

1. [Objective](Objective.lean) and [Functional](Functional.lean) connect the integral and the finite sum of nodal weights times moments. [ChamberCompact](ChamberCompact.lean) proves compactness of the ordered sublevels. [Fejer](Fejer.lean) and [Endpoint](Endpoint.lean) prove the endpoint reduction.
2. [Integral1131](Integral1131.lean), [Triple](Triple.lean) and [Hessian](Hessian.lean) compute the first and second derivatives. [FrameExists](FrameExists.lean) obtains the interlacing frame. [Spectral1131](Spectral1131.lean), [Edges](Edges.lean) and [Energy](Energy.lean) give the spectral argument and positivity criterion.
3. [Stationary](Stationary.lean) and [Second1131](Second1131.lean) give the two linear systems. [GroundState](GroundState.lean) and [LocalBound](LocalBound.lean) prove the local estimate. [Moment](Moment.lean) proves the reciprocal moment inequality, [MomentLink](MomentLink.lean) supplies its hypotheses, and [PairComparison](PairComparison.lean) proves the strict comparison.
4. [Critical](Critical.lean) proves `Nodes1131.critical_pos`, strict positivity of the actual second derivative in every nonzero endpoint-preserving direction at criticality. [Minimax](Minimax.lean) uses a compact-sublevel mountain pass argument. [FreeNodes](FreeNodes.lean) connects it to free coordinates. [Minimum1131](Minimum1131.lean) and [Symmetry1131](Symmetry1131.lean) move from the fixed-endpoint chamber to all admissible tuples.

## Reproduction

Use Lean 4.33.1 and [the pinned Mathlib revision](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474). In this directory run

~~~sh
lake exe cache get
lake build
lake env leanchecker --fresh --verbose Erdos1131
~~~

To use previously built packages at the recorded revisions, give absolute paths and an output directory that does not yet exist.

~~~sh
bash check-local.sh /path/to/.lake/packages /path/to/lean/bin /new/output/directory
~~~

Both routes have been run. [The transcript](replay.log) records the second route, which treats warnings as errors. The final theorem reports show only `propext`, `Classical.choice` and `Quot.sound`. The fresh replays use the same Lean kernel implementation as the builds. These are internal checks by OpenAI Codex. Independent human review remains outstanding.
