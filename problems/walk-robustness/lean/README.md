# CoverTransfer

Cover comparison from ordered hitting times and the factor-two commute bound for reversible chains, from finite Bellman equations.

The file gives an alternative deterministic proof of the two comparison bounds in Section 2. `Reference` contains a finite stochastic matrix, a positive stationary probability vector and the first-step equations for the cost of visiting each subset. Hitting times are the singleton costs. `Policy` permits a selected row depending on both state and remaining set, with common single-target supersolutions and a terminal cost.

- `Kernel.compare` proves the comparison principle using a strict barrier constructed from a hitting supersolution.
- `Reference.diminishing`, `decreasing` and `shift` prove the marginal, weight and harmonic identities from these data.
- `Policy.transfer` handles a potential difference and terminal cost. `Reference.compare_covers` gives the ordered-pair comparison for every starting state and subset.
- `Reference.skew` derives the potential identity from detailed balance. `Reference.commute` includes a return-cost allowance. `Reference.reversible_covers` gives the ordinary cover bound $2LC$ from commute domination by $L$ and a uniform reference cover bound $C$.

Establishing the first-step equations for stochastic processes, interpreting arbitrary history-dependent policies, sharpness and the four graph-family estimates are outside this proof.

## Reproducing the check

With Lean 4.33.1 installed, run the following in this directory. Mathlib is pinned to commit `0df444a360eaa60ab8c11dca51a86af692955474`.

```sh
lake exe cache get
lake env lean -DwarningAsError=true CoverTransfer.lean
```

The source ends with axiom reports. The recorded checks used only `propext`, `Classical.choice` and `Quot.sound`. OpenAI Codex developed the formalization.
