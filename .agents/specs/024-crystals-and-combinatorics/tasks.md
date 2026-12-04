# Tasks: Crystals and rigged configurations

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 020, 019, 021 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Crystal categories and implementations (1/4: categories/classical_crystals … categories/supercrystals): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/classical_crystals.py`
  - `categories/crystals.py`
  - `categories/finite_crystals.py`
  - `categories/highest_weight_crystals.py`
  - `sage-stubs/categories/loop_crystals.pyi` — historical exemption; validate existing exported stub (`categories/loop_crystals.py`)
  - `categories/regular_crystals.py`
  - `sage-stubs/categories/regular_supercrystals.pyi` — historical exemption; validate existing exported stub (`categories/regular_supercrystals.py`)
  - `categories/supercrystals.py`

- [ ] T002 [US1] Complete Crystal categories and implementations (2/4: combinat/crystals/affine … combinat/crystals/multisegments): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/crystals/affine.py`
  - `combinat/crystals/affine_factorization.py`
  - `combinat/crystals/affinization.py`
  - `combinat/crystals/alcove_path.py`
  - `combinat/crystals/bkk_crystals.py`
  - `combinat/crystals/catalog.py`
  - `combinat/crystals/catalog_elementary_crystals.py`
  - `combinat/crystals/catalog_infinity_crystals.py`
  - `combinat/crystals/catalog_kirillov_reshetikhin.py`
  - `combinat/crystals/crystals.py`
  - `combinat/crystals/direct_sum.py`
  - `combinat/crystals/elementary_crystals.py`
  - `combinat/crystals/fast_crystals.py`
  - `combinat/crystals/fully_commutative_stable_grothendieck.py`
  - `combinat/crystals/generalized_young_walls.py`
  - `combinat/crystals/highest_weight_crystals.py`
  - `combinat/crystals/induced_structure.py`
  - `combinat/crystals/infinity_crystals.py`
  - `combinat/crystals/kac_modules.py`
  - `combinat/crystals/kirillov_reshetikhin.py`
  - `combinat/crystals/kyoto_path_model.py`
  - `combinat/crystals/letters.pyx`
  - `combinat/crystals/littelmann_path.py`
  - `combinat/crystals/monomial_crystals.py`
  - `combinat/crystals/multisegments.py`

- [ ] T003 [US1] Complete Crystal categories and implementations (3/4: combinat/crystals/mv_polytopes … combinat/crystals/virtual_crystal): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/crystals/mv_polytopes.py`
  - `combinat/crystals/pbw_crystal.py`
  - `combinat/crystals/pbw_datum.pyx`
  - `combinat/crystals/polyhedral_realization.py`
  - `combinat/crystals/spins.pyx`
  - `combinat/crystals/star_crystal.py`
  - `combinat/crystals/subcrystal.py`
  - `combinat/crystals/tensor_product.py`
  - `combinat/crystals/tensor_product_element.pyx`
  - `combinat/crystals/virtual_crystal.py`

- [ ] T004 [US1] Complete Crystal categories and implementations (4/4: combinat/rigged_configurations/bij_abstract_class … combinat/rigged_configurations/tensor_product_kr_tableaux_element): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/rigged_configurations/bij_abstract_class.py`
  - `combinat/rigged_configurations/bij_infinity.py`
  - `combinat/rigged_configurations/bij_type_A.py`
  - `combinat/rigged_configurations/bij_type_A2_dual.py`
  - `combinat/rigged_configurations/bij_type_A2_even.py`
  - `combinat/rigged_configurations/bij_type_A2_odd.py`
  - `combinat/rigged_configurations/bij_type_B.py`
  - `combinat/rigged_configurations/bij_type_C.py`
  - `combinat/rigged_configurations/bij_type_D.py`
  - `combinat/rigged_configurations/bij_type_D_tri.py`
  - `combinat/rigged_configurations/bij_type_D_twisted.py`
  - `combinat/rigged_configurations/bij_type_E67.py`
  - `combinat/rigged_configurations/bijection.py`
  - `combinat/rigged_configurations/kleber_tree.py`
  - `combinat/rigged_configurations/kr_tableaux.py`
  - `combinat/rigged_configurations/rc_crystal.py`
  - `combinat/rigged_configurations/rc_infinity.py`
  - `combinat/rigged_configurations/rigged_configuration_element.py`
  - `combinat/rigged_configurations/rigged_configurations.py`
  - `combinat/rigged_configurations/rigged_partition.pyx`
  - `combinat/rigged_configurations/tensor_product_kr_tableaux.py`
  - `combinat/rigged_configurations/tensor_product_kr_tableaux_element.py`

## Phase 2: Feature acceptance

- [ ] T005 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test crystal weight, tensor products, undefined operators, tableaux/rigged bijections and weight-indexed enumeration. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
