# Tasks: Categorical kernel: parents, elements, maps and coercion

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: — complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is one commit. A module task is complete when its stub meets the Acceptance section below for that module; a group acceptance task is complete when the group's contracts pass and the full-tree comparison shows no new error. The scaffolding tasks T000b, T000c, T000e, T000d and T000f land before implementation. The planner owns [runtime reconciliation](reconciliation/tasks.md) independently under constitution IV. Tasks are ordered as listed. `structure/element.pyx` and `structure/parent.pyx` are mutually recursive: their two tasks land in one commit.

## Acceptance

Every module task:

1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.
2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.
3. `just check-file` passes on the stub, and the commit and push hooks pass: each stub the commit touches passes ruff and `check_stubs.py` and has no more strict mypy errors than at 8e19151 (justfile `_outgoing-contracts`).
4. Every file of `design/contracts-passing-8e19151.txt` (the files that passed both analyzers at the baseline) still passes, checked by the commit hook in one mypy and one basedpyright run over the whole list, and so does the group's contract file once its group acceptance task has created it. Upstream Sage's own annotations and `.pyi` files at the pin are a reference, not the specification (owner, 2026-12-10).

Repair tasks: every file of the task's literal list passes the commit and push hooks as in module item 3, and its conflict is resolved from that module's source (spec FR-008).

Every group acceptance task:

