# Proof audit and computational checks

17 December 2026 · [Manuscript](nondeterministic-excursions.pdf) · [Status and prior work](sources.md)

## How the proofs emerged

Two parallel Codex research threads worked from the original definitions. One looked for a finite description of reachable heights. That led to deleting equal deficits and splicing a small representative of a residue with a maximal sequence. Tracking both extrema is useful for Conjecture 6.6. By itself that description leaves two potentially unbounded heights, so the bounded-minimum argument of the source paper's Theorem 6.8 does not settle 6.7.

The other thread tried to select a unique realization directly. Storing all competitors relative to a guess would take unbounded space. The decisive step was to choose an improving competitor changing as few positions as possible. A large separation would allow balanced changes on opposite sides of its peak to be undone. This gave a quadratic comparison window and avoided any assumption about nonpositive steps. The final manuscript gives the weighted first-return equations, extends the comparison to signed bridges and treats the structural results separately.

## Checks of the argument

| Potential failure | Reason the draft survives it |
|---|---|
| Equal sums might require more entries than are available. | Over the first $2M$ moves either list can supply every requested entry. The $2M+1$ partial sums lie in $2M$ integer slots. A repeated value requires both signs, and the less frequent sign contributes at most $M^2$. |
| An improvement might end arbitrarily far below the guess. | If the gap is strictly below $-M$, reverting a negative change raises later heights by at most $M$ and leaves a strict improvement. |
| Resetting positions could cross zero or lose the tie break. | The chosen changes lie strictly after the first crossing and before the return to the threshold. Inside that interval the signed separation exceeds $M^2$ before the resets. The first changed letter and the final height survive. For a negative separation the modification raises heights. |
| The machine might combine pieces of incompatible rivals. | Each stored pair has a whole prefix realizing it. All information needed for one extension is the guessed height, the offset and the first strict comparison. The set update takes a union of actual extensions. |
| A favorable rival could be discarded too early. | Lemma 3 supplies one better rival inside the band at **every** prefix. It need not be the preferred witness. For bridges the comparison is only among returns, so the final separation is zero. |
| Several runs might parse the same word. | Only the guessed increment sequence branches. There is a unique winning guess. The decomposition into an initial transition and a possible first return is unique, and transition-specific symbols preserve distinct choices of the same letter. |
| Negative powers of markers or specializations could cause problems. | The coefficient field permits Laurent monomials. All transitions have positive time degree. The Jacobian specializes to the identity at time zero. Excursions and unit weights have their own direct systems. |
| Combining two deficit sequences might violate a prefix ceiling. | Reserve all positive positions of the small sequence. Discard a prefix of the maximal sequence whose total pays for the entire small sequence. Further deletions only decrease partial sums. This works even when the ceiling later drops. |
| A fixed residue description might fail to be a type. | The bottom mask depends on offsets within each class. The maximum of the unpruned base survives the bottom mask. Its excess over the desired width is determined by that width modulo the period, so the top mask is fixed as well. |
| The automaton might need a forbidden comparison of two heights. | Small maxima admit exact tests of both extrema. At a large maximum, the state already distinguishes narrow and wide sets. In a wide set, a negative candidate can be raised by whole periods using Lemma 6. Above the minimum threshold all candidates share the same unknown summand. |

Three internal Codex readings of successive drafts found no unresolved mathematical objection. Review led to an explicit grammar, transition-specific nonterminals, a return-only comparison for bridges and clearer finite-alphabet scope. These reviews share a model family. They provide no external endorsement.

## Reproduction and coverage

Run `sh verify.sh` here. The committed transcripts were reproduced with Python 3.12.16. All comparisons are exact.

