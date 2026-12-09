# Tasks: Categorical kernel: parents, elements, maps and coercion

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: — complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is one commit. A module task is complete when its stub meets the Acceptance section below for that module; a group acceptance task is complete when the group's contracts and witness pass and the full-tree comparison shows no new error. Tasks are ordered as listed. `structure/element.pyx` and `structure/parent.pyx` are mutually recursive: their two tasks land in one commit.

## Acceptance

Every module task:

1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else. The commit message lists the enumerated names and the source lines of any non-obvious signature.
2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.
3. `just check-file` passes on the stub, and the commit and push hooks pass.
4. The group's static contract file passes `just test-file` and `just test-ci contracts-pyright`, and the group's runtime witness passes `SAGE_BIN=~/.local/bin/sage just test-file WITNESS`, as far as the group's contracts exist when the task lands.

Every group acceptance task:

1. The group's static contract file passes `just test-file` and `just test-ci contracts-pyright`. It holds the positive cases with `assert_type`, and the negative cases as lines that must fail, marked `# type: ignore[CODE]  # pyright: ignore[RULE]`; both analyzers report an unused ignore when such a line stops failing (the convention of typeshed's `test_cases`).
2. The group's runtime witness passes `SAGE_BIN=~/.local/bin/sage just test-file WITNESS`.
3. Full-tree comparison, run once per group attempt: `just test-ci mypy` and `just test-ci basedpyright` report no more errors than at the baseline revision 8e19151 (mypy 2046 errors, 1249 of them `[override]`; basedpyright 8059). Each error count of a file the group did not touch is no higher than at the baseline.

## Tooling

- [ ] T000 [US1] `scripts/stub_coverage.py`: `load_exempt` reads only the exemption sections of `.agents/phases/phase-01-exempt.md`, not the bullets under "In-scope missing (not exempt)"; `just coverage` then counts `categories/poor_man_map` as an in-scope module with a stub (covered), not as exempt.

## Group: Object and owner graph

Group contracts: `typing_tests/category_kernel/parent_element.py` (static) and `typing-tests/parent_element_runtime.sage` (runtime witness).

- [ ] T001 [US1] `structure/category_object.pyx`
- [ ] T002 [US1] `structure/element.pyx`
- [ ] T003 [US1] `structure/parent.pyx`
- [ ] T004 [US1] `structure/element_wrapper.pyx`
- [ ] T005 [US1] `structure/parent_gens.pyx`
- [ ] T006 [US1] `structure/sage_object.pyx`
- [ ] T007 [US1] Group acceptance for Object and owner graph: add the group's positive and negative cases to `typing_tests/category_kernel/parent_element.py` and its witness `typing-tests/parent_element_runtime.sage`; both pass, and the full-tree comparison of the Acceptance section shows no new error.

## Group: Category and dynamic method providers

Group contracts: `typing_tests/category_kernel/categories.py` (static) and `typing-tests/categories_runtime.sage` (runtime witness).

- [ ] T008 [US1] `sage-stubs/categories/basic.pyi` — historical exemption; validate existing exported stub (`categories/basic.py`)
- [ ] T009 [US1] `categories/category.py`
- [ ] T010 [US1] `sage-stubs/categories/category_cy_helper.pyi` — historical exemption; validate existing exported stub (`categories/category_cy_helper.pyx`)
- [ ] T011 [US1] `categories/category_singleton.pyx`
- [ ] T012 [US1] `categories/category_types.py`
- [ ] T013 [US1] `categories/category_with_axiom.py`
- [ ] T014 [US1] `categories/objects.py`
- [ ] T015 [US1] `sage-stubs/categories/primer.pyi` — historical exemption; validate existing exported stub (`categories/primer.py`)
- [ ] T016 [US1] `structure/dynamic_class.py`
- [ ] T017 [US1] `structure/factory.pyx`
- [ ] T018 [US1] `structure/unique_representation.py`
- [ ] T019 [US1] Group acceptance for Category and dynamic method providers: add the group's positive and negative cases to `typing_tests/category_kernel/categories.py` and its witness `typing-tests/categories_runtime.sage`; both pass, and the full-tree comparison of the Acceptance section shows no new error.

## Group: Maps, homsets, functors and coercion

Group contracts: `typing_tests/category_kernel/homset.py` (static) and `typing-tests/maps_runtime.sage` (runtime witness).

- [ ] T020 [US1] `categories/action.pyx`
- [ ] T021 [US1] `sage-stubs/categories/coercion_methods.pyi` — historical exemption; validate existing exported stub (`categories/coercion_methods.pyx`)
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
- [ ] T035 [US1] Group acceptance for Maps, homsets, functors and coercion: add the group's positive and negative cases to `typing_tests/category_kernel/homset.py` and its witness `typing-tests/maps_runtime.sage`; both pass, and the full-tree comparison of the Acceptance section shows no new error.