1. The group's static contract file passes `just test-file` (mypy and basedpyright). It holds the cases of spec.md's relationship table and negative list that the task names, the positive cases with `assert_type`, and the negative cases as lines that must fail, marked `# type: ignore[CODE]  # pyright: ignore[RULE]`; both analyzers report an unused ignore when such a line stops failing (the convention of typeshed's `test_cases`).
2. Every file of `design/contracts-passing-8e19151.txt` still passes `just test-file`. Full-tree comparison, run once per group attempt by the commit hook (`just _group-acceptance`): no file's mypy error count is above its count at 8e19151 (`design/mypy-baseline-8e19151.json`; totals then: mypy 2046, 1249 of them `[override]`), and basedpyright reports no error beyond its baseline file `design/basedpyright-baseline-8e19151.json` (`--baselinefile`; 8059 errors). A file that exceeds its count gets a planner-written repair task in this group before the group task is retried.

## Scaffolding (planner, before implementation)

### Unit 1: T000b
Paths: .agents/specs/001-categorical-kernel/design/contracts-passing-8e19151.txt, .agents/specs/001-categorical-kernel/design/mypy-baseline-8e19151.json, .agents/specs/001-categorical-kernel/design/basedpyright-baseline-8e19151.json

- [x] T000b Write `design/contracts-passing-8e19151.txt` (the static contract files, `.py` in `typing_tests/` and `typing-tests/`, that pass `just test-file`'s mypy and basedpyright at 8e19151) and `design/mypy-baseline-8e19151.json` (per-file strict mypy error counts of the tree at 8e19151, by `just test-ci mypy`'s command) and `design/basedpyright-baseline-8e19151.json` (basedpyright `--writebaseline` on that tree, by `just test-ci basedpyright`'s command). Acceptance: the mypy file's counts sum to 2046, and basedpyright with `--baselinefile design/basedpyright-baseline-8e19151.json` reports no error on the 8e19151 tree (the baseline file holds 8075 entries against the 8059 errors of `--outputjson`, measured 2026-12-10 with basedpyright 1.40.2).
### Unit 2: T000c
Paths: justfile, scripts/check_guardrails.py

- [x] T000c Permit tooling changes only for native planner units that declare them in the committed plan. Keep the guard against tooling changes in stub units. `just test-file` checks a static contract file with basedpyright as well as mypy, and a private recipe `_group-acceptance` runs the comparison of group item 2 against the two baselines; `test-commit` runs every file of `design/contracts-passing-8e19151.txt` in one mypy and one basedpyright run on each commit, and runs `_group-acceptance` when the staged `.agents/specs/001-categorical-kernel/tasks.md` change checks a group acceptance task (T007, T019, T035, T056, T077, T078). Acceptance: `just test-file typing_tests/category_kernel/homset.py` reports both analyzers; `_group-acceptance` passes on the tree at 8e19151, and on the tree at this task (whose `.pyi` files equal 9c13b13's) it fails and lists, for mypy, exactly the files above their baseline count (design.md, "Starting state of the delivery": 58 at 9c13b13) and, for basedpyright, exactly the files with an error that `design/basedpyright-baseline-8e19151.json` does not match. The planner writes repair tasks for those files into the first group before T007.
### Unit 3: T000e
Paths: justfile

- [x] T000e The push hook `_outgoing-contracts` rejects a touched stub only when the hook's strict mypy command reports more errors for it than the same command reports for that file in the tree at 8e19151 (a file absent there: zero) (owner decision 2026-12-10). Acceptance: a commit touching a stub at its baseline count pushes; one that adds an error is rejected.
### Unit 4: T000d
Paths: .github/workflows/sage-reconciliation.yml

- [x] T000d A CI workflow `sage-reconciliation.yml` runs, in `ghcr.io/dzackgarza/sage:develop`, `mypy.stubtest` over the 001 modules with `design/stubtest-allowlist-001.txt` and every `typing-tests/*_runtime.sage` witness, on each push to main and on each published image. It never gates a task. Acceptance: triggered on push to main, daily by schedule (which also picks up a newly published image), and by `workflow_dispatch`.
### Unit 5: T000f
Paths: .agents/specs/**/tasks.md

- [x] T000f The planner adds to each owning feature's tasks.md the note that 573ead7 changed the module's stub and that its widened signatures are re-derived from source, for each path of `design/573ead7-outside-001.txt`. Acceptance: each of the 52 paths is named in its owning feature's task.

## Tooling

### Unit 7: T000
Paths: scripts/stub_coverage.py

- [x] T000 [US1] `scripts/stub_coverage.py`: `load_exempt` reads only the exemption sections of `.agents/phases/phase-01-exempt.md`, not the bullets under "In-scope missing (not exempt)"; `just coverage` then counts `categories/poor_man_map` as an in-scope module with a stub (covered), not as exempt.

## Group: Object and owner graph

Group contracts: `typing_tests/category_kernel/parent_element.py`.

### Unit 8: T001
Paths: sage-stubs/structure/category_object.pyi

- [ ] T001 [US1] `structure/category_object.pyx`
### Unit 9: T002, T003
Paths: sage-stubs/structure/element.pyi, sage-stubs/structure/parent.pyi

- [ ] T002 [US1] `structure/element.pyx`
- [ ] T003 [US1] `structure/parent.pyx`
### Unit 10: T004
Paths: sage-stubs/structure/element_wrapper.pyi

- [ ] T004 [US1] `structure/element_wrapper.pyx`
### Unit 11: T005
Paths: sage-stubs/structure/parent_gens.pyi

- [ ] T005 [US1] `structure/parent_gens.pyx`
### Unit 12: T006
Paths: sage-stubs/structure/sage_object.pyi

- [ ] T006 [US1] `structure/sage_object.pyx`
### Unit 12a: T006a
Paths: sage-stubs/categories/category.pyi, sage-stubs/categories/homset.pyi, sage-stubs/categories/map.pyi, sage-stubs/misc/bindable_class.pyi, sage-stubs/structure/element.pyi
- [ ] T006a Repair the conflicts above the 8e19151 baseline in 001-categorical-kernel for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12b: T006b
Paths: sage-stubs/categories/enumerated_sets.pyi, sage-stubs/monoids/free_monoid_element.pyi, sage-stubs/sets/disjoint_union_enumerated_sets.pyi
- [ ] T006b Repair the conflicts above the 8e19151 baseline in 002-sets-and-algebraic-categories for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12c: T006c
Paths: sage-stubs/rings/fraction_field_element.pyi, sage-stubs/rings/integer.pyi, sage-stubs/rings/noncommutative_ideals.pyi, sage-stubs/rings/rational.pyi, sage-stubs/rings/ring.pyi, sage-stubs/rings/ring_extension.pyi
- [ ] T006c Repair the conflicts above the 8e19151 baseline in 003-ring-kernel for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12d: T006d
Paths: sage-stubs/libs/gap/libgap.pyi
- [ ] T006d Repair the conflicts above the 8e19151 baseline in 004-native-boundaries for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12e: T006e
Paths: sage-stubs/rings/polynomial/laurent_polynomial_ideal.pyi, sage-stubs/rings/polynomial/laurent_polynomial_mpair.pyi, sage-stubs/rings/polynomial/multi_polynomial_element.pyi, sage-stubs/rings/polynomial/polynomial_element.pyi, sage-stubs/rings/polynomial/polynomial_element_generic.pyi
- [ ] T006e Repair the conflicts above the 8e19151 baseline in 005-polynomial-kernel for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12f: T006f
Paths: sage-stubs/categories/filtered_modules.pyi, sage-stubs/categories/modules_with_several_realizations.pyi, sage-stubs/matrix/matrix1.pyi, sage-stubs/matrix/matrix2.pyi, sage-stubs/matrix/matrix_space.pyi, sage-stubs/modules/free_module.pyi, sage-stubs/modules/free_module_element.pyi
- [ ] T006f Repair the conflicts above the 8e19151 baseline in 006-module-matrix-kernel for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12g: T006g
Paths: sage-stubs/rings/complex_double.pyi, sage-stubs/rings/finite_rings/integer_mod_ring.pyi, sage-stubs/rings/finite_rings/residue_field.pyi
- [ ] T006g Repair the conflicts above the 8e19151 baseline in 007-finite-and-real-fields for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12h: T006h
Paths: sage-stubs/symbolic/expression.pyi
- [ ] T006h Repair the conflicts above the 8e19151 baseline in 008-symbolic-kernel for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12i: T006i
Paths: sage-stubs/matrix/matrix_integer_dense.pyi
- [ ] T006i Repair the conflicts above the 8e19151 baseline in 009-matrix-vector-backends for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12j: T006j
Paths: sage-stubs/modules/ore_module.pyi, sage-stubs/rings/polynomial/infinite_polynomial_element.pyi, sage-stubs/rings/polynomial/multi_polynomial_libsingular.pyi, sage-stubs/rings/polynomial/plural.pyi
- [ ] T006j Repair the conflicts above the 8e19151 baseline in 010-polynomial-backends for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12k: T006k
Paths: sage-stubs/categories/number_fields.pyi, sage-stubs/rings/number_field/number_field_element.pyi, sage-stubs/rings/number_field/number_field_ideal.pyi, sage-stubs/rings/number_field/order.pyi, sage-stubs/rings/universal_cyclotomic_field.pyi
- [ ] T006k Repair the conflicts above the 8e19151 baseline in 011-number-fields for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12l: T006l
Paths: sage-stubs/rings/asymptotic/asymptotic_ring.pyi
- [ ] T006l Repair the conflicts above the 8e19151 baseline in 013-series-and-asymptotics for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12m: T006m
Paths: sage-stubs/rings/fraction_field_FpT.pyi, sage-stubs/rings/function_field/drinfeld_modules/drinfeld_module.pyi, sage-stubs/rings/function_field/element.pyi, sage-stubs/rings/function_field/function_field_polymod.pyi, sage-stubs/rings/function_field/function_field_rational.pyi
- [ ] T006m Repair the conflicts above the 8e19151 baseline in 014-function-fields for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12n: T006n
Paths: sage-stubs/modules/fg_pid/fgp_module.pyi, sage-stubs/modules/filtered_vector_space.pyi, sage-stubs/modules/multi_filtered_vector_space.pyi, sage-stubs/tensor/modules/finite_rank_free_module.pyi, sage-stubs/tensor/modules/free_module_automorphism.pyi, sage-stubs/tensor/modules/free_module_basis.pyi
- [ ] T006n Repair the conflicts above the 8e19151 baseline in 015-presented-modules-and-forms for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12o: T006o
Paths: sage-stubs/algebras/clifford_algebra.pyi, sage-stubs/algebras/finite_dimensional_algebras/finite_dimensional_algebra.pyi, sage-stubs/algebras/free_algebra.pyi, sage-stubs/algebras/free_algebra_element.pyi, sage-stubs/categories/algebras_with_several_realizations.pyi
- [ ] T006o Repair the conflicts above the 8e19151 baseline in 018-algebra-categories-and-core for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12p: T006p
Paths: sage-stubs/categories/weyl_groups.pyi
- [ ] T006p Repair the conflicts above the 8e19151 baseline in 020-root-systems for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12q: T006q
Paths: sage-stubs/algebras/askey_wilson.pyi, sage-stubs/algebras/weyl_algebra.pyi
- [ ] T006q Repair the conflicts above the 8e19151 baseline in 023-specialized-algebras for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12r: T006r
Paths: sage-stubs/combinat/crystals/affinization.pyi, sage-stubs/combinat/crystals/direct_sum.pyi
- [ ] T006r Repair the conflicts above the 8e19151 baseline in 024-crystals-and-combinatorics for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12s: T006s
Paths: sage-stubs/combinat/affine_permutation.pyi, sage-stubs/combinat/tamari_blossoming_tree.pyi
- [ ] T006s Repair the conflicts above the 8e19151 baseline in 025-designs-and-combinatorial-algorithms for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12t: T006t
Paths: sage-stubs/homology/chain_complex_morphism.pyi, sage-stubs/homology/hochschild_complex.pyi, sage-stubs/homology/homology_vector_space_with_basis.pyi
- [ ] T006t Repair the conflicts above the 8e19151 baseline in 027-homology-and-topology for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12u: T006u
Paths: sage-stubs/geometry/polyhedron/base0.pyi, sage-stubs/geometry/polyhedron/parent.pyi, sage-stubs/geometry/toric_lattice.pyi, sage-stubs/geometry/toric_lattice_element.pyi
- [ ] T006u Repair the conflicts above the 8e19151 baseline in 028-convex-and-lattice-geometry for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12v: T006v
Paths: sage-stubs/modular/hecke/hecke_operator.pyi
- [ ] T006v Repair the conflicts above the 8e19151 baseline in 032-hecke-and-modular-symbols for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 12w: T006w
Paths: sage-stubs/manifolds/differentiable/tensorfield.pyi, sage-stubs/manifolds/differentiable/tensorfield_paral.pyi
- [ ] T006w Repair the conflicts above the 8e19151 baseline in 035-manifolds for the listed paths under FR-008. Derive the affected signatures from source and retain the existing consumer relationships.

### Unit 13: T007
Paths: typing_tests/category_kernel/parent_element.py

- [ ] T007 [US1] Group acceptance for Object and owner graph: add the cases of spec.md for `isinstance(x, Element)`, the element arithmetic rows, `ZZ(3).no_such_method`, `ZZ.no_such_method`, `x.parent().zero()`, `x + 0.5`, `P(x)`, the construction from an unsupported input type, `e.parent()` and `B.coerce_map_from(A)` to `typing_tests/category_kernel/parent_element.py`; it passes, and the full-tree comparison of the Acceptance section shows no new error.

## Group: Category and dynamic method providers

Group contracts: `typing_tests/category_kernel/categories.py`.

### Unit 14: T008
Paths: sage-stubs/categories/basic.pyi, .agents/phases/phase-01-exempt.md

- [ ] T008 [US1] `sage-stubs/categories/basic.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`categories/basic.py`)
### Unit 15: T009
Paths: sage-stubs/categories/category.pyi

- [ ] T009 [US1] `categories/category.py`
### Unit 16: T010
Paths: sage-stubs/categories/category_cy_helper.pyi, .agents/phases/phase-01-exempt.md

- [ ] T010 [US1] `sage-stubs/categories/category_cy_helper.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`categories/category_cy_helper.pyx`)
### Unit 17: T011
Paths: sage-stubs/categories/category_singleton.pyi

- [ ] T011 [US1] `categories/category_singleton.pyx`
### Unit 18: T012
Paths: sage-stubs/categories/category_types.pyi

- [ ] T012 [US1] `categories/category_types.py`
### Unit 19: T013
Paths: sage-stubs/categories/category_with_axiom.pyi

- [ ] T013 [US1] `categories/category_with_axiom.py`
### Unit 20: T014
Paths: sage-stubs/categories/objects.pyi

- [ ] T014 [US1] `categories/objects.py`
### Unit 21: T015
Paths: sage-stubs/categories/primer.pyi, .agents/phases/phase-01-exempt.md

- [ ] T015 [US1] `sage-stubs/categories/primer.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`categories/primer.py`)
### Unit 22: T016
Paths: sage-stubs/structure/dynamic_class.pyi

- [ ] T016 [US1] `structure/dynamic_class.py`
### Unit 23: T017
Paths: sage-stubs/structure/factory.pyi

- [ ] T017 [US1] `structure/factory.pyx`
### Unit 24: T018
Paths: sage-stubs/structure/unique_representation.pyi

- [ ] T018 [US1] `structure/unique_representation.py`
### Unit 25: T019
Paths: typing_tests/category_kernel/categories.py

- [ ] T019 [US1] Group acceptance for Category and dynamic method providers: add the cases of spec.md for `C.parent_class`, `C.element_class` and `dynamic_class` to `typing_tests/category_kernel/categories.py`; it passes, and the full-tree comparison of the Acceptance section shows no new error.

## Group: Maps, homsets, functors and coercion

Group contracts: `typing_tests/category_kernel/homset.py`.

### Unit 26: T020
Paths: sage-stubs/categories/action.pyi

- [ ] T020 [US1] `categories/action.pyx`
### Unit 27: T021
Paths: sage-stubs/categories/coercion_methods.pyi, .agents/phases/phase-01-exempt.md

- [ ] T021 [US1] `sage-stubs/categories/coercion_methods.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`categories/coercion_methods.pyx`)
### Unit 28: T022
Paths: sage-stubs/categories/covariant_functorial_construction.pyi

- [ ] T022 [US1] `categories/covariant_functorial_construction.py`
### Unit 29: T023
Paths: sage-stubs/categories/functor.pyi

- [ ] T023 [US1] `categories/functor.pyx`
### Unit 30: T024
Paths: sage-stubs/categories/homset.pyi

- [ ] T024 [US1] `categories/homset.py`
### Unit 31: T025
Paths: sage-stubs/categories/homsets.pyi

- [ ] T025 [US1] `categories/homsets.py`
### Unit 32: T026
Paths: sage-stubs/categories/map.pyi

- [ ] T026 [US1] `categories/map.pyx`
### Unit 33: T027
Paths: sage-stubs/categories/morphism.pyi

- [ ] T027 [US1] `categories/morphism.pyx`
### Unit 34: T028
Paths: sage-stubs/categories/poor_man_map.pyi

- [ ] T028 [US1] `categories/poor_man_map.py`
### Unit 35: T029
Paths: sage-stubs/categories/pushout.pyi

- [ ] T029 [US1] `categories/pushout.py`
### Unit 36: T030
Paths: sage-stubs/structure/coerce.pyi

- [ ] T030 [US1] `structure/coerce.pyx`
### Unit 37: T031
Paths: sage-stubs/structure/coerce_actions.pyi

- [ ] T031 [US1] `structure/coerce_actions.pyx`
### Unit 38: T032
Paths: sage-stubs/structure/coerce_dict.pyi

- [ ] T032 [US1] `structure/coerce_dict.pyx`
### Unit 39: T033
Paths: sage-stubs/structure/coerce_exceptions.pyi

- [ ] T033 [US1] `structure/coerce_exceptions.py`
### Unit 40: T034
Paths: sage-stubs/structure/coerce_maps.pyi

- [ ] T034 [US1] `structure/coerce_maps.pyx`
### Unit 41: T035
Paths: typing_tests/category_kernel/homset.py

- [ ] T035 [US1] Group acceptance for Maps, homsets, functors and coercion: add the cases of spec.md for `Hom(ZZ, ZZ)`, `f(y)`, `g * f`, `n * m`, `m * m`, `f.post_compose(g)` and the unchecked `coerce_map_from` result to `typing_tests/category_kernel/homset.py`; it passes, and the full-tree comparison of the Acceptance section shows no new error.

## Group: Kernel decorators and Cython support

Group contracts: `typing_tests/category_kernel/decorators.py`.

### Unit 42: T036
Paths: sage-stubs/cpython/atexit.pyi

- [ ] T036 [US1] Remove `sage-stubs/cpython/atexit.pyi`: the pinned source has no `cpython/atexit.pyx` (removed between 10.10.beta8 and 11.0.beta5) and no stub imports it.
### Unit 43: T037
Paths: sage-stubs/cpython/builtin_types.pyi, .agents/phases/phase-01-exempt.md

- [ ] T037 [US1] `sage-stubs/cpython/builtin_types.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`cpython/builtin_types.pyx`)
### Unit 44: T038
Paths: sage-stubs/cpython/cython_metaclass.pyi, .agents/phases/phase-01-exempt.md

- [ ] T038 [US1] `sage-stubs/cpython/cython_metaclass.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`cpython/cython_metaclass.pyx`)
### Unit 45: T039
Paths: sage-stubs/cpython/debug.pyi

