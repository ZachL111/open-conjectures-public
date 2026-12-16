# Kernel checks for Hardin's binary rectangles

2026-12-15. Standalone Lean 4.33.1 project. Only Lean's bundled standard library is required.

```sh
LEAN_NUM_THREADS=2 lake build
lake env lean -j2 WidthThree.lean
```

## Width three

[WidthThree.lean](WidthThree.lean) proves the following recurrence recorded as empirical in [OEIS A183304](https://oeis.org/A183304).

```lean
theorem A183304 (n : Nat) : a (n+4) = 2 * a (n+3) + a (n+1)
theorem A183304_initial : a 1 = 1 ∧ a 2 = 4 ∧ a 3 = 9
```

The sequence is half the length of an explicit enumeration of valid grids. Each grid is a list of actual Boolean triples. Every cell tests twice its number of equal neighbors against the length of its neighbor list, omitting missing rows. Read the boundary convention directly in `okRow` and `valid`. The theorems `mem_solutions` and `nodup_solutions` certify that the enumeration is exhaustive and duplicate-free. The theorem `twice` proves that division is exact at all positive heights.

**Proof method.** Fix a row and its optional predecessor. Write $F_j$ for the number of ways to append $j$ rows so that the fixed row and everything below it pass the test. For all 72 choices of state the kernel checks $F_4=2F_3+F_1$. Extending the first row of the suffix gives a common linear summation operator, so induction proves $F_{j+3}=2F_{j+2}+F_j$ for $j$ at least one. At $j=0$ the identity fails for four states with a predecessor. The kernel checks this boundary identity only for the eight top-row states, which suffice. Summing gives the recurrence for all heights. This is a direct derivation within this project, separate from the matrix argument in the parent directory.

**Audit.** `lake build` and direct Lean invocation passed. The four printed axiom lists contain only subsets of Lean's standard `propext`, `Classical.choice`, and `Quot.sound`. The closed checks use `decide +kernel`. No external table, generated proof oracle or numerical assumption is used. The formalization proves the stated recurrence, without settling historical priority.

## Width four

[WidthFour.lean](WidthFour.lean) proves the fourteen-lag identity in [OEIS A183305](https://oeis.org/A183305) starting at height sixteen. It moves negative coefficients to the left, so all arithmetic is on natural numbers. Run `lake env lean -j1 WidthFour.lean` after the build.

The shared [Strip.lean](Strip.lean) proves coverage and uniqueness of the enumeration, the connection with the completion counts, linear propagation of any proposed identity, and exact halving. Width four uses 16 Boolean rows and 17 choices of the preceding row including the absent one. The finite identity starts with one free row below the fixed row. The exact parity check covers the first 15 heights and then propagates by the same recurrence. The explicit theorem `WidthFour.A183305` and `WidthFour.twice` passed with only the same standard axioms as above.

## Width five

[WidthFive.lean](WidthFive.lean) proves the 29-lag recurrence in [OEIS A183306](https://oeis.org/A183306) from height 32 onward. The closed proof starts with Boolean quintuples and the local test in [WidthFiveModel.lean](WidthFiveModel.lean). Run `lake env lean -j1 WidthFive.lean` after `LEAN_NUM_THREADS=1 lake build`.

The straightforward calculation with all 1,056 states exceeded the working memory target. Instead [make_tables.py](make_tables.py) groups states first by whether the current row can be final, and then repeatedly by the multiset of successor groups. This produced 67 classes. The procedure need not be trusted. [Machine.lean](Machine.lean) proves that a class assignment preserves counts if each label is in range, terminal flags agree, and successor lists agree up to permutation including multiplicity. [WidthFiveData.lean](WidthFiveData.lean) checks these conditions for every choice of the optional upper row and current row, one upper row per lemma. No symmetry assumption enters the theorem.

The scalar recurrence starts at shift 2 in the zero-based tail index. The classwise identity starts at shift 5. The proof checks shifts 2, 3, and 4 separately and tests exact halving for heights 1 to 31 before induction. Theorems `WidthFive.A183306` and `WidthFive.twice` passed the Lean kernel with only `propext`, `Classical.choice`, and `Quot.sound`. To reproduce the untrusted class table, run `python3 make_tables.py 5` in this directory. The ordinary Lean build uses the checked-in source.
