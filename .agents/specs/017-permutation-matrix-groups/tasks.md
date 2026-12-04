# Tasks: Permutation, matrix and arithmetic groups

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 016, 009, 011 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Permutation and matrix group trees (1/4: groups/matrix_gps/binary_dihedral … groups/matrix_gps/unitary_gap): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `groups/matrix_gps/binary_dihedral.py`
  - `groups/matrix_gps/catalog.py`
  - `groups/matrix_gps/coxeter_group.py`
  - `groups/matrix_gps/finitely_generated.py`
  - `groups/matrix_gps/finitely_generated_gap.py`
  - `groups/matrix_gps/group_element.pyx`
  - `groups/matrix_gps/group_element_gap.pyx`
  - `groups/matrix_gps/heisenberg.py`
  - `groups/matrix_gps/isometries.py`
  - `groups/matrix_gps/linear.py`
  - `groups/matrix_gps/linear_gap.py`
  - `groups/matrix_gps/matrix_group.py`
  - `groups/matrix_gps/matrix_group_gap.py`
  - `groups/matrix_gps/named_group.py`
  - `groups/matrix_gps/named_group_gap.py`
  - `groups/matrix_gps/orthogonal.py`
  - `groups/matrix_gps/orthogonal_gap.py`
  - `groups/matrix_gps/pickling_overrides.py`
  - `groups/matrix_gps/symplectic.py`
  - `groups/matrix_gps/symplectic_gap.py`
  - `groups/matrix_gps/unitary.py`
  - `groups/matrix_gps/unitary_gap.py`

- [ ] T002 [US1] Complete Permutation and matrix group trees (2/4: groups/perm_gps/constructor … groups/perm_gps/symgp_conjugacy_class): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `groups/perm_gps/constructor.py`
  - `groups/perm_gps/cubegroup.py`
  - `groups/perm_gps/permgroup.py`
  - `groups/perm_gps/permgroup_element.pyx`
  - `groups/perm_gps/permgroup_morphism.py`
  - `groups/perm_gps/permgroup_named.py`
  - `groups/perm_gps/permutation_groups_catalog.py`
  - `groups/perm_gps/symgp_conjugacy_class.py`

- [ ] T003 [US1] Complete Permutation and matrix group trees (3/4: groups/perm_gps/partn_ref/automorphism_group_canonical_label … groups/perm_gps/partn_ref/refinement_sets): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `groups/perm_gps/partn_ref/automorphism_group_canonical_label.pyx`
  - `groups/perm_gps/partn_ref/canonical_augmentation.pyx`
  - `groups/perm_gps/partn_ref/data_structures.pyx`
  - `groups/perm_gps/partn_ref/double_coset.pyx`
  - `groups/perm_gps/partn_ref/refinement_binary.pyx`
  - `groups/perm_gps/partn_ref/refinement_graphs.pyx`
  - `groups/perm_gps/partn_ref/refinement_lists.pyx`
  - `groups/perm_gps/partn_ref/refinement_matrices.pyx`
  - `groups/perm_gps/partn_ref/refinement_python.pyx`
  - `groups/perm_gps/partn_ref/refinement_sets.pyx`

- [ ] T004 [US1] Complete Permutation and matrix group trees (4/4: groups/perm_gps/partn_ref2/refinement_generic … groups/perm_gps/partn_ref2/refinement_generic): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `groups/perm_gps/partn_ref2/refinement_generic.pyx`

- [ ] T005 [US1] Complete Affine, Lie, Galois and other groups: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `groups/affine_gps/affine_group.py`
  - `groups/affine_gps/catalog.py`
  - `groups/affine_gps/euclidean_group.py`
  - `groups/affine_gps/group_element.py`
  - `groups/class_function.py`
  - `groups/conjugacy_classes.py`
  - `groups/fqf_orthogonal.py`
  - `groups/galois_group.py`
  - `groups/galois_group_perm.py`
  - `groups/groups_catalog.py`
  - `groups/lie_gps/catalog.py`
  - `groups/lie_gps/nilpotent_lie_group.py`
  - `groups/misc_gps/argument_groups.py`
  - `groups/misc_gps/imaginary_groups.py`
  - `groups/misc_gps/misc_groups.py`
  - `groups/misc_gps/misc_groups_catalog.py`
  - `groups/pari_group.py`
  - `groups/semimonomial_transformations/semimonomial_transformation.pyx`
  - `groups/semimonomial_transformations/semimonomial_transformation_group.py`
  - `sage-stubs/groups/symmetric_group_algebra.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting

## Phase 2: Feature acceptance

- [ ] T006 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test permutation actions, subgroup maps, GL/SL matrix group elements, field extensions and Galois group element types. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
