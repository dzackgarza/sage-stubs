# Tasks: Sets, enumeration and elementary algebraic categories

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 001 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Set and construction categories: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/cartesian_product.py`
  - `categories/enumerated_sets.py`
  - `categories/facade_sets.py`
  - `categories/finite_enumerated_sets.py`
  - `categories/finite_sets.py`
  - `categories/infinite_enumerated_sets.py`
  - `categories/isomorphic_objects.py`
  - `sage-stubs/categories/pointed_sets.pyi` — historical exemption; validate existing exported stub (`categories/pointed_sets.py`)
  - `categories/quotients.py`
  - `categories/realizations.py`
  - `categories/sets_cat.py`
  - `categories/sets_with_grading.py`
  - `categories/sets_with_partial_maps.py`
  - `categories/signed_tensor.py`
  - `categories/subobjects.py`
  - `categories/subquotients.py`
  - `categories/tensor.py`
  - `categories/with_realizations.py`

- [ ] T002 [US1] Complete Set and family implementations: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sets/cartesian_product.py`
  - `sets/condition_set.py`
  - `sets/disjoint_set.pyx`
  - `sets/disjoint_union_enumerated_sets.py`
  - `sets/family.pyx` — 573ead7 changed `sage-stubs/sets/family.pyi`. Re-derive widened signatures from the pinned source.
  - `sets/finite_enumerated_set.py`
  - `sage-stubs/sets/finite_set.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `sets/finite_set_map_cy.pyx`
  - `sets/finite_set_maps.py`
  - `sets/image_set.py`
  - `sets/pythonclass.pyx`
  - `sets/recursively_enumerated_set.pyx` — 573ead7 changed `sage-stubs/sets/recursively_enumerated_set.pyi`. Re-derive widened signatures from the pinned source.
  - `sets/set.py`
  - `sets/set_from_iterator.py`
  - `sets/totally_ordered_finite_set.py`

- [ ] T003 [US1] Complete Magma, additive and multiplicative category lattice: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/additive_groups.py`
  - `categories/additive_magmas.py`
  - `categories/additive_monoids.py`
  - `categories/additive_semigroups.py`
  - `sage-stubs/categories/aperiodic_semigroups.pyi` — historical exemption; validate existing exported stub (`categories/aperiodic_semigroups.py`)
  - `categories/commutative_additive_groups.py`
  - `categories/commutative_additive_monoids.py`
  - `categories/commutative_additive_semigroups.py`
  - `categories/distributive_magmas_and_additive_magmas.py`
  - `categories/finite_groups.py`
  - `categories/finite_monoids.py`
  - `categories/finite_permutation_groups.py`
  - `categories/finite_semigroups.py`
  - `categories/finitely_generated_magmas.py`
  - `categories/finitely_generated_semigroups.py`
  - `sage-stubs/categories/g_sets.pyi` — historical exemption; validate existing exported stub (`categories/g_sets.py`)
  - `sage-stubs/categories/groupoid.pyi` — historical exemption; validate existing exported stub (`categories/groupoid.py`)
  - `categories/groups.py`
  - `sage-stubs/categories/h_trivial_semigroups.pyi` — historical exemption; validate existing exported stub (`categories/h_trivial_semigroups.py`)
  - `sage-stubs/categories/j_trivial_semigroups.pyi` — historical exemption; validate existing exported stub (`categories/j_trivial_semigroups.py`)
  - `sage-stubs/categories/l_trivial_semigroups.pyi` — historical exemption; validate existing exported stub (`categories/l_trivial_semigroups.py`)
  - `categories/magmas.py`
  - `categories/magmas_and_additive_magmas.py`
  - `categories/monoids.py`
  - `sage-stubs/categories/partially_ordered_monoids.pyi` — historical exemption; validate existing exported stub (`categories/partially_ordered_monoids.py`)
  - `sage-stubs/categories/permutation_groups.pyi` — historical exemption; validate existing exported stub (`categories/permutation_groups.py`)
  - `sage-stubs/categories/r_trivial_semigroups.pyi` — historical exemption; validate existing exported stub (`categories/r_trivial_semigroups.py`)
  - `categories/semigroups.py`

- [ ] T004 [US1] Complete Basic concrete monoids and set re-exports: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `monoids/automatic_semigroup.py`
  - `monoids/free_abelian_monoid.py`
  - `monoids/free_abelian_monoid_element.pyx`
  - `monoids/free_monoid.py`
  - `monoids/free_monoid_element.py` — 573ead7 changed `sage-stubs/monoids/free_monoid_element.pyi`. Re-derive widened signatures from the pinned source.
  - `monoids/indexed_free_monoid.py`
  - `monoids/monoid.py`
  - `monoids/string_monoid.py`
  - `monoids/string_monoid_element.py`
  - `monoids/string_ops.py`
  - `monoids/trace_monoid.py`
  - `sage-stubs/sets/all.pyi` — excluded/re-export source; validate runtime export (`sets/all.py`)

## Phase 2: Feature acceptance

- [ ] T005 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Assert inferred element types for iterators, indexed families, Cartesian products, finite maps and category multiplication/addition; use distinct Python and Sage element types and non-enumerable parents. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
