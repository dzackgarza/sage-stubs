# Tasks: Algebraic curves, elliptic and hyperelliptic curves

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 029, 014, 011, 015 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Curves and coverings: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `schemes/curves/affine_curve.py`
  - `schemes/curves/closed_point.py`
  - `schemes/curves/constructor.py`
  - `schemes/curves/curve.py`
  - `schemes/curves/plane_curve_arrangement.py`
  - `schemes/curves/point.py`
  - `schemes/curves/projective_curve.py`
  - `schemes/curves/weighted_projective_curve.py`
  - `schemes/curves/zariski_vankampen.py`
  - `schemes/cyclic_covers/charpoly_frobenius.py`
  - `schemes/cyclic_covers/constructor.py`
  - `schemes/cyclic_covers/cycliccover_finite_field.py`
  - `schemes/cyclic_covers/cycliccover_generic.py`
  - `schemes/plane_conics/con_field.py`
  - `schemes/plane_conics/con_finite_field.py`
  - `schemes/plane_conics/con_number_field.py`
  - `schemes/plane_conics/con_rational_field.py`
  - `schemes/plane_conics/con_rational_function_field.py`
  - `schemes/plane_conics/constructor.py`
  - `schemes/plane_quartics/quartic_constructor.py`
  - `schemes/plane_quartics/quartic_generic.py`
  - `schemes/riemann_surfaces/riemann_surface.py`

- [ ] T002 [US1] Complete Elliptic curves (1/3: schemes/elliptic_curves/BSD … schemes/elliptic_curves/gal_reps_number_field): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `schemes/elliptic_curves/BSD.py`
  - `schemes/elliptic_curves/Qcurves.py`
  - `schemes/elliptic_curves/addition_formulas_ring.py`
  - `schemes/elliptic_curves/cardinality.py`
  - `schemes/elliptic_curves/cm.py`
  - `schemes/elliptic_curves/constructor.py`
  - `schemes/elliptic_curves/descent_two_isogeny.pyx`
  - `schemes/elliptic_curves/ec_database.py`
  - `schemes/elliptic_curves/ell_curve_isogeny.py`
  - `schemes/elliptic_curves/ell_egros.py`
  - `schemes/elliptic_curves/ell_field.py`
  - `schemes/elliptic_curves/ell_finite_field.py`
  - `schemes/elliptic_curves/ell_generic.py`
  - `schemes/elliptic_curves/ell_local_data.py`
  - `schemes/elliptic_curves/ell_modular_symbols.py`
  - `schemes/elliptic_curves/ell_number_field.py`
  - `schemes/elliptic_curves/ell_padic_field.py`
  - `schemes/elliptic_curves/ell_point.py`
  - `schemes/elliptic_curves/ell_rational_field.py`
  - `schemes/elliptic_curves/ell_tate_curve.py`
  - `schemes/elliptic_curves/ell_torsion.py`
  - `schemes/elliptic_curves/ell_wp.py`
  - `schemes/elliptic_curves/formal_group.py`
  - `schemes/elliptic_curves/gal_reps.py`
  - `schemes/elliptic_curves/gal_reps_number_field.py`

- [ ] T003 [US1] Complete Elliptic curves (2/3: schemes/elliptic_curves/gp_simon … schemes/elliptic_curves/period_lattice_region): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `schemes/elliptic_curves/gp_simon.py`
  - `schemes/elliptic_curves/heegner.py`
  - `schemes/elliptic_curves/height.py`
  - `schemes/elliptic_curves/hom.py`
  - `schemes/elliptic_curves/hom_composite.py`
  - `schemes/elliptic_curves/hom_fractional.py`
  - `schemes/elliptic_curves/hom_frobenius.py`
  - `schemes/elliptic_curves/hom_scalar.py`
  - `schemes/elliptic_curves/hom_sum.py`
  - `schemes/elliptic_curves/hom_velusqrt.py`
  - `schemes/elliptic_curves/homset.py`
  - `schemes/elliptic_curves/isogeny_class.py`
  - `schemes/elliptic_curves/isogeny_small_degree.py`
  - `schemes/elliptic_curves/jacobian.py`
  - `schemes/elliptic_curves/kodaira_symbol.py`
  - `schemes/elliptic_curves/kraus.py`
  - `schemes/elliptic_curves/lseries_ell.py`
  - `schemes/elliptic_curves/mod5family.py`
  - `schemes/elliptic_curves/mod_poly.py`
  - `schemes/elliptic_curves/mod_sym_num.pyx`
  - `schemes/elliptic_curves/modular_parametrization.py`
  - `schemes/elliptic_curves/padic_lseries.py`
  - `schemes/elliptic_curves/padics.py`
  - `schemes/elliptic_curves/period_lattice.py`
  - `schemes/elliptic_curves/period_lattice_region.pyx`

- [ ] T004 [US1] Complete Elliptic curves (3/3: schemes/elliptic_curves/saturation … schemes/elliptic_curves/weierstrass_transform): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `schemes/elliptic_curves/saturation.py`
  - `schemes/elliptic_curves/sha_tate.py`
  - `schemes/elliptic_curves/weierstrass_morphism.py`
  - `schemes/elliptic_curves/weierstrass_transform.py`

- [ ] T005 [US1] Complete Hyperelliptic curves and Jacobians: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `schemes/hyperelliptic_curves/constructor.py`
  - `schemes/hyperelliptic_curves/hypellfrob.pyx`
  - `schemes/hyperelliptic_curves/hyperelliptic_finite_field.py`
  - `schemes/hyperelliptic_curves/hyperelliptic_g2.py`
  - `schemes/hyperelliptic_curves/hyperelliptic_generic.py`
  - `schemes/hyperelliptic_curves/hyperelliptic_padic_field.py`
  - `schemes/hyperelliptic_curves/hyperelliptic_rational_field.py`
  - `schemes/hyperelliptic_curves/invariants.py`
  - `schemes/hyperelliptic_curves/jacobian_endomorphism_utils.py`
  - `schemes/hyperelliptic_curves/jacobian_g2_generic.py`
  - `schemes/hyperelliptic_curves/jacobian_g2_homset_inert.py`
  - `schemes/hyperelliptic_curves/jacobian_g2_homset_ramified.py`
  - `schemes/hyperelliptic_curves/jacobian_g2_homset_split.py`
  - `schemes/hyperelliptic_curves/jacobian_generic.py`
  - `schemes/hyperelliptic_curves/jacobian_homset_generic.py`
  - `schemes/hyperelliptic_curves/jacobian_homset_inert.py`
  - `schemes/hyperelliptic_curves/jacobian_homset_ramified.py`
  - `schemes/hyperelliptic_curves/jacobian_homset_split.py`
  - `schemes/hyperelliptic_curves/jacobian_morphism.py`
  - `schemes/hyperelliptic_curves/kummer_surface.py`
  - `schemes/hyperelliptic_curves/mestre.py`
  - `schemes/hyperelliptic_curves/monsky_washnitzer.py`
  - `schemes/jacobians/abstract_jacobian.py`

## Phase 2: Feature acceptance

- [ ] T006 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test curves over QQ and finite fields, elliptic point arithmetic, isogenies, Jacobians, base extension and hyperelliptic point types. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
