# Lean check of the triangle

`Triangle.lean` treats the weighted voter model on the complete graph with three vertices and update rates 1, 4 and 5 for the options 0, 1 and 2, each held by one vertex at the start.

| Lean name | Statement |
|---|---|
| `gen` | The generator of the process, written as the six ordered pairs of an updating vertex and the neighbor it copies, each neighbor with probability one half |
| `IsErrorProbability h` | The first-step equations `gen h = 0` with value 0 at consensus on option 0 and value 1 at consensus on options 1 and 2 |
| `exists_solution` | The equations have a solution |
| `error_eq` | Every solution equals 47/217 at the configuration (0, 1, 2) |
| `bound_eq` | The bound of Conjecture 1 for N = 3, N₁ = N₂ = 1 and second rate 4, written with real exponents, equals 1/9 |
| `conjecture_fails` | The bound is strictly smaller than every solution at (0, 1, 2) |

That the probability of an erroneous consensus satisfies the first-step equations is the usual conditioning on the first jump, and is not part of the Lean file. The general theorem of the paper on complete graphs is proved in the paper only.

With Elan installed, run `lake exe cache get` and `lake build` here. To reuse a prebuilt dependency tree run `./verify.sh /path/to/.lake/packages`. The transcript is [check.txt](check.txt). The theorems depend on `propext`, `Classical.choice` and `Quot.sound` only.