- [ ] T039 [US1] `cpython/debug.pyx`
### Unit 46: T040
Paths: sage-stubs/cpython/dict_del_by_value.pyi, .agents/phases/phase-01-exempt.md

- [ ] T040 [US1] `sage-stubs/cpython/dict_del_by_value.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`cpython/dict_del_by_value.pyx`)
### Unit 47: T041
Paths: sage-stubs/cpython/getattr.pyi

- [ ] T041 [US1] `cpython/getattr.pyx`
### Unit 48: T042
Paths: sage-stubs/cpython/string.pyi, .agents/phases/phase-01-exempt.md

- [ ] T042 [US1] `sage-stubs/cpython/string.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`cpython/string.pyx`)
### Unit 49: T043
Paths: sage-stubs/cpython/type.pyi

- [ ] T043 [US1] `cpython/type.pyx`
### Unit 50: T044
Paths: sage-stubs/misc/abstract_method.pyi

- [ ] T044 [US1] `misc/abstract_method.py`
### Unit 51: T045
Paths: sage-stubs/misc/bindable_class.pyi

- [ ] T045 [US1] `misc/bindable_class.py`
### Unit 52: T046
Paths: sage-stubs/misc/c3.pyi

- [ ] T046 [US1] `misc/c3.pyx`
### Unit 53: T047
Paths: sage-stubs/misc/c3_controlled.pyi

