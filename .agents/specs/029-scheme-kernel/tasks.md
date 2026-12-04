# Tasks: Scheme, point and morphism kernel

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 010, 011, 018 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Generic schemes and morphisms (1/7: categories/schemes … categories/schemes): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/schemes.py`

- [ ] T002 [US1] Complete Generic schemes and morphisms (2/7: schemes/overview … schemes/overview): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `schemes/overview.py`

- [ ] T003 [US1] Complete Generic schemes and morphisms (3/7: schemes/affine/affine_homset … schemes/affine/affine_subscheme): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `schemes/affine/affine_homset.py`
  - `schemes/affine/affine_morphism.py`
  - `schemes/affine/affine_point.py`
  - `schemes/affine/affine_rational_point.py`
  - `schemes/affine/affine_space.py`
  - `schemes/affine/affine_subscheme.py`

- [ ] T004 [US1] Complete Generic schemes and morphisms (4/7: schemes/generic/algebraic_scheme … schemes/generic/spec): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `schemes/generic/algebraic_scheme.py`
  - `schemes/generic/ambient_space.py`
  - `schemes/generic/divisor.py`
  - `schemes/generic/divisor_group.py`
  - `schemes/generic/glue.py`
  - `schemes/generic/homset.py`
  - `schemes/generic/hypersurface.py`
  - `schemes/generic/morphism.py`
  - `schemes/generic/point.py`
  - `schemes/generic/scheme.py`
  - `schemes/generic/spec.py`

- [ ] T005 [US1] Complete Generic schemes and morphisms (5/7: schemes/product_projective/homset … schemes/product_projective/subscheme): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `schemes/product_projective/homset.py`
  - `schemes/product_projective/morphism.py`
  - `schemes/product_projective/point.py`
  - `schemes/product_projective/rational_point.py`
  - `schemes/product_projective/space.py`
  - `schemes/product_projective/subscheme.py`

- [ ] T006 [US1] Complete Generic schemes and morphisms (6/7: schemes/projective/proj_bdd_height … schemes/projective/projective_subscheme): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `schemes/projective/proj_bdd_height.py`
  - `schemes/projective/projective_homset.py`
  - `schemes/projective/projective_morphism.py`
  - `schemes/projective/projective_point.py`
  - `schemes/projective/projective_rational_point.py`
  - `schemes/projective/projective_space.py`
  - `schemes/projective/projective_subscheme.py`

- [ ] T007 [US1] Complete Generic schemes and morphisms (7/7: schemes/weighted_projective/weighted_projective_homset … schemes/weighted_projective/weighted_projective_space): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `schemes/weighted_projective/weighted_projective_homset.py`
  - `schemes/weighted_projective/weighted_projective_point.py`
  - `schemes/weighted_projective/weighted_projective_space.py`

## Phase 2: Feature acceptance

- [ ] T008 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test affine and projective spaces, points over a residue field, coordinate-ring access, morphism composition and base change. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