## Group: Kernel decorators and Cython support

Group contracts: `typing_tests/category_kernel/decorators.py` (static) and `typing-tests/decorators_runtime.sage` (runtime witness).

- [ ] T036 [US1] Remove `sage-stubs/cpython/atexit.pyi`: the pinned source has no `cpython/atexit.pyx` (removed between 10.10.beta8 and 11.0.beta5) and no stub imports it.
- [ ] T037 [US1] `sage-stubs/cpython/builtin_types.pyi` — historical exemption; validate existing exported stub (`cpython/builtin_types.pyx`)
- [ ] T038 [US1] `sage-stubs/cpython/cython_metaclass.pyi` — historical exemption; validate existing exported stub (`cpython/cython_metaclass.pyx`)
- [ ] T039 [US1] `cpython/debug.pyx`
- [ ] T040 [US1] `sage-stubs/cpython/dict_del_by_value.pyi` — historical exemption; validate existing exported stub (`cpython/dict_del_by_value.pyx`)
- [ ] T041 [US1] `cpython/getattr.pyx`
- [ ] T042 [US1] `sage-stubs/cpython/string.pyi` — historical exemption; validate existing exported stub (`cpython/string.pyx`)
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
- [ ] T054 [US1] `sage-stubs/misc/lazy_import_cache.pyi` — historical exemption; validate existing exported stub (`misc/lazy_import_cache.py`)
- [ ] T055 [US1] `sage-stubs/misc/method_decorator.pyi` — historical exemption; validate existing exported stub (`misc/method_decorator.py`)
- [ ] T056 [US1] Group acceptance for Kernel decorators and Cython support: add the group's positive and negative cases to `typing_tests/category_kernel/decorators.py` and its witness `typing-tests/decorators_runtime.sage`; both pass, and the full-tree comparison of the Acceptance section shows no new error.

## Group: Other structure primitives

Group contracts: `typing_tests/category_kernel/structure_primitives.py` (static) and `typing-tests/structure_primitives_runtime.sage` (runtime witness).

- [ ] T057 [US1] `sage-stubs/structure/debug_options.pyi` — historical exemption; validate existing exported stub (`structure/debug_options.pyx`)
- [ ] T058 [US1] `structure/factorization.py`
- [ ] T059 [US1] `structure/factorization_integer.py`
- [ ] T060 [US1] `structure/formal_sum.py`
- [ ] T061 [US1] `structure/gens_py.py`
- [ ] T062 [US1] `structure/global_options.py`
- [ ] T063 [US1] `structure/list_clone.pyx`
- [ ] T064 [US1] `sage-stubs/structure/list_clone_demo.pyi` — historical exemption; validate existing exported stub (`structure/list_clone_demo.pyx`)
- [ ] T065 [US1] `sage-stubs/structure/list_clone_timings.pyi` — historical exemption; validate existing exported stub (`structure/list_clone_timings.py`)
- [ ] T066 [US1] `sage-stubs/structure/list_clone_timings_cy.pyi` — historical exemption; validate existing exported stub (`structure/list_clone_timings_cy.pyx`)
- [ ] T067 [US1] `structure/mutability.pyx`
- [ ] T068 [US1] `structure/nonexact.py`
- [ ] T069 [US1] `sage-stubs/structure/parent_base.pyi` is absent (removed in 57ee8e0): the pinned source defines no such module and no runtime export, and no stub imports it. Module-task items 1-3 do not apply; item 4 does.
- [ ] T070 [US1] `sage-stubs/structure/parent_old.pyi` is absent (removed in 57ee8e0): the pinned source defines no such module and no runtime export, and no stub imports it. Module-task items 1-3 do not apply; item 4 does.
- [ ] T071 [US1] `sage-stubs/structure/proof/proof.pyi` — historical exemption; validate existing exported stub (`structure/proof/proof.py`)
- [ ] T072 [US1] `structure/richcmp.pyx`
- [ ] T073 [US1] `structure/sequence.py`
- [ ] T074 [US1] `structure/set_factories.py`
- [ ] T075 [US1] `sage-stubs/structure/set_factories_example.pyi` — historical exemption; validate existing exported stub (`structure/set_factories_example.py`)
- [ ] T076 [US1] `structure/support_view.py`
- [ ] T077 [US1] Group acceptance for Other structure primitives: add the group's positive and negative cases to `typing_tests/category_kernel/structure_primitives.py` and its witness `typing-tests/structure_primitives_runtime.sage`; both pass, and the full-tree comparison of the Acceptance section shows no new error.

## Feature acceptance

- [ ] T078 Verify the complete feature: the scenarios of spec.md pass in both analyzers and at runtime; `scripts/check_category_kernel.py` passes; the full-tree comparison shows no new error; the coverage report lists every in-scope module of this feature as covered and each historical exemption of this feature as exempt.
