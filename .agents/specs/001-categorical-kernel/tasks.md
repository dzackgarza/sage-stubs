# Tasks: Categorical kernel: parents, elements, maps and coercion

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: — complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is one commit. A module task is complete when its stub meets the Acceptance section below for that module; a group acceptance task is complete when the group's contracts pass and the full-tree comparison shows no new error. The scaffolding tasks T000b, T000c, T000e, T000d, T000f and T000g land before every other task. Tasks are ordered as listed. `structure/element.pyx` and `structure/parent.pyx` are mutually recursive: their two tasks land in one commit.

## Acceptance

Every module task:

1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.
2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.
3. `just check-file` passes on the stub, and the commit and push hooks pass: each stub the commit touches passes ruff and `check_stubs.py` and has no more strict mypy errors than at 8e19151 (justfile `_outgoing-contracts`).
4. Every file of `design/contracts-passing-8e19151.txt` (13 static contract files today) still passes, checked by the commit hook in one mypy and one basedpyright run over the whole list, and so does the group's contract file once its group acceptance task has created it. Upstream Sage's own annotations and `.pyi` files at the pin are a reference, not the specification (owner, 2026-12-10).

Repair tasks: every file of the task's literal list passes the commit and push hooks as in module item 3, and its conflict is resolved from that module's source (spec FR-008).

Every group acceptance task:

