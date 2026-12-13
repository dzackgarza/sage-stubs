# Tasks: Arithmetic groups, Hecke modules and modular symbols

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 015, 011, 017 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Hecke category, arithmetic groups and characters: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/hecke_modules.py`
  - `modular/arithgroup/arithgroup_element.pyx`
  - `modular/arithgroup/arithgroup_generic.py`
  - `modular/arithgroup/arithgroup_perm.py`
  - `modular/arithgroup/congroup.pyx`
  - `modular/arithgroup/congroup_gamma.py`
  - `modular/arithgroup/congroup_gamma0.py`
  - `modular/arithgroup/congroup_gamma1.py`
  - `modular/arithgroup/congroup_gammaH.py`
  - `modular/arithgroup/congroup_generic.py`
  - `modular/arithgroup/congroup_sl2z.py`
  - `sage-stubs/modular/arithgroup/congruence_subgroup.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `modular/arithgroup/farey_symbol.pyx`
  - `modular/congroup.py`
  - `modular/congroup_element.py`
  - `modular/cusps.py` — 573ead7 changed `sage-stubs/modular/cusps.pyi`. Re-derive widened signatures from the pinned source.
  - `modular/cusps_nf.py`
  - `modular/dirichlet.py`
  - `modular/hecke/algebra.py`
  - `modular/hecke/ambient_module.py`
  - `modular/hecke/degenmap.py`
  - `modular/hecke/element.py`
  - `modular/hecke/hecke_operator.py`
  - `modular/hecke/homspace.py`
  - `modular/hecke/module.py` — 573ead7 changed `sage-stubs/modular/hecke/module.pyi`. Re-derive widened signatures from the pinned source.
  - `modular/hecke/morphism.py`
  - `modular/hecke/submodule.py`

- [ ] T002 [US1] Complete Modular symbols: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `modular/modsym/ambient.py`
  - `modular/modsym/apply.pyx`
  - `modular/modsym/boundary.py`
  - `modular/modsym/element.py`
  - `modular/modsym/g1list.py`
  - `modular/modsym/ghlist.py`
  - `modular/modsym/hecke_operator.py`
  - `modular/modsym/heilbronn.pyx`
  - `modular/modsym/manin_symbol.pyx`
  - `modular/modsym/manin_symbol_list.py`
  - `modular/modsym/modsym.py`
  - `modular/modsym/modular_symbols.py`
  - `modular/modsym/p1list.pyx`
  - `modular/modsym/p1list_nf.py`
  - `modular/modsym/relation_matrix.py`
  - `modular/modsym/relation_matrix_pyx.pyx`
  - `modular/modsym/space.py`
  - `modular/modsym/subspace.py`

## Phase 2: Feature acceptance

- [ ] T003 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Check character values, Hecke action on modular symbols, operators, duals and base-ring changes. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
