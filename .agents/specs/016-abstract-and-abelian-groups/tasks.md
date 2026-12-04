# Tasks: Abstract, finitely presented and abelian groups

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 002, 003, 004 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Group and GAP kernel: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `groups/generic.py`
  - `groups/group.pyx`
  - `groups/group_exp.py`
  - `groups/group_semidirect_product.py`
  - `groups/kernel_subgroup.py`
  - `groups/libgap_group.py`
  - `groups/libgap_mixin.py`
  - `groups/libgap_morphism.py`
  - `groups/libgap_wrapper.pyx`

- [ ] T002 [US1] Complete Abelian, free and presented groups: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `groups/abelian_gps/abelian_aut.py`
  - `groups/abelian_gps/abelian_group.py`
  - `groups/abelian_gps/abelian_group_element.py`
  - `groups/abelian_gps/abelian_group_gap.py`
  - `groups/abelian_gps/abelian_group_morphism.py`
  - `groups/abelian_gps/dual_abelian_group.py`
  - `groups/abelian_gps/dual_abelian_group_element.py`
  - `groups/abelian_gps/element_base.py`
  - `groups/abelian_gps/values.py`
  - `groups/additive_abelian/additive_abelian_group.py`
  - `groups/additive_abelian/additive_abelian_wrapper.py`
  - `groups/additive_abelian/qmodnz.py`
  - `groups/additive_abelian/qmodnz_element.py`
  - `groups/artin.py`
  - `groups/braid.py`
  - `groups/cactus_group.py`
  - `groups/cubic_braid.py`
  - `groups/finitely_presented.py`
  - `groups/finitely_presented_catalog.py`
  - `groups/finitely_presented_named.py`
  - `groups/free_group.py`
  - `groups/indexed_free_group.py`
  - `groups/raag.py`

## Phase 2: Feature acceptance

- [ ] T003 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Check free and finitely presented group elements, GAP abelian group conversions and homomorphisms, kernels, quotient and product types. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
