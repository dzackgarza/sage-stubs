# Tasks: Formal series, Tate algebras and asymptotic rings

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 010, 012 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Series and Tate interfaces: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/big_oh.py`
  - `rings/cfinite_sequence.py`
  - `rings/laurent_series_ring.py`
  - `rings/laurent_series_ring_element.pyx`
  - `rings/lazy_series.py`
  - `rings/lazy_series_ring.py`
  - `rings/lazy_species.py`
  - `rings/multi_power_series_ring.py`
  - `rings/multi_power_series_ring_element.py`
  - `rings/power_series_mpoly.pyx`
  - `rings/power_series_pari.pyx`
  - `rings/power_series_poly.pyx`
  - `rings/power_series_ring.py`
  - `rings/power_series_ring_element.pyx`
  - `rings/puiseux_series_ring.py`
  - `rings/puiseux_series_ring_element.pyx`
  - `rings/species.py`
  - `rings/tate_algebra.py`
  - `rings/tate_algebra_element.pyx`
  - `rings/tate_algebra_ideal.pyx`

- [ ] T002 [US1] Complete Asymptotic rings and growth groups: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `rings/asymptotic/asymptotic_expansion_generators.py`
  - `rings/asymptotic/asymptotic_ring.py`
  - `rings/asymptotic/asymptotics_multivariate_generating_functions.py`
  - `rings/asymptotic/growth_group.py`
  - `rings/asymptotic/growth_group_cartesian.py`
  - `rings/asymptotic/misc.py`
  - `rings/asymptotic/term_monoid.py`

## Phase 2: Feature acceptance

- [ ] T003 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Use typing-tests/asymptotic_factory_* and asymptotic_fraction_*; test series truncation and substitution, coefficient changes, exact vs truncated results. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
