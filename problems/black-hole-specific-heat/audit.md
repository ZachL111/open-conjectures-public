# Sources and proof audit

31 December 2026 · Open Conjectures Public

## Target

[Lu and Lü, Phys. Rev. D 112, 084030 (2025)](https://doi.org/10.1103/3hqz-45z5), [preprint](https://arxiv.org/abs/2507.17812), equations (2)–(4) and sections 2.1–2.2. At fixed conserved charges the temperature slope U is conjectured to be at least −T/(2S) and at most 1/(4√π S^(3/2)) in the static spherical setting. Their general formula (8) includes a derivative with respect to mass. The special proof assumes extra structure on the lapse and mass dependence.

[Lu, Lü and Yang (2026)](https://arxiv.org/abs/2610.35264), equations (1.7) and (2.3), end of section 2.1. The proposed refinement lowers the upper limit by 3T/(2S). Their subsequent use of an endpoint to deduce global inequalities imposes an additional assumption. Our result concerns local slopes wherever mass and charge or entropy and charge are valid coordinates on the chosen family.

## Closest prior work

| Source | What it supplies |
| --- | --- |
| [Herdeiro et al.](https://arxiv.org/abs/1806.05190) | Charged scalarization and the zero-mode setting. |
| [Blázquez-Salcedo et al.](https://arxiv.org/abs/2002.00963) | Exterior equations (2.4)–(2.5), first law (2.14), hot and cold branches and radial perturbations. |
| [Belkhadria and Pombo](https://arxiv.org/abs/2311.15850) | Mixed scalarization with competing terms. |
| [Yang](https://arxiv.org/abs/2611.16564) | The source expansion, equations (11)–(18), common mass and charge at coexistence in (24), and the static radial derivative in (27)–(28). At coexistence the intermediate equilibrium has smaller entropy than RN. The selected solutions in Theorem 2 all have greater entropy than RN. |
| [Santos, Herdeiro and Radu](https://arxiv.org/abs/2207.10089) | Section 2.2 and Figure 2 give numerical examples with negative heat capacity near scalarization. The sign alone does not determine a violation. |
| [Fu et al.](https://arxiv.org/abs/2612.07079) | Equations (5.16)–(5.18) give a finite jump in the inverse heat capacity at a nondegenerate RN bifurcation. Here we prove two-sided divergence at a regular turn with nonzero scalar field. |
| [He and Liu](https://arxiv.org/abs/2611.39491) | Theorem 3.15, equation (3.65), gives the triangular coefficient law for the charge-to-mass ratio. The preprint rederives the corresponding local law for squared charge divided by squared radius. This tuning principle is prior work. |
| [Sun et al.](https://arxiv.org/abs/2609.30240) | Appendix A, equations (A1)–(A4), gives the exterior susceptibility definitions and numerical hierarchy. The preprint addresses the ordinary Maxwell case subject to its stated analytic hypotheses. |

Searches covered the paper titles and identifiers, citations visible through public search, arXiv text, web-indexed GitHub results and the two Open Conjectures indexes. Other search terms included fixed-charge specific heat bounds, scalarized branches, hot and cold black holes, entropy counterexamples, tricriticality, multiple solutions at common mass and charge, and exterior onset exponents. No earlier explicit resolution of these general heat bounds emerged in the material located. Indexing gaps and recent manuscripts leave priority open. The project makes no claim to have introduced scalarization, multiple branches, or the general technique of higher-order tuning.

Two related GitHub results were checked separately. [Charged horizons with identical response](https://github.com/andrew-scorchsoft/physics/tree/main/papers/gravity/gravity-22) concerns planar horizons at fixed scaled energy density, charge and chemical potential. [Rotating black hole response](https://github.com/WSGMReallyAi/lean-small-problems/blob/main/notes/rotating-heat.md) concerns the rotating extension. The present result concerns static, asymptotically flat, spherical black holes at fixed electric flux.

## Derivation and adversarial checks

1. **Scope.** A zero of the specific heat is a possible obstruction to the slope inequality. An arbitrary equation of state or a plotted turning point alone would not exhibit a gravitational solution. We instead solve the coupled equations near a regular nonextremal Reissner–Nordström horizon.
2. **Boundary conditions.** The compact radial coordinate increases from 0 at the horizon to 1 at infinity. Dividing numerator and denominator of the horizon integral by the coordinate removes the apparent singularity. A uniform analytic contraction and ordinary continuation keep the exterior lapse positive. Time is normalized at infinity.
3. **Conserved quantities.** The scalar value at infinity stays zero and the Maxwell flux stays fixed. The scalar tail can vary. A direct variation of the mass equation gives the first law with no scalar work term. Varying a coupling along the thermodynamic derivative would invalidate the argument. Every such derivative is taken after choosing all couplings.
4. **Two signs.** The boundary term in the Green identity is minus the mode derivative at infinity times the perturbed source. The divided source has strictly negative k derivative. The redshift contribution is included in the temperature derivative. The virial calculation reduces the latter, in dimensionless units at fixed k, to twice the integral of x times the squared mode derivative.
5. **Uniformity.** Control of a Taylor polynomial at one choice of the theory would be insufficient for moving roots. Here the coupling vectors converge and the analytic remainder is uniform with two rescaled derivatives. The nonzero slopes and the violations occur on punctured arcs. At the turn itself the entropy coordinate fails.
6. **Equal mass.** Solving at equal radius gives equal entropy but need not give equal mass. The proof instead expands mass using the first law, locates the simple roots at one exact target mass and compares entropy via the integrated temperature difference. On the interval up to 1 the positive contribution to the integral is at least 1/(n+1). The possible loss beyond 1 is at most 4^(−n−1).
7. **Radial test.** The fixed-radius scalar derivative varies the source and serves as an auxiliary zero-energy solution. It need not be a physical normalizable mode. Its sign at infinity detects a zero. The index calculation uses a weighted integration by parts and a cutoff at the horizon. It covers only spherical linear modes.
8. **Numerical checks.** Two discretizations agree on the opposite violations. Shooting uses complex-step derivatives and a separate centered secant. Collocation changes the prescribed mass directly. Naive free-mass-constraint initialization led both starting guesses to the same solution. The final boundary-value code first solves at each prescribed horizon amplitude and then releases that constraint at common mass. The two final solutions satisfy the same boundary data. No interval enclosure is claimed.

The proof, additional assertions and physical conventions received separate internal AI checks. Sign checks were repeated with both orientations of the compact radial variable. The code was run with NumPy 2.3.5 and SciPy 1.17.0. The full claim has neither formal verification nor independent human referee review.
