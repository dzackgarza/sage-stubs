# Tasks: Presented modules, tensors and quadratic forms

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 006, 009, 011 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Presented and graded modules: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modules/diamond_cutting.py`
  - `modules/fg_pid/fgp_element.py`
  - `modules/fg_pid/fgp_module.py`
  - `modules/fg_pid/fgp_morphism.py`
  - `modules/filtered_vector_space.py`
  - `modules/finite_submodule_iter.pyx`
  - `modules/fp_graded/element.py`
  - `modules/fp_graded/free_element.py`
  - `modules/fp_graded/free_homspace.py`
  - `modules/fp_graded/free_module.py`
  - `modules/fp_graded/free_morphism.py`
  - `modules/fp_graded/homspace.py`
  - `modules/fp_graded/module.py`
  - `modules/fp_graded/morphism.py`
  - `modules/fp_graded/steenrod/homspace.py`
  - `modules/fp_graded/steenrod/module.py`
  - `modules/fp_graded/steenrod/morphism.py`
  - `modules/fp_graded/steenrod/profile.py`
  - `modules/free_module_integer.py`
  - `modules/free_quadratic_module.py`
  - `modules/free_quadratic_module_integer_symmetric.py`
  - `modules/misc.py`
  - `modules/multi_filtered_vector_space.py`
  - `modules/tensor_operations.py`
  - `modules/torsion_quadratic_module.py`
  - `modules/tutorial_free_modules.py`

- [ ] T002 [US1] Complete Tensor and quadratic form subtrees (1/4: quadratic_forms/binary_qf … quadratic_forms/quadratic_form__ternary_Tornaria): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `quadratic_forms/binary_qf.py`
  - `quadratic_forms/bqf_class_group.py`
  - `quadratic_forms/constructions.py`
  - `quadratic_forms/count_local_2.pyx`
  - `quadratic_forms/extras.py`
  - `quadratic_forms/qfsolve.py`
  - `quadratic_forms/quadratic_form.py`
  - `quadratic_forms/quadratic_form__automorphisms.py`
  - `quadratic_forms/quadratic_form__count_local_2.py`
  - `quadratic_forms/quadratic_form__equivalence_testing.py`
  - `quadratic_forms/quadratic_form__evaluate.pyx`
  - `quadratic_forms/quadratic_form__genus.py`
  - `quadratic_forms/quadratic_form__local_density_congruence.py`
  - `quadratic_forms/quadratic_form__local_density_interfaces.py`
  - `quadratic_forms/quadratic_form__local_field_invariants.py`
  - `quadratic_forms/quadratic_form__local_normal_form.py`
  - `quadratic_forms/quadratic_form__local_representation_conditions.py`
  - `quadratic_forms/quadratic_form__mass.py`
  - `quadratic_forms/quadratic_form__mass__Conway_Sloane_masses.py`
  - `quadratic_forms/quadratic_form__mass__Siegel_densities.py`
  - `quadratic_forms/quadratic_form__neighbors.py`
  - `quadratic_forms/quadratic_form__reduction_theory.py`
  - `quadratic_forms/quadratic_form__siegel_product.py`
  - `quadratic_forms/quadratic_form__split_local_covering.py`
  - `quadratic_forms/quadratic_form__ternary_Tornaria.py`

- [ ] T003 [US1] Complete Tensor and quadratic form subtrees (2/4: quadratic_forms/quadratic_form__theta … quadratic_forms/ternary_qf): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `quadratic_forms/quadratic_form__theta.py`
  - `quadratic_forms/quadratic_form__variable_substitutions.py`
  - `quadratic_forms/random_quadraticform.py`
  - `quadratic_forms/special_values.py`
  - `quadratic_forms/ternary.pyx`
  - `quadratic_forms/ternary_qf.py`

- [ ] T004 [US1] Complete Tensor and quadratic form subtrees (3/4: quadratic_forms/genera/genus … quadratic_forms/genera/spinor_genus): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `quadratic_forms/genera/genus.py`
  - `quadratic_forms/genera/normal_form.py`
  - `quadratic_forms/genera/spinor_genus.py`

- [ ] T005 [US1] Complete Tensor and quadratic form subtrees (4/4: tensor/modules/alternating_contr_tensor … tensor/modules/tensor_with_indices): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `tensor/modules/alternating_contr_tensor.py`
  - `tensor/modules/comp.py`
  - `tensor/modules/ext_pow_free_module.py`
  - `tensor/modules/finite_rank_free_module.py`
  - `tensor/modules/format_utilities.py`
  - `tensor/modules/free_module_alt_form.py`
  - `tensor/modules/free_module_automorphism.py`
  - `tensor/modules/free_module_basis.py` — 573ead7 changed `sage-stubs/tensor/modules/free_module_basis.pyi`. Re-derive widened signatures from the pinned source.
  - `tensor/modules/free_module_element.py`
  - `tensor/modules/free_module_homset.py`
  - `tensor/modules/free_module_linear_group.py`
  - `tensor/modules/free_module_morphism.py`
  - `tensor/modules/free_module_tensor.py`
  - `tensor/modules/reflexive_module.py`
  - `tensor/modules/tensor_free_module.py` — 573ead7 changed `sage-stubs/tensor/modules/tensor_free_module.pyi`. Re-derive widened signatures from the pinned source.
  - `tensor/modules/tensor_free_submodule.py`
  - `tensor/modules/tensor_free_submodule_basis.py` — 573ead7 changed `sage-stubs/tensor/modules/tensor_free_submodule_basis.pyi`. Re-derive widened signatures from the pinned source.
  - `tensor/modules/tensor_with_indices.py`

## Phase 2: Feature acceptance

- [ ] T006 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test torsion/free decomposition, quotient maps, basis changes, bilinear/quadratic evaluation and matrix isometries; include spinor-kernel source regression. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
