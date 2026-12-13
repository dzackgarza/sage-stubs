# Tasks: Chain complexes, simplicial objects and topology

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 015, 026 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Topology categories and chain complexes: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/chain_complexes.py`
  - `categories/cw_complexes.py`
  - `categories/simplicial_complexes.py`
  - `sage-stubs/categories/simplicial_sets.pyi` — historical exemption; validate existing exported stub (`categories/simplicial_sets.py`)
  - `categories/topological_spaces.py`
  - `homology/algebraic_topological_model.py`
  - `homology/chain_complex.py`
  - `homology/chain_complex_homspace.py`
  - `homology/chain_complex_morphism.py`
  - `homology/chain_homotopy.py`
  - `homology/chains.py`
  - `homology/free_resolution.py`
  - `homology/graded_resolution.py`
  - `homology/hochschild_complex.py`
  - `homology/homology_group.py`
  - `homology/homology_morphism.py`
  - `homology/homology_vector_space_with_basis.py` — 573ead7 changed `sage-stubs/homology/homology_vector_space_with_basis.pyi`. Re-derive widened signatures from the pinned source.
  - `homology/koszul_complex.py`
  - `homology/matrix_utils.py`

- [ ] T002 [US1] Complete Topology and knots: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `knots/free_knotinfo_monoid.py`
  - `knots/gauss_code.py`
  - `knots/knot.py`
  - `knots/knot_table.py`
  - `knots/knotinfo.py`
  - `knots/link.py`
  - `topology/cell_complex.py`
  - `topology/cubical_complex.py`
  - `topology/delta_complex.py`
  - `topology/filtered_simplicial_complex.py`
  - `topology/moment_angle_complex.py`
  - `topology/simplicial_complex.py`
  - `topology/simplicial_complex_catalog.py`
  - `topology/simplicial_complex_examples.py`
  - `topology/simplicial_complex_homset.py`
  - `topology/simplicial_complex_morphism.py`
  - `topology/simplicial_set.py`
  - `topology/simplicial_set_catalog.py`
  - `topology/simplicial_set_constructions.py`
  - `topology/simplicial_set_examples.py`
  - `topology/simplicial_set_morphism.py`

## Phase 2: Feature acceptance

- [ ] T003 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Check chain-map endpoints, homology over ZZ and finite fields, simplicial face maps and cycle/boundary results. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
