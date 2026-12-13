# Tasks: Finite fields, residue rings and real/complex scalar fields

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 003, 004, 005 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Finite fields and modular integers: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/finite_fields.py`
  - `rings/algebraic_closure_finite_field.py`
  - `rings/finite_rings/conway_polynomials.py`
  - `rings/finite_rings/element_base.pyx` — 573ead7 changed `sage-stubs/rings/finite_rings/element_base.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/finite_rings/element_givaro.pyx`
  - `rings/finite_rings/element_ntl_gf2e.pyx`
  - `rings/finite_rings/element_pari_ffelt.pyx`
  - `rings/finite_rings/finite_field_base.pyx` — 573ead7 changed `sage-stubs/rings/finite_rings/finite_field_base.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/finite_rings/finite_field_constructor.py`
  - `rings/finite_rings/finite_field_givaro.py`
  - `rings/finite_rings/finite_field_ntl_gf2e.py`
  - `rings/finite_rings/finite_field_pari_ffelt.py`
  - `rings/finite_rings/finite_field_prime_modn.py`
  - `rings/finite_rings/galois_group.py`
  - `rings/finite_rings/hom_finite_field.pyx`
  - `rings/finite_rings/hom_finite_field_givaro.pyx`
  - `rings/finite_rings/hom_prime_finite_field.pyx`
  - `rings/finite_rings/homset.py`
  - `rings/finite_rings/integer_mod.pyx` — 573ead7 changed `sage-stubs/rings/finite_rings/integer_mod.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/finite_rings/integer_mod_ring.py`
  - `rings/finite_rings/maps_finite_field.py`
  - `rings/finite_rings/residue_field.pyx`
  - `rings/finite_rings/residue_field_givaro.pyx`
  - `rings/finite_rings/residue_field_ntl_gf2e.pyx`
  - `rings/finite_rings/residue_field_pari_ffelt.pyx`

- [ ] T002 [US1] Complete Real and complex scalar parents: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/cc.py`
  - `rings/cif.py`
  - `rings/complex_arb.pyx`
  - `rings/complex_conversion.pyx`
  - `rings/complex_double.pyx` — 573ead7 changed `sage-stubs/rings/complex_double.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/complex_interval.pyx`
  - `rings/complex_interval_field.py`
  - `rings/complex_mpc.pyx`
  - `rings/complex_mpfr.pyx`
  - `rings/imaginary_unit.py`
  - `rings/real_arb.pyx`
  - `rings/real_double.pyx` — 573ead7 changed `sage-stubs/rings/real_double.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/real_double_element_gsl.pyx`
  - `rings/real_field.py`
  - `rings/real_interval_absolute.pyx`
  - `rings/real_lazy.pyx`
  - `rings/real_mpfi.pyx`
  - `rings/real_mpfr.pyx`
  - `sets/real_set.py`

## Phase 2: Feature acceptance

- [ ] T003 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test GF(p), GF(p^n), Zmod(n), real/complex precision, interval/ball result types and residue-field maps with positive and negative inference. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
