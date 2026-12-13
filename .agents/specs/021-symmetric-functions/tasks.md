# Tasks: Symmetric and quasisymmetric functions, species and combinatorial algebras

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 018, 019, 010 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Symmetric function families (1/4: combinat/chas/fsym … combinat/chas/wqsym): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/chas/fsym.py`
  - `combinat/chas/wqsym.py`

- [ ] T002 [US1] Complete Symmetric function families (2/4: combinat/ncsf_qsym/combinatorics … combinat/ncsf_qsym/tutorial): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/ncsf_qsym/combinatorics.py`
  - `combinat/ncsf_qsym/generic_basis_code.py`
  - `combinat/ncsf_qsym/ncsf.py`
  - `combinat/ncsf_qsym/qsym.py`
  - `combinat/ncsf_qsym/tutorial.py`

- [ ] T003 [US1] Complete Symmetric function families (3/4: combinat/ncsym/bases … combinat/ncsym/ncsym): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/ncsym/bases.py`
  - `combinat/ncsym/dual.py`
  - `combinat/ncsym/ncsym.py`

- [ ] T004 [US1] Complete Symmetric function families (4/4: combinat/sf/abreu_nigro … combinat/sf/witt): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/sf/abreu_nigro.py`
  - `combinat/sf/character.py`
  - `combinat/sf/classical.py`
  - `combinat/sf/dual.py`
  - `combinat/sf/elementary.py`
  - `combinat/sf/hall_littlewood.py`
  - `combinat/sf/hecke.py`
  - `combinat/sf/homogeneous.py`
  - `combinat/sf/jack.py`
  - `combinat/sf/k_dual.py`
  - `combinat/sf/kfpoly.py`
  - `combinat/sf/llt.py`
  - `combinat/sf/macdonald.py`
  - `combinat/sf/monomial.py`
  - `combinat/sf/multiplicative.py`
  - `combinat/sf/new_kschur.py`
  - `combinat/sf/ns_macdonald.py`
  - `combinat/sf/orthogonal.py`
  - `combinat/sf/orthotriang.py`
  - `combinat/sf/powersum.py`
  - `combinat/sf/schur.py`
  - `combinat/sf/sf.py`
  - `combinat/sf/sfa.py`
  - `combinat/sf/symplectic.py`
  - `combinat/sf/witt.py`

- [ ] T005 [US1] Complete Species and combinatorial algebra constructions (1/2: combinat/descent_algebra … combinat/symmetric_group_representations): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/descent_algebra.py`
  - `combinat/diagram_algebras.py` — 573ead7 changed `sage-stubs/combinat/diagram_algebras.pyi`. Re-derive widened signatures from the pinned source.
  - `combinat/fqsym.py`
  - `combinat/free_dendriform_algebra.py`
  - `combinat/free_prelie_algebra.py`
  - `combinat/grossman_larson_algebras.py`
  - `combinat/hall_polynomial.py`
  - `combinat/key_polynomial.py`
  - `combinat/partition_algebra.py`
  - `combinat/partition_shifting_algebras.py`
  - `combinat/schubert_polynomial.py`
  - `combinat/specht_module.py`
  - `combinat/symmetric_group_algebra.py`
  - `combinat/symmetric_group_representations.py`

- [ ] T006 [US1] Complete Species and combinatorial algebra constructions (2/2: combinat/species/characteristic_species … combinat/species/sum_species): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/species/characteristic_species.py`
  - `combinat/species/composition_species.py`
  - `combinat/species/cycle_species.py`
  - `combinat/species/empty_species.py`
  - `combinat/species/functorial_composition_species.py`
  - `combinat/species/generating_series.py`
  - `combinat/species/library.py`
  - `combinat/species/linear_order_species.py`
  - `combinat/species/misc.py`
  - `combinat/species/partition_species.py`
  - `combinat/species/permutation_species.py`
  - `combinat/species/product_species.py`
  - `combinat/species/recursive_species.py`
  - `combinat/species/set_species.py`
  - `combinat/species/species.py`
  - `combinat/species/structure.py`
  - `combinat/species/subset_species.py`
  - `combinat/species/sum_species.py`

## Phase 2: Feature acceptance

- [ ] T007 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test Schur/monomial basis changes, scalar changes, products, coproducts and species generating series. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