- [ ] T047 [US1] `misc/c3_controlled.pyx`
### Unit 54: T048
Paths: sage-stubs/misc/cachefunc.pyi

- [ ] T048 [US1] `misc/cachefunc.pyx`
### Unit 55: T049
Paths: sage-stubs/misc/classcall_metaclass.pyi

- [ ] T049 [US1] `misc/classcall_metaclass.pyx`
### Unit 56: T050
Paths: sage-stubs/misc/decorators.pyi

- [ ] T050 [US1] `misc/decorators.py`
### Unit 57: T051
Paths: sage-stubs/misc/fast_methods.pyi

- [ ] T051 [US1] `misc/fast_methods.pyx`
### Unit 58: T052
Paths: sage-stubs/misc/lazy_attribute.pyi

- [ ] T052 [US1] `misc/lazy_attribute.pyx`
### Unit 59: T053
Paths: sage-stubs/misc/lazy_import.pyi

- [ ] T053 [US1] `misc/lazy_import.pyx`
### Unit 60: T054
Paths: sage-stubs/misc/lazy_import_cache.pyi, .agents/phases/phase-01-exempt.md

- [ ] T054 [US1] `sage-stubs/misc/lazy_import_cache.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`misc/lazy_import_cache.py`)
### Unit 61: T055
Paths: sage-stubs/misc/method_decorator.pyi, .agents/phases/phase-01-exempt.md

- [ ] T055 [US1] `sage-stubs/misc/method_decorator.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`misc/method_decorator.py`)
### Unit 62: T056
Paths: typing_tests/category_kernel/decorators.py

