# Tasks: Valuations, completions and p-adic arithmetic

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 011, 007, 005 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Valuation categories and implementations: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/complete_discrete_valuation.py`
  - `categories/discrete_valuation.py`
  - `sage-stubs/categories/padics.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `rings/valuation/augmented_valuation.py`
  - `rings/valuation/developing_valuation.py`
  - `rings/valuation/gauss_valuation.py`
  - `rings/valuation/inductive_valuation.py`
  - `rings/valuation/limit_valuation.py`
  - `rings/valuation/mapped_valuation.py`
  - `rings/valuation/scaled_valuation.py`
  - `rings/valuation/trivial_valuation.py`
  - `rings/valuation/valuation.py`
  - `rings/valuation/valuation_space.py` — 573ead7 changed `sage-stubs/rings/valuation/valuation_space.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/valuation/valuations_catalog.py`
  - `rings/valuation/value_group.py`

- [ ] T002 [US1] Complete p-adic fields, rings and elements (1/3: rings/padics/common_conversion … rings/padics/padic_lattice_element): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/padics/common_conversion.pyx`
  - `rings/padics/eisenstein_extension_generic.py`
  - `rings/padics/factory.py`
  - `rings/padics/generic_nodes.py` — 573ead7 changed `sage-stubs/rings/padics/generic_nodes.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/padics/lattice_precision.py`
  - `rings/padics/local_generic.py`
  - `rings/padics/local_generic_element.pyx`
  - `rings/padics/misc.py`
  - `rings/padics/morphism.pyx`
  - `rings/padics/padic_ZZ_pX_CA_element.pyx`
  - `rings/padics/padic_ZZ_pX_CR_element.pyx`
  - `rings/padics/padic_ZZ_pX_FM_element.pyx`
  - `rings/padics/padic_ZZ_pX_element.pyx`
  - `rings/padics/padic_base_generic.py`
  - `rings/padics/padic_base_leaves.py` — 573ead7 changed `sage-stubs/rings/padics/padic_base_leaves.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/padics/padic_capped_absolute_element.pyx`
  - `rings/padics/padic_capped_relative_element.pyx`
  - `rings/padics/padic_ext_element.pyx`
  - `rings/padics/padic_extension_generic.py` — 573ead7 changed `sage-stubs/rings/padics/padic_extension_generic.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/padics/padic_extension_leaves.py` — 573ead7 changed `sage-stubs/rings/padics/padic_extension_leaves.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/padics/padic_fixed_mod_element.pyx`
  - `rings/padics/padic_floating_point_element.pyx`
  - `rings/padics/padic_generic.py` — 573ead7 changed `sage-stubs/rings/padics/padic_generic.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/padics/padic_generic_element.pyx`
  - `rings/padics/padic_lattice_element.py`

- [ ] T003 [US1] Complete p-adic fields, rings and elements (2/3: rings/padics/padic_printing … rings/padics/witt_vector_ring): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/padics/padic_printing.pyx`
  - `rings/padics/padic_relaxed_element.pyx`
  - `rings/padics/padic_relaxed_errors.pyx`
  - `rings/padics/padic_valuation.py`
  - `rings/padics/pow_computer.pyx`
  - `rings/padics/pow_computer_ext.pyx`
  - `rings/padics/pow_computer_flint.pyx`
  - `rings/padics/pow_computer_relative.pyx`
  - `rings/padics/precision_error.py`
  - `rings/padics/qadic_flint_CA.pyx`
  - `rings/padics/qadic_flint_CR.pyx`
  - `rings/padics/qadic_flint_FM.pyx`
  - `rings/padics/qadic_flint_FP.pyx`
  - `rings/padics/relative_extension_leaves.py`
  - `rings/padics/relative_ramified_CA.pyx`
  - `rings/padics/relative_ramified_CR.pyx`
  - `rings/padics/relative_ramified_FM.pyx`
  - `rings/padics/relative_ramified_FP.pyx`
  - `rings/padics/tutorial.py`
  - `rings/padics/unramified_extension_generic.py`
  - `rings/padics/witt_vector.py`
  - `rings/padics/witt_vector_ring.py`

- [ ] T004 [US1] Complete p-adic fields, rings and elements (3/3: rings/polynomial/padics/all … rings/polynomial/padics/polynomial_padic_flat): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/rings/polynomial/padics/all.pyi` — excluded/re-export source; validate runtime export (`rings/polynomial/padics/all.py`)
  - `rings/polynomial/padics/polynomial_padic.py`
  - `rings/polynomial/padics/polynomial_padic_capped_relative_dense.py`
  - `rings/polynomial/padics/polynomial_padic_flat.py`

## Phase 2: Feature acceptance

- [ ] T005 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test discrete valuation evaluation and reduction, capped/relative/fixed precision, extension arithmetic and residue field maps. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
