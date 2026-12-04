# Tasks: Calculus and special functions

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 008 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Calculus and functions (1/3: calculus/calculus … calculus/var): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `calculus/calculus.py`
  - `calculus/desolvers.py`
  - `calculus/expr.py`
  - `calculus/functional.py`
  - `calculus/functions.py`
  - `calculus/integration.pyx`
  - `calculus/interpolation.pyx`
  - `calculus/interpolators.pyx`
  - `calculus/ode.pyx`
  - `calculus/predefined.py`
  - `calculus/riemann.pyx`
  - `calculus/var.pyx`

- [ ] T002 [US1] Complete Calculus and functions (2/3: calculus/transforms/dft … calculus/transforms/fft): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `calculus/transforms/dft.py`
  - `calculus/transforms/dwt.pyx`
  - `calculus/transforms/fft.pyx`

- [ ] T003 [US1] Complete Calculus and functions (3/3: functions/airy … functions/wigner): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `functions/airy.py`
  - `functions/bessel.py`
  - `functions/error.py`
  - `functions/exp_integral.py`
  - `functions/gamma.py`
  - `functions/generalized.py`
  - `functions/hyperbolic.py`
  - `functions/hypergeometric.py`
  - `functions/hypergeometric_algebraic.py` — missing stub at baseline
  - `functions/hypergeometric_parameters.py` — missing stub at baseline
  - `functions/jacobi.py`
  - `functions/log.py`
  - `functions/min_max.py`
  - `functions/orthogonal_polys.py`
  - `functions/other.py`
  - `functions/piecewise.py`
  - `functions/prime_pi.pyx`
  - `functions/special.py`
  - `functions/spike_function.py`
  - `functions/transcendental.py`
  - `functions/trig.py`
  - `functions/wigner.py`

## Phase 2: Feature acceptance

- [ ] T004 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Check symbolic substitution, differentiation, callable expressions, symbolic-to-numeric conversion and solver return forms; avoid blanket Self where a result changes domain. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
