# Tasks: Hecke, Steenrod and remaining specialized algebras

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 018, 020, 021, 022 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Hecke and Steenrod subtrees: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `algebras/hecke_algebras/ariki_koike_algebra.py`
  - `algebras/hecke_algebras/ariki_koike_specht_modules.py`
  - `algebras/hecke_algebras/cubic_hecke_algebra.py`
  - `algebras/hecke_algebras/cubic_hecke_base_ring.py`
  - `algebras/hecke_algebras/cubic_hecke_matrix_rep.py`
  - `algebras/iwahori_hecke_algebra.py`
  - `algebras/steenrod/steenrod_algebra.py`
  - `algebras/steenrod/steenrod_algebra_bases.py`
  - `algebras/steenrod/steenrod_algebra_misc.py`
  - `algebras/steenrod/steenrod_algebra_mult.py`

- [ ] T002 [US1] Complete Other specialized algebra constructions: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `algebras/affine_nil_temperley_lieb.py`
  - `algebras/askey_wilson.py`
  - `algebras/catalog.py`
  - `algebras/cellular_basis.py`
  - `algebras/cluster_algebra.py` — 573ead7 changed `sage-stubs/algebras/cluster_algebra.pyi`. Re-derive widened signatures from the pinned source.
  - `algebras/down_up_algebra.py` — 573ead7 changed `sage-stubs/algebras/down_up_algebra.pyi`. Re-derive widened signatures from the pinned source.
  - `algebras/hall_algebra.py`
  - `algebras/jordan_algebra.py`
  - `algebras/nil_coxeter_algebra.py`
  - `algebras/octonion_algebra.pyx`
  - `algebras/orlik_solomon.py`
  - `algebras/orlik_terao.py`
  - `algebras/q_commuting_polynomials.py`
  - `algebras/q_system.py`
  - `algebras/rational_cherednik_algebra.py`
  - `algebras/schur_algebra.py`
  - `algebras/shuffle_algebra.py` — 573ead7 changed `sage-stubs/algebras/shuffle_algebra.pyi`. Re-derive widened signatures from the pinned source.
  - `algebras/splitting_algebra.py`
  - `algebras/weyl_algebra.py`
  - `algebras/yokonuma_hecke_algebra.py`

## Phase 2: Feature acceptance

- [ ] T003 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test Hecke generator and basis operations, Steenrod elements, specialized algebra product and representation results. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