- [ ] T056 [US1] Group acceptance for Kernel decorators and Cython support: add the cases of spec.md for `@cached_method` (`C().m()` is `int` under strict mode) to `typing_tests/category_kernel/decorators.py`; it passes, and the full-tree comparison of the Acceptance section shows no new error.

## Group: Other structure primitives

Group contracts: `typing_tests/category_kernel/structure_primitives.py`.

### Unit 63: T057
Paths: sage-stubs/structure/debug_options.pyi, .agents/phases/phase-01-exempt.md

- [ ] T057 [US1] `sage-stubs/structure/debug_options.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/debug_options.pyx`)
### Unit 64: T058
Paths: sage-stubs/structure/factorization.pyi

- [ ] T058 [US1] `structure/factorization.py`
### Unit 65: T059
Paths: sage-stubs/structure/factorization_integer.pyi

- [ ] T059 [US1] `structure/factorization_integer.py`
### Unit 66: T060
Paths: sage-stubs/structure/formal_sum.pyi

- [ ] T060 [US1] `structure/formal_sum.py`
### Unit 67: T061
Paths: sage-stubs/structure/gens_py.pyi

- [ ] T061 [US1] `structure/gens_py.py`
### Unit 68: T062
Paths: sage-stubs/structure/global_options.pyi

