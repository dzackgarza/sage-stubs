# Tasks: Manifolds, differential geometry and vector bundles

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 015, 034, 027 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Manifold and bundle categories (1/6: categories/manifolds … categories/vector_bundles): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/categories/manifolds.pyi` — historical exemption; validate existing exported stub (`categories/manifolds.py`)
  - `categories/metric_spaces.py`
  - `categories/vector_bundles.py`

- [ ] T002 [US1] Complete Manifold and bundle categories (2/6: manifolds/calculus_method … manifolds/vector_bundle_fiber_element): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `manifolds/calculus_method.py`
  - `manifolds/catalog.py`
  - `manifolds/chart.py`
  - `manifolds/chart_func.py`
  - `manifolds/continuous_map.py`
  - `manifolds/continuous_map_image.py`
  - `manifolds/family.py`
  - `manifolds/local_frame.py`
  - `manifolds/manifold.py`
  - `manifolds/manifold_homset.py`
  - `manifolds/operators.py`
  - `manifolds/point.py`
  - `manifolds/scalarfield.py`
  - `manifolds/scalarfield_algebra.py`
  - `manifolds/section.py`
  - `manifolds/section_module.py`
  - `manifolds/structure.py`
  - `manifolds/subset.py`
  - `manifolds/topological_submanifold.py`
  - `manifolds/trivialization.py`
  - `manifolds/utilities.py`
  - `manifolds/vector_bundle.py`
  - `manifolds/vector_bundle_fiber.py`
  - `manifolds/vector_bundle_fiber_element.py`

- [ ] T003 [US1] Complete Manifold and bundle categories (3/6: manifolds/differentiable/affine_connection … manifolds/differentiable/pseudo_riemannian): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `manifolds/differentiable/affine_connection.py`
  - `manifolds/differentiable/automorphismfield.py`
  - `manifolds/differentiable/automorphismfield_group.py`
  - `manifolds/differentiable/bundle_connection.py`
  - `manifolds/differentiable/characteristic_cohomology_class.py`
  - `manifolds/differentiable/chart.py`
  - `manifolds/differentiable/curve.py`
  - `manifolds/differentiable/de_rham_cohomology.py`
  - `manifolds/differentiable/degenerate.py`
  - `manifolds/differentiable/degenerate_submanifold.py`
  - `manifolds/differentiable/diff_form.py`
  - `manifolds/differentiable/diff_form_module.py`
  - `manifolds/differentiable/diff_map.py`
  - `manifolds/differentiable/differentiable_submanifold.py`
  - `manifolds/differentiable/integrated_curve.py`
  - `manifolds/differentiable/levi_civita_connection.py`
  - `manifolds/differentiable/manifold.py`
  - `manifolds/differentiable/manifold_homset.py`
  - `manifolds/differentiable/metric.py`
  - `manifolds/differentiable/mixed_form.py`
  - `manifolds/differentiable/mixed_form_algebra.py`
  - `manifolds/differentiable/multivector_module.py`
  - `manifolds/differentiable/multivectorfield.py`
  - `manifolds/differentiable/poisson_tensor.py`
  - `manifolds/differentiable/pseudo_riemannian.py`

- [ ] T004 [US1] Complete Manifold and bundle categories (4/6: manifolds/differentiable/pseudo_riemannian_submanifold … manifolds/differentiable/vectorframe): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `manifolds/differentiable/pseudo_riemannian_submanifold.py`
  - `manifolds/differentiable/scalarfield.py`
  - `manifolds/differentiable/scalarfield_algebra.py`
  - `manifolds/differentiable/symplectic_form.py`
  - `manifolds/differentiable/tangent_space.py`
  - `manifolds/differentiable/tangent_vector.py`
  - `manifolds/differentiable/tensorfield.py`
  - `manifolds/differentiable/tensorfield_module.py`
  - `manifolds/differentiable/tensorfield_paral.py`
  - `manifolds/differentiable/vector_bundle.py`
  - `manifolds/differentiable/vectorfield.py`
  - `manifolds/differentiable/vectorfield_module.py`
  - `manifolds/differentiable/vectorframe.py`

- [ ] T005 [US1] Complete Manifold and bundle categories (5/6: manifolds/differentiable/examples/euclidean … manifolds/differentiable/examples/symplectic_space): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `manifolds/differentiable/examples/euclidean.py`
  - `manifolds/differentiable/examples/real_line.py`
  - `manifolds/differentiable/examples/sphere.py`
  - `manifolds/differentiable/examples/symplectic_space.py`

- [ ] T006 [US1] Complete Manifold and bundle categories (6/6: manifolds/subsets/closure … manifolds/subsets/pullback): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `manifolds/subsets/closure.py`
  - `manifolds/subsets/pullback.py`

## Phase 2: Feature acceptance

- [ ] T007 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Check chart coordinates, pullback/pushforward, restrictions, tensor fields, differential forms and tangent vectors. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