1. The group's static contract file passes `just test-file` (mypy and basedpyright). It holds the cases of spec.md's relationship table and negative list that the task names, the positive cases with `assert_type`, and the negative cases as lines that must fail, marked `# type: ignore[CODE]  # pyright: ignore[RULE]`; both analyzers report an unused ignore when such a line stops failing (the convention of typeshed's `test_cases`).
2. Every file of `design/contracts-passing-8e19151.txt` still passes `just test-file`. Full-tree comparison, run once per group attempt by the commit hook (`just _group-acceptance`): no file's mypy error count is above its count at 8e19151 (`design/mypy-baseline-8e19151.json`; totals then: mypy 2046, 1249 of them `[override]`), and basedpyright reports no error beyond its baseline file `design/basedpyright-baseline-8e19151.json` (`--baselinefile`; 8059 errors). A file that exceeds its count gets a planner-written repair task in this group before the group task is retried.

## Scaffolding (planner, before implementation)

- [ ] T000b Write `design/contracts-passing-8e19151.txt` (the static contract files, `.py` in `typing_tests/` and `typing-tests/`, that pass `just test-file`'s mypy and basedpyright at 8e19151) and `design/mypy-baseline-8e19151.json` (per-file strict mypy error counts of the tree at 8e19151, by `just test-ci mypy`'s command) and `design/basedpyright-baseline-8e19151.json` (basedpyright `--writebaseline` on that tree, by `just test-ci basedpyright`'s command). Acceptance: the mypy file's counts sum to 2046, and basedpyright with `--baselinefile design/basedpyright-baseline-8e19151.json` reports no error on the 8e19151 tree (the baseline file holds 8075 entries against the 8059 errors of `--outputjson`, measured 2026-12-10 with basedpyright 1.40.2).
- [ ] T000c `just test-file` checks a static contract file with basedpyright as well as mypy, and a private recipe `_group-acceptance` runs the comparison of group item 2 against the two baselines; `test-commit` runs every file of `design/contracts-passing-8e19151.txt` in one mypy and one basedpyright run on each commit, and runs `_group-acceptance` when the staged `.agents/specs/001-categorical-kernel/tasks.md` change checks a group acceptance task (T007, T019, T035, T056, T077, T078). Acceptance: `just test-file typing_tests/category_kernel/homset.py` reports both analyzers; `_group-acceptance` passes on the tree at 8e19151, and on the tree at this task (whose `.pyi` files equal 9c13b13's) it fails and lists, for mypy, exactly the files above their baseline count (design.md, "Starting state of the delivery": 58 at 9c13b13) and, for basedpyright, exactly the files with an error that `design/basedpyright-baseline-8e19151.json` does not match. The planner writes repair tasks for those files into the first group before T007.
- [ ] T000e The push hook `_outgoing-contracts` rejects a touched stub only when the hook's strict mypy command reports more errors for it than the same command reports for that file in the tree at 8e19151 (a file absent there: zero) (owner decision 2026-12-10). Acceptance: a commit touching a stub at its baseline count pushes; one that adds an error is rejected.
- [ ] T000d A CI workflow `sage-reconciliation.yml` runs, in `ghcr.io/dzackgarza/sage:develop`, `mypy.stubtest` over the 001 modules with `design/stubtest-allowlist-001.txt` and every `typing-tests/*_runtime.sage` witness, on each push to main and on each published image. It never gates a task. Acceptance: triggered on push to main, daily by schedule (which also picks up a newly published image), and by `workflow_dispatch`; one run on main completes and uploads the artifact `reconciliation-report` (the stubtest output and each witness's log).
- [ ] T000f The planner adds to each owning feature's tasks.md the note that 573ead7 changed the module's stub and that its widened signatures are re-derived from source, for each path of `design/573ead7-outside-001.txt`. Acceptance: each of the 52 paths is named in its owning feature's task.
- [ ] T000g After the first `reconciliation-report` at the pin, the planner rewrites `design/stubtest-dispositions.tsv` and `design/stubtest-allowlist-001.txt` from it. Acceptance: every finding of the report has a disposition row.

## Tooling

- [ ] T000 [US1] `scripts/stub_coverage.py`: `load_exempt` reads only the exemption sections of `.agents/phases/phase-01-exempt.md`, not the bullets under "In-scope missing (not exempt)"; `just coverage` then counts `categories/poor_man_map` as an in-scope module with a stub (covered), not as exempt.

## Group: Object and owner graph

Group contracts: `typing_tests/category_kernel/parent_element.py`.

- [ ] T001 [US1] `structure/category_object.pyx`
- [ ] T002 [US1] `structure/element.pyx`
- [ ] T003 [US1] `structure/parent.pyx`
- [ ] T004 [US1] `structure/element_wrapper.pyx`
- [ ] T005 [US1] `structure/parent_gens.pyx`
- [ ] T006 [US1] `structure/sage_object.pyx`
- [ ] T007 [US1] Group acceptance for Object and owner graph: add the cases of spec.md for `isinstance(x, Element)`, the element arithmetic rows, `ZZ(3).no_such_method`, `ZZ.no_such_method`, `x.parent().zero()`, `x + 0.5`, `P(x)`, the construction from an unsupported input type, `e.parent()` and `B.coerce_map_from(A)` to `typing_tests/category_kernel/parent_element.py`; it passes, and the full-tree comparison of the Acceptance section shows no new error.

## Group: Category and dynamic method providers

Group contracts: `typing_tests/category_kernel/categories.py`.

- [ ] T008 [US1] `sage-stubs/categories/basic.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`categories/basic.py`)
- [ ] T009 [US1] `categories/category.py`
- [ ] T010 [US1] `sage-stubs/categories/category_cy_helper.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`categories/category_cy_helper.pyx`)
- [ ] T011 [US1] `categories/category_singleton.pyx`
- [ ] T012 [US1] `categories/category_types.py`
- [ ] T013 [US1] `categories/category_with_axiom.py`
- [ ] T014 [US1] `categories/objects.py`
- [ ] T015 [US1] `sage-stubs/categories/primer.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`categories/primer.py`)
- [ ] T016 [US1] `structure/dynamic_class.py`
- [ ] T017 [US1] `structure/factory.pyx`
- [ ] T018 [US1] `structure/unique_representation.py`
- [ ] T019 [US1] Group acceptance for Category and dynamic method providers: add the cases of spec.md for `C.parent_class`, `C.element_class` and `dynamic_class` to `typing_tests/category_kernel/categories.py`; it passes, and the full-tree comparison of the Acceptance section shows no new error.

## Group: Maps, homsets, functors and coercion

Group contracts: `typing_tests/category_kernel/homset.py`.

- [ ] T020 [US1] `categories/action.pyx`
- [ ] T021 [US1] `sage-stubs/categories/coercion_methods.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`categories/coercion_methods.pyx`)
- [ ] T022 [US1] `categories/covariant_functorial_construction.py`
- [ ] T023 [US1] `categories/functor.pyx`
- [ ] T024 [US1] `categories/homset.py`
- [ ] T025 [US1] `categories/homsets.py`
- [ ] T026 [US1] `categories/map.pyx`
- [ ] T027 [US1] `categories/morphism.pyx`
- [ ] T028 [US1] `categories/poor_man_map.py`
- [ ] T029 [US1] `categories/pushout.py`
- [ ] T030 [US1] `structure/coerce.pyx`
- [ ] T031 [US1] `structure/coerce_actions.pyx`
- [ ] T032 [US1] `structure/coerce_dict.pyx`
- [ ] T033 [US1] `structure/coerce_exceptions.py`
- [ ] T034 [US1] `structure/coerce_maps.pyx`
- [ ] T035 [US1] Group acceptance for Maps, homsets, functors and coercion: add the cases of spec.md for `Hom(ZZ, ZZ)`, `f(y)`, `g * f`, `n * m`, `m * m`, `f.post_compose(g)` and the unchecked `coerce_map_from` result to `typing_tests/category_kernel/homset.py`; it passes, and the full-tree comparison of the Acceptance section shows no new error.

## Group: Kernel decorators and Cython support

Group contracts: `typing_tests/category_kernel/decorators.py`.

- [ ] T036 [US1] Remove `sage-stubs/cpython/atexit.pyi`: the pinned source has no `cpython/atexit.pyx` (removed between 10.10.beta8 and 11.0.beta5) and no stub imports it.
- [ ] T037 [US1] `sage-stubs/cpython/builtin_types.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`cpython/builtin_types.pyx`)
- [ ] T038 [US1] `sage-stubs/cpython/cython_metaclass.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`cpython/cython_metaclass.pyx`)
- [ ] T039 [US1] `cpython/debug.pyx`
- [ ] T040 [US1] `sage-stubs/cpython/dict_del_by_value.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`cpython/dict_del_by_value.pyx`)
- [ ] T041 [US1] `cpython/getattr.pyx`
- [ ] T042 [US1] `sage-stubs/cpython/string.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`cpython/string.pyx`)
- [ ] T043 [US1] `cpython/type.pyx`
- [ ] T044 [US1] `misc/abstract_method.py`
- [ ] T045 [US1] `misc/bindable_class.py`
- [ ] T046 [US1] `misc/c3.pyx`
- [ ] T047 [US1] `misc/c3_controlled.pyx`
- [ ] T048 [US1] `misc/cachefunc.pyx`
- [ ] T049 [US1] `misc/classcall_metaclass.pyx`
- [ ] T050 [US1] `misc/decorators.py`
- [ ] T051 [US1] `misc/fast_methods.pyx`
- [ ] T052 [US1] `misc/lazy_attribute.pyx`
- [ ] T053 [US1] `misc/lazy_import.pyx`
- [ ] T054 [US1] `sage-stubs/misc/lazy_import_cache.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`misc/lazy_import_cache.py`)
- [ ] T055 [US1] `sage-stubs/misc/method_decorator.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`misc/method_decorator.py`)
- [ ] T056 [US1] Group acceptance for Kernel decorators and Cython support: add the cases of spec.md for `@cached_method` (`C().m()` is `int` under strict mode) to `typing_tests/category_kernel/decorators.py`; it passes, and the full-tree comparison of the Acceptance section shows no new error.

