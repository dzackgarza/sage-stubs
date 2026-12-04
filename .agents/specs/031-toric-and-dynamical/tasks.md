# Tasks: Toric schemes, Berkovich geometry and dynamics

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 029, 028, 012 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Toric and analytic schemes: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `schemes/berkovich/berkovich_cp_element.py`
  - `schemes/berkovich/berkovich_space.py`
  - `schemes/toric/chow_group.py`
  - `schemes/toric/divisor.py`
  - `schemes/toric/divisor_class.pyx`
  - `schemes/toric/fano_variety.py`
  - `schemes/toric/homset.py`
  - `schemes/toric/ideal.py`
  - `schemes/toric/library.py`
  - `schemes/toric/morphism.py`
  - `schemes/toric/points.py`
  - `schemes/toric/sheaf/constructor.py`
  - `schemes/toric/sheaf/klyachko.py`
  - `schemes/toric/toric_subscheme.py`
  - `schemes/toric/variety.py`
  - `schemes/toric/weierstrass.py`
  - `schemes/toric/weierstrass_covering.py`
  - `schemes/toric/weierstrass_higher.py`

- [ ] T002 [US1] Complete Dynamical systems: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `dynamics/arithmetic_dynamics/affine_ds.py`
  - `dynamics/arithmetic_dynamics/berkovich_ds.py`
  - `dynamics/arithmetic_dynamics/dynamical_semigroup.py`
  - `dynamics/arithmetic_dynamics/endPN_automorphism_group.py`
  - `dynamics/arithmetic_dynamics/endPN_minimal_model.py`
  - `dynamics/arithmetic_dynamics/generic_ds.py`
  - `dynamics/arithmetic_dynamics/product_projective_ds.py`
  - `dynamics/arithmetic_dynamics/projective_ds.py`
  - `dynamics/arithmetic_dynamics/projective_ds_helper.pyx`
  - `dynamics/arithmetic_dynamics/wehlerK3.py`
  - `dynamics/cellular_automata/catalog.py`
  - `dynamics/cellular_automata/elementary.py`
  - `dynamics/cellular_automata/glca.py`
  - `dynamics/cellular_automata/solitons.py`
  - `dynamics/complex_dynamics/mandel_julia.py`
  - `dynamics/complex_dynamics/mandel_julia_helper.pyx`
  - `dynamics/finite_dynamical_system.py`
  - `dynamics/finite_dynamical_system_catalog.py`

## Phase 2: Feature acceptance

- [ ] T003 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Check toric morphisms and divisor data, Berkovich parent and points, affine/projective iteration and base changes. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
