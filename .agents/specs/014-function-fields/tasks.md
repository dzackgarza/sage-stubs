# Tasks: Function fields and Drinfeld modules

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 011, 012, 010 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Function-field subtree (1/5: categories/anderson_motives … categories/function_fields): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/anderson_motives.py` — missing stub at baseline
  - `categories/drinfeld_modules.py`
  - `categories/function_fields.py`

- [ ] T002 [US1] Complete Function-field subtree (2/5: rings/fraction_field_FpT … rings/fraction_field_FpT): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/fraction_field_FpT.pyx`

- [ ] T003 [US1] Complete Function-field subtree (3/5: rings/function_field/constructor … rings/function_field/order_basis): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/function_field/constructor.py`
  - `rings/function_field/derivations.py`
  - `rings/function_field/derivations_polymod.py`
  - `rings/function_field/derivations_rational.py`
  - `rings/function_field/differential.py`
  - `rings/function_field/divisor.py`
  - `rings/function_field/element.pyx`
  - `rings/function_field/element_polymod.pyx`
  - `rings/function_field/element_rational.pyx`
  - `rings/function_field/extensions.py`
  - `rings/function_field/function_field.py`
  - `rings/function_field/function_field_polymod.py`
  - `rings/function_field/function_field_rational.py`
  - `rings/function_field/hermite_form_polynomial.pyx`
  - `rings/function_field/ideal.py`
  - `rings/function_field/ideal_polymod.py` — 573ead7 changed `sage-stubs/rings/function_field/ideal_polymod.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/function_field/ideal_rational.py`
  - `rings/function_field/jacobian_base.py`
  - `rings/function_field/jacobian_hess.py`
  - `rings/function_field/jacobian_khuri_makdisi.py`
  - `rings/function_field/jacobian_unique_hess.py`
  - `rings/function_field/khuri_makdisi.pyx`
  - `rings/function_field/maps.py`
  - `rings/function_field/order.py`
  - `rings/function_field/order_basis.py`

- [ ] T004 [US1] Complete Function-field subtree (4/5: rings/function_field/order_polymod … rings/function_field/valuation_ring): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/function_field/order_polymod.py`
  - `rings/function_field/order_rational.py`
  - `rings/function_field/place.py`
  - `rings/function_field/place_polymod.py`
  - `rings/function_field/place_rational.py`
  - `rings/function_field/riemann_roch.pyx`
  - `rings/function_field/valuation.py`
  - `rings/function_field/valuation_ring.py`

- [ ] T005 [US1] Complete Function-field subtree (5/5: rings/function_field/drinfeld_modules/action … rings/function_field/drinfeld_modules/morphism): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/function_field/drinfeld_modules/action.py`
  - `rings/function_field/drinfeld_modules/anderson_motive.py` — missing stub at baseline
  - `rings/function_field/drinfeld_modules/carlitz_module.py`
  - `sage-stubs/rings/function_field/drinfeld_modules/charzero_drinfeld_module.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `rings/function_field/drinfeld_modules/drinfeld_module.py`
  - `rings/function_field/drinfeld_modules/drinfeld_module_charzero.py` — missing stub at baseline
  - `rings/function_field/drinfeld_modules/drinfeld_module_finite.py` — missing stub at baseline
  - `sage-stubs/rings/function_field/drinfeld_modules/finite_drinfeld_module.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `rings/function_field/drinfeld_modules/homset.py`
  - `rings/function_field/drinfeld_modules/morphism.py`

- [ ] T006 [US1] Complete Other ring constructions: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/rings/all.pyi` — excluded/re-export source; validate runtime export (`rings/all.py`)
  - `sage-stubs/rings/commutative_ring.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `sage-stubs/rings/commutative_ring_element.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `sage-stubs/rings/convert/all.pyi` — excluded/re-export source; validate runtime export (`rings/convert/all.py`)
  - `rings/convert/mpfi.pyx`
  - `sage-stubs/rings/integer_fake.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `sage-stubs/rings/invariants/all.pyi` — excluded/re-export source; validate runtime export (`rings/invariants/all.py`)
  - `rings/invariants/invariant_theory.py`
  - `rings/invariants/reconstruction.py`
  - `sage-stubs/rings/khuri_makdisi.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `sage-stubs/rings/ring_element.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `rings/sum_of_squares.pyx`

## Phase 2: Feature acceptance

- [ ] T007 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test extension/base-field relations, place/residue maps, divisor arithmetic and Drinfeld morphism endpoints. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
