# Tasks: Polynomial parent, element, ideal and constructor kernel

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 003, 004 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Generic univariate interfaces: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/polynomial/commutative_polynomial.pyx`
  - `rings/polynomial/ideal.py`
  - `rings/polynomial/polynomial_element.pyx`
  - `rings/polynomial/polynomial_element_generic.py`
  - `rings/polynomial/polynomial_quotient_ring.py`
  - `rings/polynomial/polynomial_quotient_ring_element.py`
  - `rings/polynomial/polynomial_ring.py`
  - `rings/polynomial/polynomial_ring_constructor.py`
  - `rings/polynomial/polynomial_ring_homomorphism.pyx`

- [ ] T002 [US1] Complete Generic multivariate interfaces: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/polynomial/flatten.py`
  - `rings/polynomial/multi_polynomial.pyx`
  - `rings/polynomial/multi_polynomial_element.py`
  - `rings/polynomial/multi_polynomial_ideal.py`
  - `rings/polynomial/multi_polynomial_ring.py`
  - `rings/polynomial/multi_polynomial_ring_base.pyx`
  - `rings/polynomial/multi_polynomial_sequence.py`
  - `rings/polynomial/polydict.pyx`
  - `rings/polynomial/term_order.py`

- [ ] T003 [US1] Complete Laurent and shared monomial types: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/monomials.py`
  - `rings/polynomial/laurent_polynomial.pyx`
  - `rings/polynomial/laurent_polynomial_ideal.py`
  - `rings/polynomial/laurent_polynomial_mpair.pyx`
  - `rings/polynomial/laurent_polynomial_ring.py`
  - `rings/polynomial/laurent_polynomial_ring_base.py`

## Phase 2: Feature acceptance

- [ ] T004 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Check polynomial construction over ZZ and QQ, coefficients, evaluation over a different domain, univariate/multivariate distinction, quotient and ring map endpoints; use native runtime checks for dispatch. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
