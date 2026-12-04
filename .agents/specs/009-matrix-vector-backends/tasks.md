# Tasks: Concrete dense and sparse matrix/vector implementations

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 006, 007, 004, 008 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Concrete matrix backends and algorithms (1/2: matrix/_push_files_probe … matrix/matrix_modn_dense_float): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/matrix/_push_files_probe.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `matrix/benchmark.py`
  - `matrix/berlekamp_massey.py`
  - `matrix/compute_J_ideal.py`
  - `matrix/docs.py`
  - `matrix/echelon_matrix.pyx`
  - `matrix/matrix_cdv.pyx`
  - `matrix/matrix_complex_ball_dense.pyx`
  - `matrix/matrix_complex_double_dense.pyx`
  - `matrix/matrix_cyclo_dense.pyx`
  - `matrix/matrix_double_dense.pyx`
  - `matrix/matrix_double_sparse.pyx`
  - `matrix/matrix_gap.pyx`
  - `matrix/matrix_gf2e_dense.pyx`
  - `matrix/matrix_gfpn_dense.pyx`
  - `matrix/matrix_integer_dense.pyx`
  - `matrix/matrix_integer_dense_hnf.py`
  - `matrix/matrix_integer_dense_saturation.py`
  - `matrix/matrix_integer_sparse.pyx`
  - `matrix/matrix_laurent_mpolynomial_dense.pyx`
  - `matrix/matrix_misc.py`
  - `matrix/matrix_mod2_dense.pyx`
  - `matrix/matrix_modn_dense_double.pyx`
  - `matrix/matrix_modn_dense_flint.pyx` — missing stub at baseline
  - `matrix/matrix_modn_dense_float.pyx`

- [ ] T002 [US1] Complete Concrete matrix backends and algorithms (2/2: matrix/matrix_modn_sparse … matrix/symplectic_basis): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `matrix/matrix_modn_sparse.pyx`
  - `matrix/matrix_mpolynomial_dense.pyx`
  - `matrix/matrix_numpy_dense.pyx`
  - `matrix/matrix_numpy_integer_dense.pyx`
  - `matrix/matrix_polynomial_dense.pyx`
  - `matrix/matrix_rational_dense.pyx`
  - `matrix/matrix_rational_sparse.pyx`
  - `matrix/matrix_real_double_dense.pyx`
  - `matrix/matrix_symbolic_dense.pyx`
  - `matrix/matrix_symbolic_sparse.pyx`
  - `matrix/misc.pyx`
  - `matrix/misc_flint.pyx`
  - `matrix/misc_mpfr.pyx`
  - `matrix/operation_table.py`
  - `matrix/special.py`
  - `matrix/strassen.pyx`
  - `matrix/symplectic_basis.py`

- [ ] T003 [US1] Complete Concrete vector backends: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modules/complex_double_vector.py`
  - `modules/numpy_util.pyx`
  - `modules/real_double_vector.py`
  - `modules/vector_callable_symbolic_dense.py`
  - `modules/vector_complex_double_dense.pyx`
  - `modules/vector_double_dense.pyx`
  - `modules/vector_integer_dense.pyx`
  - `modules/vector_integer_sparse.pyx`
  - `modules/vector_mod2_dense.pyx`
  - `modules/vector_modn_dense.pyx`
  - `modules/vector_modn_sparse.pyx`
  - `modules/vector_numpy_dense.pyx`
  - `modules/vector_numpy_integer_dense.pyx`
  - `modules/vector_rational_dense.pyx`
  - `modules/vector_rational_sparse.pyx`
  - `modules/vector_real_double_dense.pyx`
  - `modules/vector_symbolic_dense.py`
  - `modules/vector_symbolic_sparse.py`

## Phase 2: Feature acceptance

- [ ] T004 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Run typing-tests/dense_matrix_owner_*, matrix_inverse_result_*, matrix_polynomial_dispatch_*; check same-ring arithmetic, cross-ring change, sparse/dense, finite-field and integer/rational results. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
