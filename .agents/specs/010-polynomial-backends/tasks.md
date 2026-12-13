# Tasks: Polynomial algorithms and concrete backends

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 005, 007, 009, 004 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Concrete and specialized polynomial implementations (1/4: rings/polynomial/binary_form_reduce … rings/polynomial/polynomial_integer_dense_flint): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/polynomial/binary_form_reduce.py`
  - `rings/polynomial/complex_roots.py`
  - `rings/polynomial/convolution.py`
  - `rings/polynomial/cyclotomic.pyx`
  - `rings/polynomial/evaluation_flint.pyx`
  - `rings/polynomial/evaluation_ntl.pyx`
  - `rings/polynomial/groebner_fan.py`
  - `rings/polynomial/hilbert.pyx`
  - `rings/polynomial/infinite_polynomial_element.py`
  - `rings/polynomial/infinite_polynomial_ring.py`
  - `rings/polynomial/integer_valued_polynomials.py`
  - `rings/polynomial/msolve.py`
  - `rings/polynomial/multi_polynomial_ideal_libsingular.pyx`
  - `rings/polynomial/multi_polynomial_libsingular.pyx`
  - `rings/polynomial/omega.py`
  - `rings/polynomial/ore_function_element.py`
  - `rings/polynomial/ore_function_field.py`
  - `rings/polynomial/ore_polynomial_element.pyx`
  - `rings/polynomial/ore_polynomial_ring.py`
  - `rings/polynomial/plural.pyx`
  - `rings/polynomial/polynomial_compiled.pyx`
  - `rings/polynomial/polynomial_complex_arb.pyx`
  - `rings/polynomial/polynomial_fateman.py`
  - `rings/polynomial/polynomial_gf2x.pyx`
  - `rings/polynomial/polynomial_integer_dense_flint.pyx`

- [ ] T002 [US1] Complete Concrete and specialized polynomial implementations (2/4: rings/polynomial/polynomial_integer_dense_ntl … rings/polynomial/toy_variety): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/polynomial/polynomial_integer_dense_ntl.pyx`
  - `rings/polynomial/polynomial_modn_dense_ntl.pyx`
  - `rings/polynomial/polynomial_number_field.pyx`
  - `rings/polynomial/polynomial_rational_flint.pyx`
  - `rings/polynomial/polynomial_real_arb.pyx`
  - `rings/polynomial/polynomial_real_mpfr_dense.pyx`
  - `rings/polynomial/polynomial_singular_interface.py`
  - `rings/polynomial/polynomial_zmod_flint.pyx`
  - `rings/polynomial/polynomial_zz_pex.pyx`
  - `rings/polynomial/q_integer_valued_polynomials.py`
  - `rings/polynomial/real_roots.pyx`
  - `rings/polynomial/refine_root.pyx`
  - `rings/polynomial/skew_polynomial_element.pyx`
  - `rings/polynomial/skew_polynomial_finite_field.pyx`
  - `rings/polynomial/skew_polynomial_finite_order.pyx`
  - `rings/polynomial/skew_polynomial_ring.py`
  - `rings/polynomial/symmetric_ideal.py`
  - `rings/polynomial/symmetric_reduction.pyx`
  - `rings/polynomial/toy_buchberger.py`
  - `rings/polynomial/toy_d_basis.py`
  - `rings/polynomial/toy_variety.py`

- [ ] T003 [US1] Complete Concrete and specialized polynomial implementations (3/4: rings/polynomial/pbori/PyPolyBoRi … rings/polynomial/pbori/statistics): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/polynomial/pbori/PyPolyBoRi.py`
  - `rings/polynomial/pbori/blocks.py`
  - `rings/polynomial/pbori/cnf.py`
  - `rings/polynomial/pbori/easy_polynomials.py`
  - `rings/polynomial/pbori/fglm.py`
  - `rings/polynomial/pbori/frontend.py`
  - `rings/polynomial/pbori/gbcore.py`
  - `rings/polynomial/pbori/gbrefs.py`
  - `rings/polynomial/pbori/heuristics.py`
  - `rings/polynomial/pbori/interpolate.py`
  - `rings/polynomial/pbori/interred.py`
  - `rings/polynomial/pbori/ll.py`
  - `rings/polynomial/pbori/nf.py`
  - `rings/polynomial/pbori/parallel.py`
  - `rings/polynomial/pbori/pbori.pyx`
  - `rings/polynomial/pbori/randompoly.py`
  - `rings/polynomial/pbori/rank.py`
  - `rings/polynomial/pbori/specialsets.py`
  - `rings/polynomial/pbori/statistics.py`

- [ ] T004 [US1] Complete Concrete and specialized polynomial implementations (4/4: rings/polynomial/weil/all … rings/polynomial/weil/weil_polynomials): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/rings/polynomial/weil/all.pyi` — excluded/re-export source; validate runtime export (`rings/polynomial/weil/all.py`)
  - `rings/polynomial/weil/weil_polynomials.pyx`

- [ ] T005 [US1] Complete Ore modules and pseudomorphisms: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modules/free_module_pseudohomspace.py`
  - `modules/free_module_pseudomorphism.py`
  - `modules/ore_module.py` — 573ead7 changed `sage-stubs/modules/ore_module.pyi`. Re-derive widened signatures from the pinned source.
  - `modules/ore_module_element.py`
  - `modules/ore_module_homspace.py`
  - `modules/ore_module_morphism.py`

## Phase 2: Feature acceptance

- [ ] T006 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test coefficient type preservation and ring changes, backend dispatch, quotient computation, and distinguish skew/Ore evaluation and ideals from commutative constructions. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