- [ ] T062 [US1] `structure/global_options.py`
### Unit 69: T063
Paths: sage-stubs/structure/list_clone.pyi

- [ ] T063 [US1] `structure/list_clone.pyx`
### Unit 70: T064
Paths: sage-stubs/structure/list_clone_demo.pyi, .agents/phases/phase-01-exempt.md

- [ ] T064 [US1] `sage-stubs/structure/list_clone_demo.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/list_clone_demo.pyx`)
### Unit 71: T065
Paths: sage-stubs/structure/list_clone_timings.pyi, .agents/phases/phase-01-exempt.md

- [ ] T065 [US1] `sage-stubs/structure/list_clone_timings.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/list_clone_timings.py`)
### Unit 72: T066
Paths: sage-stubs/structure/list_clone_timings_cy.pyi, .agents/phases/phase-01-exempt.md

- [ ] T066 [US1] `sage-stubs/structure/list_clone_timings_cy.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/list_clone_timings_cy.pyx`)
### Unit 73: T067
Paths: sage-stubs/structure/mutability.pyi

- [ ] T067 [US1] `structure/mutability.pyx`
### Unit 74: T068
Paths: sage-stubs/structure/nonexact.pyi

- [ ] T068 [US1] `structure/nonexact.py`
### Unit 75: T071
Paths: sage-stubs/structure/proof/proof.pyi, .agents/phases/phase-01-exempt.md

