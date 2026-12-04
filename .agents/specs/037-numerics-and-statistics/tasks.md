# Tasks: Numerical mathematics, probability and statistics

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 009, 034 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Numerical mathematics: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `numerical/backends/cvxopt_backend.pyx`
  - `numerical/backends/cvxopt_sdp_backend.pyx`
  - `numerical/backends/cvxpy_backend.pyx`
  - `numerical/backends/generic_backend.pyx`
  - `numerical/backends/generic_sdp_backend.pyx`
  - `numerical/backends/glpk_backend.pyx`
  - `numerical/backends/glpk_exact_backend.pyx`
  - `numerical/backends/glpk_graph_backend.pyx`
  - `numerical/backends/highs_backend.pyx`
  - `numerical/backends/interactivelp_backend.pyx`
  - `numerical/backends/logging_backend.py`
  - `numerical/backends/matrix_sdp_backend.pyx`
  - `numerical/backends/ppl_backend.pyx`
  - `numerical/backends/scip_backend.pyx`
  - `numerical/gauss_legendre.pyx`
  - `numerical/interactive_simplex_method.py`
  - `numerical/knapsack.py`
  - `numerical/linear_functions.pyx`
  - `numerical/linear_tensor.py`
  - `numerical/linear_tensor_constraints.py`
  - `numerical/linear_tensor_element.pyx`
  - `numerical/mip.pyx`
  - `numerical/optimize.py`
  - `numerical/sdp.pyx`

- [ ] T002 [US1] Complete Probability, statistics and L-functions: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `lfunctions/dokchitser.py`
  - `lfunctions/lcalc.py`
  - `lfunctions/pari.py`
  - `lfunctions/sympow.py`
  - `lfunctions/zero_sums.pyx`
  - `probability/probability_distribution.pyx`
  - `probability/random_variable.py`
  - `stats/basic_stats.py`
  - `stats/distributions/catalog.py`
  - `stats/distributions/discrete_gaussian_integer.pyx`
  - `stats/distributions/discrete_gaussian_lattice.py`
  - `stats/distributions/discrete_gaussian_polynomial.py`
  - `stats/hmm/chmm.pyx`
  - `stats/hmm/distributions.pyx`
  - `stats/hmm/hmm.pyx`
  - `stats/hmm/util.pyx`
  - `stats/intlist.pyx`
  - `stats/r.py`
  - `stats/time_series.pyx`

## Phase 2: Feature acceptance

- [ ] T003 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Check optimization variables and constraints, numerical solutions, sampling, matrix results, probability distributions and estimators. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
