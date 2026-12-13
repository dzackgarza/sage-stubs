# Tasks: Ring, field, ideal and scalar kernel

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 001, 002 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Ring category lattice: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/commutative_ring_ideals.py`
  - `categories/commutative_rings.py`
  - `categories/dedekind_domains.py`
  - `categories/division_rings.py`
  - `categories/domains.py`
  - `categories/euclidean_domains.py`
  - `categories/fields.py`
  - `categories/gcd_domains.py`
  - `categories/integral_domains.py`
  - `categories/noetherian_rings.py`
  - `categories/principal_ideal_domains.py`
  - `categories/quotient_fields.py`
  - `sage-stubs/categories/ring_ideals.pyi` — historical exemption; validate existing exported stub (`categories/ring_ideals.py`)
  - `categories/rings.py` — 573ead7 changed `sage-stubs/categories/rings.pyi`. Re-derive widened signatures from the pinned source.
  - `categories/rngs.py`
  - `categories/semirings.py`
  - `categories/unique_factorization_domains.py`

- [ ] T002 [US1] Complete Ring and scalar interfaces (1/3: rings/abc … rings/ring_extension_homset): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/abc.pyx`
  - `rings/commutative_algebra.py`
  - `rings/derivation.py`
  - `rings/fraction_field.py`
  - `rings/fraction_field_element.pyx`
  - `rings/generic.py`
  - `rings/homset.py`
  - `rings/ideal.py`
  - `rings/ideal_monoid.py`
  - `rings/infinity.py`
  - `rings/integer.pyx`
  - `rings/integer_ring.pyx` — 573ead7 changed `sage-stubs/rings/integer_ring.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/localization.py`
  - `rings/morphism.pyx`
  - `rings/noncommutative_ideals.pyx`
  - `rings/numbers_abc.py`
  - `rings/quotient_ring.py`
  - `rings/quotient_ring_element.py`
  - `rings/rational.pyx`
  - `rings/rational_field.py` — 573ead7 changed `sage-stubs/rings/rational_field.pyi`. Re-derive widened signatures from the pinned source.
  - `rings/ring.pyx`
  - `rings/ring_extension.pyx`
  - `rings/ring_extension_conversion.pyx`
  - `rings/ring_extension_element.pyx`
  - `rings/ring_extension_homset.py`

- [ ] T003 [US1] Complete Ring and scalar interfaces (2/3: rings/ring_extension_morphism … rings/ring_extension_morphism): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/ring_extension_morphism.pyx`

- [ ] T004 [US1] Complete Ring and scalar interfaces (3/3: rings/semirings/all … rings/semirings/tropical_variety): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/rings/semirings/all.pyi` — excluded/re-export source; validate runtime export (`rings/semirings/all.py`)
  - `rings/semirings/non_negative_integer_semiring.py`
  - `rings/semirings/tropical_matrix.py`
  - `rings/semirings/tropical_mpolynomial.py`
  - `rings/semirings/tropical_polynomial.py`
  - `rings/semirings/tropical_semiring.pyx`
  - `rings/semirings/tropical_variety.py`

- [ ] T005 [US1] Complete Arithmetic and enumeration boundaries: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/arith/all.pyi` — excluded/re-export source; validate runtime export (`arith/all.py`)
  - `arith/functions.pyx`
  - `arith/misc.py`
  - `arith/multi_modular.pyx`
  - `arith/numerical_approx.pyx`
  - `arith/power.pyx`
  - `arith/rational_reconstruction.pyx`
  - `arith/srange.pyx`
  - `rings/bernmm.pyx`
  - `rings/bernoulli_mod_p.pyx`
  - `rings/continued_fraction.py`
  - `rings/continued_fraction_gosper.py`
  - `rings/factorint.pyx`
  - `rings/factorint_flint.pyx`
  - `rings/factorint_pari.pyx`
  - `rings/fast_arith.pyx`
  - `sets/integer_range.py`
  - `sets/non_negative_integers.py`
  - `sets/positive_integers.py`
  - `sets/primes.py`

## Phase 2: Feature acceptance

- [ ] T006 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Reuse typing_tests/ring_kernel/parents_and_homomorphisms.py and scripts/check_ring_kernel.py; test integer/rational construction, ZZ→QQ, ideals/quotients, fraction inclusion, morphism endpoints and mixed arithmetic with distinct input and result types. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
