# Tasks: Modular forms, abelian varieties and arithmetic analytic constructions

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 032, 030, 013, 014 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Classical and generalized forms (1/6: modular/dims … modular/etaproducts): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modular/dims.py`
  - `modular/etaproducts.py`

- [ ] T002 [US1] Complete Classical and generalized forms (2/6: modular/drinfeld_modform/congroup_gamma0 … modular/drinfeld_modform/tutorial): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modular/drinfeld_modform/congroup_gamma0.py`
  - `modular/drinfeld_modform/element.py`
  - `modular/drinfeld_modform/ring.py`
  - `modular/drinfeld_modform/tutorial.py`

- [ ] T003 [US1] Complete Classical and generalized forms (3/6: modular/modform/ambient … modular/modform/vm_basis): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modular/modform/ambient.py`
  - `modular/modform/ambient_R.py`
  - `modular/modform/ambient_eps.py`
  - `modular/modform/ambient_g0.py`
  - `modular/modform/ambient_g1.py`
  - `modular/modform/constructor.py`
  - `modular/modform/cuspidal_submodule.py`
  - `modular/modform/defaults.py`
  - `modular/modform/eis_series.py`
  - `modular/modform/eis_series_cython.pyx`
  - `modular/modform/eisenstein_submodule.py`
  - `modular/modform/element.py`
  - `modular/modform/half_integral.py`
  - `modular/modform/hecke_operator_on_qexp.py`
  - `modular/modform/j_invariant.py`
  - `modular/modform/l_series_gross_zagier.py`
  - `modular/modform/l_series_gross_zagier_coeffs.pyx`
  - `modular/modform/notes.py`
  - `modular/modform/numerical.py`
  - `modular/modform/periods.py`
  - `modular/modform/ring.py`
  - `modular/modform/space.py`
  - `modular/modform/submodule.py`
  - `modular/modform/theta.py`
  - `modular/modform/vm_basis.py`

- [ ] T004 [US1] Complete Classical and generalized forms (4/6: modular/modform/weight1 … modular/modform/weight1): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modular/modform/weight1.py`

- [ ] T005 [US1] Complete Classical and generalized forms (5/6: modular/modform_hecketriangle/abstract_ring … modular/modform_hecketriangle/subspace): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modular/modform_hecketriangle/abstract_ring.py`
  - `modular/modform_hecketriangle/abstract_space.py`
  - `modular/modform_hecketriangle/analytic_type.py`
  - `modular/modform_hecketriangle/constructor.py`
  - `modular/modform_hecketriangle/element.py`
  - `modular/modform_hecketriangle/functors.py`
  - `modular/modform_hecketriangle/graded_ring.py`
  - `modular/modform_hecketriangle/graded_ring_element.py`
  - `modular/modform_hecketriangle/hecke_triangle_group_element.py`
  - `modular/modform_hecketriangle/hecke_triangle_groups.py`
  - `modular/modform_hecketriangle/readme.py`
  - `modular/modform_hecketriangle/series_constructor.py`
  - `modular/modform_hecketriangle/space.py`
  - `modular/modform_hecketriangle/subspace.py`

- [ ] T006 [US1] Complete Classical and generalized forms (6/6: modular/quasimodform/element … modular/quasimodform/ring): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modular/quasimodform/element.py`
  - `modular/quasimodform/ring.py`

- [ ] T007 [US1] Complete Abelian varieties and other modular arithmetic (1/9: categories/modular_abelian_varieties … categories/modular_abelian_varieties): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/modular_abelian_varieties.py`

- [ ] T008 [US1] Complete Abelian varieties and other modular arithmetic (2/9: modular/buzzard … modular/multiple_zeta_F_algebra): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modular/buzzard.py`
  - `modular/hypergeometric_misc.pyx`
  - `modular/hypergeometric_motive.py`
  - `modular/multiple_zeta.py`
  - `modular/multiple_zeta_F_algebra.py`

- [ ] T009 [US1] Complete Abelian varieties and other modular arithmetic (3/9: modular/abvar/abvar … modular/abvar/torsion_subgroup): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modular/abvar/abvar.py`
  - `modular/abvar/abvar_ambient_jacobian.py`
  - `modular/abvar/abvar_newform.py`
  - `modular/abvar/constructor.py`
  - `modular/abvar/cuspidal_subgroup.py`
  - `modular/abvar/finite_subgroup.py`
  - `modular/abvar/homology.py`
  - `modular/abvar/homspace.py`
  - `modular/abvar/lseries.py`
  - `modular/abvar/morphism.py`
  - `modular/abvar/torsion_point.py`
  - `modular/abvar/torsion_subgroup.py`

- [ ] T010 [US1] Complete Abelian varieties and other modular arithmetic (4/9: modular/btquotients/btquotient … modular/btquotients/pautomorphicform): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modular/btquotients/btquotient.py`
  - `modular/btquotients/pautomorphicform.py`

- [ ] T011 [US1] Complete Abelian varieties and other modular arithmetic (5/9: modular/local_comp/liftings … modular/local_comp/type_space): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modular/local_comp/liftings.py`
  - `modular/local_comp/local_comp.py`
  - `modular/local_comp/smoothchar.py`
  - `modular/local_comp/type_space.py`

- [ ] T012 [US1] Complete Abelian varieties and other modular arithmetic (6/9: modular/overconvergent/genus0 … modular/overconvergent/weightspace): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modular/overconvergent/genus0.py`
  - `modular/overconvergent/hecke_series.py`
  - `modular/overconvergent/weightspace.py`

- [ ] T013 [US1] Complete Abelian varieties and other modular arithmetic (7/9: modular/pollack_stevens/dist … modular/pollack_stevens/space): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modular/pollack_stevens/dist.pyx`
  - `modular/pollack_stevens/distributions.py`
  - `modular/pollack_stevens/fund_domain.py`
  - `modular/pollack_stevens/manin_map.py`
  - `modular/pollack_stevens/modsym.py`
  - `modular/pollack_stevens/padic_lseries.py`
  - `modular/pollack_stevens/sigma0.py`
  - `modular/pollack_stevens/space.py`

- [ ] T014 [US1] Complete Abelian varieties and other modular arithmetic (8/9: modular/quatalg/brandt … modular/quatalg/brandt): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modular/quatalg/brandt.py`

- [ ] T015 [US1] Complete Abelian varieties and other modular arithmetic (9/9: modular/ssmod/ssmod … modular/ssmod/ssmod): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modular/ssmod/ssmod.py`

## Phase 2: Feature acceptance

- [ ] T016 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test form and modular-symbol compatibility, q-expansion, eigenforms, abelian variety maps and overconvergent coefficient families. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
