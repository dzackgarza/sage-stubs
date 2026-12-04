# Tasks: Core native library boundaries

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 001 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete PARI and FLINT: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `libs/flint/arith.pyx`
  - `libs/flint/arith_sage.pyx`
  - `libs/flint/flint_sage.pyx`
  - `libs/flint/fmpq_poly_sage.pyx`
  - `libs/flint/fmpz_factor_sage.pyx`
  - `libs/flint/fmpz_poly.pyx`
  - `libs/flint/fmpz_poly_sage.pyx`
  - `libs/flint/qsieve.pyx`
  - `libs/flint/qsieve_sage.pyx`
  - `libs/flint/ulong_extras.pyx`
  - `libs/flint/ulong_extras_sage.pyx`
  - `libs/gmp/pylong.pyx`
  - `sage-stubs/libs/gmp/types.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `libs/pari/convert_flint.pyx`
  - `libs/pari/convert_gmp.pyx`
  - `libs/pari/convert_sage.pyx`
  - `libs/pari/convert_sage_complex_double.pyx`
  - `libs/pari/convert_sage_matrix.pyx`
  - `libs/pari/convert_sage_real_double.pyx`
  - `libs/pari/convert_sage_real_mpfr.pyx`
  - `libs/pari/misc.pyx`
  - `rings/pari_ring.py`

- [ ] T002 [US1] Complete GAP, NTL and Singular (1/4: libs/gap/all_documented_functions … libs/gap/util): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `libs/gap/all_documented_functions.py`
  - `libs/gap/assigned_names.py`
  - `libs/gap/context_managers.py`
  - `libs/gap/element.pyx`
  - `libs/gap/gap_functions.py`
  - `libs/gap/gap_globals.py`
  - `libs/gap/libgap.pyx`
  - `libs/gap/operations.py`
  - `libs/gap/saved_workspace.py`
  - `libs/gap/util.pyx`

- [ ] T003 [US1] Complete GAP, NTL and Singular (2/4: libs/linbox/linbox_flint_interface … libs/linbox/linbox_flint_interface): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `libs/linbox/linbox_flint_interface.pyx`

- [ ] T004 [US1] Complete GAP, NTL and Singular (3/4: libs/ntl/convert … libs/ntl/ntl_mat_ZZ): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `libs/ntl/convert.pyx`
  - `libs/ntl/error.pyx`
  - `libs/ntl/ntl_GF2.pyx`
  - `libs/ntl/ntl_GF2E.pyx`
  - `libs/ntl/ntl_GF2EContext.pyx`
  - `libs/ntl/ntl_GF2EX.pyx`
  - `libs/ntl/ntl_GF2X.pyx`
  - `libs/ntl/ntl_ZZ.pyx`
  - `libs/ntl/ntl_ZZX.pyx`
  - `libs/ntl/ntl_ZZ_p.pyx`
  - `libs/ntl/ntl_ZZ_pContext.pyx`
  - `libs/ntl/ntl_ZZ_pE.pyx`
  - `libs/ntl/ntl_ZZ_pEContext.pyx`
  - `libs/ntl/ntl_ZZ_pEX.pyx`
  - `libs/ntl/ntl_ZZ_pX.pyx`
  - `libs/ntl/ntl_lzz_p.pyx`
  - `libs/ntl/ntl_lzz_pContext.pyx`
  - `libs/ntl/ntl_lzz_pX.pyx`
  - `libs/ntl/ntl_mat_GF2.pyx`
  - `libs/ntl/ntl_mat_GF2E.pyx`
  - `libs/ntl/ntl_mat_ZZ.pyx`

- [ ] T005 [US1] Complete GAP, NTL and Singular (4/4: libs/singular/function … libs/singular/standard_options): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `libs/singular/function.pyx`
  - `libs/singular/function_factory.py`
  - `libs/singular/groebner_strategy.pyx`
  - `libs/singular/option.pyx`
  - `libs/singular/polynomial.pyx`
  - `libs/singular/ring.pyx`
  - `libs/singular/singular.pyx`
  - `libs/singular/standard_options.py`

- [ ] T006 [US1] Reconcile the existing cypari2 native boundary with Sage PARI consumers.
  - `cypari2-stubs/__init__.pyi`
  - `cypari2-stubs/gen.pyi`
  - `cypari2-stubs/handle_error.pyi`
  - `cypari2-stubs/pari_instance.pyi`

## Phase 2: Feature acceptance

- [ ] T007 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Verify native integer, polynomial and matrix conversion results, GAP group elements and PARI Gen return families, including the existing cypari2 boundary. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
