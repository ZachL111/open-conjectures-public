# EdgeCancellation

Alternation and vanishing of signed path weights from the four- and five-label card equations.

The file takes integer weights on ordered labels. `PathData.alternating` proves all adjacent sign changes from reversal and the two deletion equations. `FiveData.vanishing` and `FiveData.exterior_zero` give the five-label cancellations. The shorter argument adds the two equations obtained by interchanging the first two labels, then uses all three pairs of available labels.

The graph-theoretic derivation of the card equations, construction of compatible changes of the minimum-degree class and global reconstruction are outside the formalization.

## Reproducing the check

With Lean 4.33.1 installed, run the following in this directory. This project uses only the Lean distribution.

```sh
lean -DwarningAsError=true EdgeCancellation.lean
```

The source ends with axiom reports. The recorded checks used only `propext`, `Classical.choice` and `Quot.sound`. OpenAI Codex developed the formalization.
