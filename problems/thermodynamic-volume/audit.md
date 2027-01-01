# Audit of the mass–volume counterexamples

31 December 2026 · Open Conjectures Public · Internal review

## Which statement is under test?

[Mann, Pourhassan and Dehghani, arXiv:2609.14108v1](https://arxiv.org/abs/2609.14108v1), abstract and equations (35), (48)–(51). The left inequality of (48) bounds volume above at fixed ADM mass. The paragraph after (35) explicitly permits other matter if its work data stay fixed and the AdS mass has a smooth limit. The discussion after (50) extends the proposed ordering to singly rotating Myers–Perry solutions in all dimensions.

The authors already identify problems with the upper bound for black rings and for multiple spins in high dimensions. This preprint aims at two remaining claims, the general four-dimensional bound allowing matter and the one-spin vacuum assertion. Neither the ordinary Penrose inequality nor the lower bound on volume at fixed area fails in these examples. None of the results requires or refutes a proposed instability criterion for superentropic solutions.

## Contributions and dependencies

| Earlier work | What is used here |
| --- | --- |
| [Böhmer and Harko](https://arxiv.org/abs/0705.1756), §2, and [Maeda, Cardoso and Wang](https://arxiv.org/abs/2410.04175), §§II–III | Counterrotating geodesic matter, tangential pressure and the mass and orbit equations are established ideas. The manuscript gives the charged central solution and the response calculation explicitly. |
| [Pradhan et al.](https://arxiv.org/abs/2609.14755), equations (15)–(19) | The redshift weighting of a spherical mass variation and the need to specify orbital occupations are prior work. That paper treats regular bound actions. The present circular distribution is treated directly, including a variable cosmological term. |
| [Kastor, Ray and Traschen](https://arxiv.org/abs/0904.2765), equations (37)–(39), and [Guo et al.](https://arxiv.org/abs/2107.04467), equation (17) | Reference-volume subtraction and the radial formula in the presence of scalar hair predate this work. The new argument is the fixed-material derivative for a cluster and the associated estimates. |
| [Feng and Lü](https://arxiv.org/abs/1701.05204), equations (3.2)–(3.6) | Their proposed horizon expression motivates the test with a common normalized inner metric. The calculation limits an extension to the present matter model. It says nothing about the butterfly velocity of planar solutions. |
| [Dolan](https://arxiv.org/abs/1308.5403), equations (30)–(38) and (46) | The mass, temperature, angular momenta, rotational susceptibility and pressure derivative of rotating black holes are established. The six-dimensional example follows by substitution. The sharp extrema use a constrained optimization of this known expression. |
| [Entropy Bounds for Rotating AdS Black Holes](https://arxiv.org/abs/2307.03011) | The area comparison at specified mass, spins and volume differs from optimizing volume at fixed mass over the flat Myers–Perry family. |

The search covered the arXiv identifier, title and full-text phrases, the proposed mass–volume inequality, static matter and dark matter halos, horizon formulas, single-spin and ultraspinning black holes, and extrema at fixed mass. GitHub searches included “thermo-volumetric”, “2609.14108”, “thermodynamic volume” with “Einstein cluster” or “Myers-Perry”, and checks of the two Open Conjectures repositories. A [public reading note](https://github.com/Leopard-HX/Leopard-HX.github.io/blob/f25c68a9e66daff5554afbb97b7e8c0ccd65d634/notes/文章整理/逆向等周不等式/arXiv-2609.14108v1/备注-经典-彭罗斯与逆向等周不等式.md) summarizes the proposal. The reviewed material did not supply an earlier proof of the full cluster or sharp spin results. Simple consequences of existing formulas may have been observed elsewhere. These searches do not establish priority.

## Checks against possible failure modes

1. **Varying the wrong quantity.** At fixed areal density one can lose the exterior term. In the pressure family the rest mass assigned to each Lagrangian layer and its specific angular momentum are fixed. Circularity cancels the first-order displacement term. The electric potential, surface gravity, Smarr identity and reference subtraction give independent consistency checks.
2. **Existence of the family.** The implicit orbit derivative is bounded away from zero on each finite set of compact bands. The allowable pressure interval can shrink as the bands move out. The pressure derivative is taken first for each solution. No exchange of the distant-radius and zero-pressure limits is assumed.
3. **Nature of the matter.** The halo is stationary collisionless matter supported on circular orbits, with a measure in momentum. All edges taper smoothly. Timelike orbits and the energy conditions hold. The material is in mechanical equilibrium, with no assumption of a thermal gas in heat exchange with the horizon.
4. **Stability.** The Hessian includes the readjustment of the circular radii. Omitting that negative term changes the mixed pressure derivative. The signs prove local response inequalities for the fixed-charge, fixed-material ensemble. The paper proves stability for the radial motion of a test particle on each occupied orbit. It does not establish stability under general perturbations of the cluster, gravitational or otherwise.
5. **Identical observations.** The three constraints on redshift, rest mass and potential have scaled Jacobian determinant tending to the fourth power of the band mass divided by four. The point with a band at infinity is used only for continuation of those constraints. All examples are finite and asymptotically flat. Their material profiles may differ.
6. **Outer-radius bound.** The comparison moves only the radius in the differential equation for the running response. One can approach the extremum with smooth narrowing bands. No surface layer enters the proof.
7. **Vacuum domain.** Positive temperature selects the outer root. At fixed entropy the spin derivative includes the change of the horizon radius. The lower-end optimization treats vanishing reciprocal spin coordinates separately, including dimensions five and seven. In dimension nine the cubed ratio of the two endpoint candidates is 6859/6912.
8. **Finite checks.** The recorded run used SymPy 1.14.0, NumPy 2.3.5 and SciPy 1.17.0. A one-band pressure solve uses five evaluations including zero, with the four nonzero pressures all on the AdS side. The four-band solver uses separate polynomial quadrature and nonlinear equations. Agreement is numerical. The analytic proof supplies existence independently of the code.

Independent human refereeing, comprehensive priority confirmation and formal verification are outstanding.