- [ ] T071 [US1] `sage-stubs/structure/proof/proof.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/proof/proof.py`)
### Unit 76: T072
Paths: sage-stubs/structure/richcmp.pyi

- [ ] T072 [US1] `structure/richcmp.pyx`
### Unit 77: T073
Paths: sage-stubs/structure/sequence.pyi

- [ ] T073 [US1] `structure/sequence.py`
### Unit 78: T074
Paths: sage-stubs/structure/set_factories.pyi

- [ ] T074 [US1] `structure/set_factories.py`
### Unit 79: T075
Paths: sage-stubs/structure/set_factories_example.pyi, .agents/phases/phase-01-exempt.md

- [ ] T075 [US1] `sage-stubs/structure/set_factories_example.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/set_factories_example.py`)
### Unit 80: T076
Paths: sage-stubs/structure/support_view.pyi

- [ ] T076 [US1] `structure/support_view.py`
### Unit 81: T077
Paths: typing_tests/category_kernel/structure_primitives.py

- [ ] T077 [US1] Group acceptance for Other structure primitives: add the cases of spec.md for `UniqueFactory` (`F(*args)`) to `typing_tests/category_kernel/structure_primitives.py`; it passes, and the full-tree comparison of the Acceptance section shows no new error.

## Feature acceptance

### Unit 82: T078
Paths: typing_tests/category_kernel/**, scripts/check_category_kernel.py

- [ ] T078 Verify the complete feature: the scenarios of spec.md pass in both analyzers; `scripts/check_category_kernel.py` passes; the full-tree comparison shows no new error; the coverage report lists every in-scope module of this feature as covered and each remaining exemption of this feature (FR-006) as exempt.
