# Tasks: Number fields, orders, ideals and algebraic numbers

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 003, 010, 009, 004 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Number-field and order subtree (1/4: categories/number_fields … categories/number_fields): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/number_fields.py`

- [ ] T002 [US1] Complete Number-field and order subtree (2/4: rings/qqbar … rings/universal_cyclotomic_field): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/qqbar.py`
  - `rings/qqbar_decorators.py`
  - `rings/universal_cyclotomic_field.py`

- [ ] T003 [US1] Complete Number-field and order subtree (3/4: rings/number_field/S_unit_solver … rings/number_field/totallyreal_phc): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/number_field/S_unit_solver.py`
  - `rings/number_field/bdd_height.py`
  - `rings/number_field/class_group.py`
  - `rings/number_field/galois_group.py`
  - `rings/number_field/homset.py`
  - `rings/number_field/maps.py`
  - `rings/number_field/morphism.py`
  - `rings/number_field/number_field.py` — 573ead7 changed `sage-stubs/rings/number_field/number_field.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/number_field/number_field_base.pyx`
  - `rings/number_field/number_field_element.pyx`
  - `rings/number_field/number_field_element_base.pyx`
  - `rings/number_field/number_field_element_quadratic.pyx`
  - `rings/number_field/number_field_ideal.py` — 573ead7 changed `sage-stubs/rings/number_field/number_field_ideal.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/number_field/number_field_ideal_rel.py`
  - `rings/number_field/number_field_morphisms.pyx`
  - `rings/number_field/number_field_rel.py` — 573ead7 changed `sage-stubs/rings/number_field/number_field_rel.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/number_field/order.py` — 573ead7 changed `sage-stubs/rings/number_field/order.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/number_field/order_ideal.py`
  - `rings/number_field/selmer_group.py`
  - `rings/number_field/small_primes_of_degree_one.py`
  - `rings/number_field/splitting_field.py`
  - `rings/number_field/structure.py`
  - `rings/number_field/totallyreal.pyx`
  - `rings/number_field/totallyreal_data.pyx`
  - `rings/number_field/totallyreal_phc.py`

- [ ] T004 [US1] Complete Number-field and order subtree (4/4: rings/number_field/totallyreal_rel … rings/number_field/unit_group): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/number_field/totallyreal_rel.py`
  - `rings/number_field/unit_group.py`

## Phase 2: Feature acceptance

- [ ] T005 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test absolute and relative extensions, ideal norm and generators, embeddings, order membership and QQbar conversions. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
