# Tasks: Root systems, Weyl and Coxeter groups

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 019, 017, 015 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Root-system subtree (1/5: categories/affine_weyl_groups … categories/weyl_groups): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/affine_weyl_groups.py`
  - `categories/complex_reflection_groups.py`
  - `sage-stubs/categories/complex_reflection_or_generalized_coxeter_groups.pyi` — historical exemption; validate existing exported stub (`categories/complex_reflection_or_generalized_coxeter_groups.py`)
  - `sage-stubs/categories/coxeter_group_algebras.pyi` — historical exemption; validate existing exported stub (`categories/coxeter_group_algebras.py`)
  - `categories/coxeter_groups.py`
  - `sage-stubs/categories/finite_complex_reflection_groups.pyi` — historical exemption; validate existing exported stub (`categories/finite_complex_reflection_groups.py`)
  - `categories/finite_coxeter_groups.py`
  - `categories/finite_weyl_groups.py`
  - `categories/generalized_coxeter_groups.py`
  - `sage-stubs/categories/shephard_groups.pyi` — historical exemption; validate existing exported stub (`categories/shephard_groups.py`)
  - `categories/weyl_groups.py`

- [ ] T002 [US1] Complete Root-system subtree (2/5: combinat/root_system/ambient_space … combinat/root_system/root_space): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/root_system/ambient_space.py` — 573ead7 changed `sage-stubs/combinat/root_system/ambient_space.pyi`. Re-derive widened signatures from the pinned source.
  - `combinat/root_system/associahedron.py`
  - `combinat/root_system/braid_move_calculator.py`
  - `combinat/root_system/braid_orbit.pyx`
  - `combinat/root_system/branching_rules.py`
  - `combinat/root_system/cartan_matrix.py`
  - `combinat/root_system/cartan_type.py`
  - `combinat/root_system/coxeter_group.py`
  - `combinat/root_system/coxeter_matrix.py`
  - `combinat/root_system/coxeter_type.py`
  - `combinat/root_system/dynkin_diagram.py`
  - `combinat/root_system/extended_affine_weyl_group.py`
  - `combinat/root_system/fundamental_group.py`
  - `combinat/root_system/hecke_algebra_representation.py`
  - `combinat/root_system/integrable_representations.py`
  - `combinat/root_system/non_symmetric_macdonald_polynomials.py`
  - `combinat/root_system/pieri_factors.py`
  - `combinat/root_system/plot.py`
  - `combinat/root_system/reflection_group_c.pyx`
  - `combinat/root_system/reflection_group_complex.py`
  - `combinat/root_system/reflection_group_element.pyx`
  - `combinat/root_system/reflection_group_real.py`
  - `combinat/root_system/root_lattice_realization_algebras.py`
  - `combinat/root_system/root_lattice_realizations.py`
  - `combinat/root_system/root_space.py`

- [ ] T003 [US1] Complete Root-system subtree (3/5: combinat/root_system/root_system … combinat/root_system/type_reducible): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/root_system/root_system.py`
  - `combinat/root_system/type_A.py`
  - `combinat/root_system/type_A_affine.py`
  - `combinat/root_system/type_A_infinity.py`
  - `combinat/root_system/type_B.py`
  - `combinat/root_system/type_BC_affine.py`
  - `combinat/root_system/type_B_affine.py`
  - `combinat/root_system/type_C.py`
  - `combinat/root_system/type_C_affine.py`
  - `combinat/root_system/type_D.py`
  - `combinat/root_system/type_D_affine.py`
  - `combinat/root_system/type_E.py`
  - `combinat/root_system/type_E_affine.py`
  - `combinat/root_system/type_F.py`
  - `combinat/root_system/type_F_affine.py`
  - `combinat/root_system/type_G.py`
  - `combinat/root_system/type_G_affine.py`
  - `combinat/root_system/type_H.py`
  - `combinat/root_system/type_I.py`
  - `combinat/root_system/type_Q.py`
  - `combinat/root_system/type_affine.py`
  - `combinat/root_system/type_dual.py`
  - `combinat/root_system/type_folded.py`
  - `combinat/root_system/type_marked.py`
  - `combinat/root_system/type_reducible.py`

- [ ] T004 [US1] Complete Root-system subtree (4/5: combinat/root_system/type_relabel … combinat/root_system/weyl_group): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/root_system/type_relabel.py`
  - `combinat/root_system/type_super_A.py`
  - `combinat/root_system/weight_lattice_realizations.py`
  - `combinat/root_system/weight_space.py`
  - `combinat/root_system/weyl_characters.py`
  - `combinat/root_system/weyl_group.py`

- [ ] T005 [US1] Complete Root-system subtree (5/5: monoids/hecke_monoid … monoids/hecke_monoid): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `monoids/hecke_monoid.py`

## Phase 2: Feature acceptance

- [ ] T006 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test Cartan types, root lattices and weight spaces, simple reflections, Weyl group actions, affine realizations and Coxeter algebra categories. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
