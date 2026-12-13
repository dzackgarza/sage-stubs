# Tasks: Symbolic expression and function kernel

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 003, 007, 005 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Symbolic source subtree: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `symbolic/assumptions.py`
  - `symbolic/callable.py`
  - `sage-stubs/symbolic/comparison_impl.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `symbolic/complexity_measures.py`
  - `symbolic/constants.py`
  - `sage-stubs/symbolic/constants_c_impl.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `symbolic/expression.pyx` — 573ead7 changed `sage-stubs/symbolic/expression.pyi`. Re-derive widened signatures from the pinned source.
  - `symbolic/expression_conversion_algebraic.py`
  - `symbolic/expression_conversion_sympy.py`
  - `symbolic/expression_conversions.py`
  - `symbolic/function.pyx`
  - `symbolic/function_factory.py`
  - `sage-stubs/symbolic/getitem_impl.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `symbolic/integration/external.py`
  - `symbolic/integration/integral.py`
  - `symbolic/maxima_wrapper.py`
  - `symbolic/operators.py`
  - `sage-stubs/symbolic/pynac_constant_impl.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `sage-stubs/symbolic/pynac_function_impl.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `symbolic/random_tests.py`
  - `symbolic/relation.py`
  - `symbolic/ring.pyx`
  - `sage-stubs/symbolic/series_impl.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `symbolic/subring.py`
  - `symbolic/symbols.py`
  - `sage-stubs/symbolic/symengine.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `symbolic/units.py`

## Phase 2: Feature acceptance

- [ ] T002 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test the symbolic ring and expression constructor, variable substitution, callable symbolic functions and numeric evaluation, including typed symbolic vector consumers. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