| Test | Coverage | Independent calculation |
|---|---|---|
| All words of lengths 0–5 over the seven nonempty subsets of $\{-1,0,1\}$ | 19,608 words, 271,453 choices | Generate the full Cartesian product, filter by actual partial sums and compare the winning tuples in both modes. |
| All words of lengths 0–5 over $\{-3,1\},\{-2,0,2\},\{1,4\},\{3\},\{-5\}$ | 3,906 words, 66,430 choices | Same comparison with holes, larger jumps and forced steps. |
| Long words with seed 607 | 100 length-40 words, 13,438 endpoint representatives | Keep the lexicographic maximum for every attainable height without a band. |
| Quadratic lower bound | $M=2,\ldots,40$ in two modes | Check the all-zero and all-nonzero witnesses. Cutting the band to one below the forced peak causes 78 expected failures of uniqueness. |
| Joint endpoint markers | 816 nonzero coefficients through degree 15, then 1,436 through degree 9 on the sparse alphabet | Compare a weighted count of guesses to direct propagation of reachable sets. Letter weights are distinct primes. This is a numerical specialization in the letter variables. |
| Residues and type masks | 37,682 transitions, including 28,572 above the large-height threshold | A separate implementation propagates sets of actual heights. It checks deletion, bounded offsets, reconstruction, two successive prunings and the high-state update. |

The last check explores every set reachable while the prefix maximum stays at most 16 for $B=1$ and 42 for $B=2$, including every outgoing edge of those sets. Each alphabet contains all nonempty subsets of $[-B,B]$ of spread at most $B$. There are 153 and 1,387 visited sets, respectively. For $B=3$ there are 16,112 further transitions from deterministic stress cases with seed 231103234. An intentionally incorrect interval rule misses the minimum 150 times.

**Additional checks, 17 December 2026.** The original high-state test passed the exact minimum to the predictor and omitted the update of the width modulo $L$. The revised test supplies only the finite record and the permitted minimum test. It uses the value $B+1$ to represent every $m>B$. The predictor returns the change in the minimum. In a narrow state there is no clipping, so the test translates the old set to have minimum $B$ before extending it.

In all 20,652 transitions from wide states with $h>H$, the program checks the predicted residue $(d+c-(m'-m))\bmod L$ against the width of the explicit new set. Of these, 4,762 use the branch $m>B$. A sign error in this update is invisible when $L=2$. The mixed-residue test with $B=3$ and $L=6$ detects it.

### Additional fault tests

In separate in-memory copies, each of the following changes triggered an assertion. To reproduce, make **one** change in a scratch copy and run the indicated function. The first four failures already occur within the seven-letter alphabet at depth 3.

| File and function | Deliberate fault | Test |
|---|---|---|
| verify.py, advance | Set `first = 0`, admitting negative rivals | exhaustive, Motzkin |
| verify.py, win | Use `smaller & zero` for equal endpoints | exhaustive, Motzkin |
| verify.py, win | Ignore all strictly lower endpoints | exhaustive, Motzkin |
| verify.py, win | Check lower endpoints even for signed bridges | exhaustive, Motzkin |
| verify.py, window | Return only $M$ | lower_bound() |
| second.py, predict | Replace `y %= self.L` by `y = 0` | exhaustive(2, 42) |
| second.py, predict | Add the change in the minimum instead of subtracting it in the width update | mixed_residues() |

The finite checks test consequences and implementation details. The universal statements rely on the arguments in the paper. No efficient bound on the number of states or explicit minimal polynomial for a particular alphabet is claimed.

## Review of the release text

Two reviewers who did not develop the proofs and one contributor examined separate challenge copies. Each copy contained one deliberately introduced fault. Before checking the clean manuscript, the readers caught the following errors.

1. After a first return to level zero, using the positive-level column instead of the bottom column loses valid excursions. The last equation correctly uses $U_0 P D V_0$.
2. Increasing every top deletion offset by one can remove an attainable height. Repeating $\{0,2\}$ supplies a test case. The clean rule uses $\delta+a$.
3. Testing a rival against the previous guessed height could discard a valid zero step on $\{0,1\}$. The test uses the new guessed height $X_i+u$.

The two independent readers checked the arguments in the staged text again. The earlier audit table records the mathematical inferences re-derived by hand, including the role of the imported definitions. These are internal AI reviews. An end-to-end Lean proof would require a formal development of the comparison construction, the grammar-to-run correspondence, the polynomial system and the independent automaton theorem. The machine checks here cover the finite cases specified above.

Combinatorialists can use the joint series to count successful inputs with both endpoints marked. Formal-language researchers can use the bounded comparison to remove ambiguity even when a word has many feasible paths.