## Group: Other structure primitives

Group contracts: `typing_tests/category_kernel/structure_primitives.py`.

- [ ] T057 [US1] `sage-stubs/structure/debug_options.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/debug_options.pyx`)
- [ ] T058 [US1] `structure/factorization.py`
- [ ] T059 [US1] `structure/factorization_integer.py`
- [ ] T060 [US1] `structure/formal_sum.py`
- [ ] T061 [US1] `structure/gens_py.py`
- [ ] T062 [US1] `structure/global_options.py`
- [ ] T063 [US1] `structure/list_clone.pyx`
- [ ] T064 [US1] `sage-stubs/structure/list_clone_demo.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/list_clone_demo.pyx`)
- [ ] T065 [US1] `sage-stubs/structure/list_clone_timings.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/list_clone_timings.py`)
- [ ] T066 [US1] `sage-stubs/structure/list_clone_timings_cy.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/list_clone_timings_cy.pyx`)
- [ ] T067 [US1] `structure/mutability.pyx`
- [ ] T068 [US1] `structure/nonexact.py`
- [ ] T071 [US1] `sage-stubs/structure/proof/proof.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/proof/proof.py`)
- [ ] T072 [US1] `structure/richcmp.pyx`
- [ ] T073 [US1] `structure/sequence.py`
- [ ] T074 [US1] `structure/set_factories.py`
- [ ] T075 [US1] `sage-stubs/structure/set_factories_example.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/set_factories_example.py`)
- [ ] T076 [US1] `structure/support_view.py`
- [ ] T077 [US1] Group acceptance for Other structure primitives: add the cases of spec.md for `UniqueFactory` (`F(*args)`) to `typing_tests/category_kernel/structure_primitives.py`; it passes, and the full-tree comparison of the Acceptance section shows no new error.

## Feature acceptance

- [ ] T078 Verify the complete feature: the scenarios of spec.md pass in both analyzers; `scripts/check_category_kernel.py` passes; the full-tree comparison shows no new error; the coverage report lists every in-scope module of this feature as covered and each remaining exemption of this feature (FR-006) as exempt.
