# Tasks: Categorical kernel: parents, elements, maps and coercion

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: — complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [x] T001 [US1] Complete Object and owner graph: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `structure/category_object.pyx`
  - `structure/element.pyx`
  - `structure/element_wrapper.pyx`
  - `structure/parent.pyx`
  - `structure/parent_gens.pyx`
  - `structure/sage_object.pyx`

- [x] T002 [US1] Complete Category and dynamic method providers: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/categories/basic.pyi` — historical exemption; validate existing exported stub (`categories/basic.py`)
  - `categories/category.py`
  - `sage-stubs/categories/category_cy_helper.pyi` — historical exemption; validate existing exported stub (`categories/category_cy_helper.pyx`)
  - `categories/category_singleton.pyx`
  - `categories/category_types.py`
  - `categories/category_with_axiom.py`
  - `categories/objects.py`
  - `sage-stubs/categories/primer.pyi` — historical exemption; validate existing exported stub (`categories/primer.py`)
  - `structure/dynamic_class.py`
  - `structure/factory.pyx`
  - `structure/unique_representation.py`

- [x] T003 [US1] Complete Maps, homsets, functors and coercion: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/action.pyx`
  - `sage-stubs/categories/coercion_methods.pyi` — historical exemption; validate existing exported stub (`categories/coercion_methods.pyx`)
  - `categories/covariant_functorial_construction.py`
  - `categories/functor.pyx`
  - `categories/homset.py`
  - `categories/homsets.py`
  - `categories/map.pyx`
  - `categories/morphism.pyx`
  - `sage-stubs/categories/poor_man_map.pyi` — historical exemption; validate existing exported stub (`categories/poor_man_map.py`)
  - `categories/pushout.py`
  - `structure/coerce.pyx`
  - `structure/coerce_actions.pyx`
  - `structure/coerce_dict.pyx`
  - `structure/coerce_exceptions.py`
  - `structure/coerce_maps.pyx`

- [x] T004 [US1] Complete Kernel decorators and Cython support: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `cpython/atexit.pyx`
  - `sage-stubs/cpython/builtin_types.pyi` — historical exemption; validate existing exported stub (`cpython/builtin_types.pyx`)
  - `sage-stubs/cpython/cython_metaclass.pyi` — historical exemption; validate existing exported stub (`cpython/cython_metaclass.pyx`)
  - `cpython/debug.pyx`
  - `sage-stubs/cpython/dict_del_by_value.pyi` — historical exemption; validate existing exported stub (`cpython/dict_del_by_value.pyx`)
  - `cpython/getattr.pyx`
  - `sage-stubs/cpython/string.pyi` — historical exemption; validate existing exported stub (`cpython/string.pyx`)
  - `cpython/type.pyx`
  - `misc/abstract_method.py`
  - `misc/bindable_class.py`
  - `misc/c3.pyx`
  - `misc/c3_controlled.pyx`
  - `misc/cachefunc.pyx`
  - `misc/classcall_metaclass.pyx`
  - `misc/decorators.py`
  - `misc/fast_methods.pyx`
  - `misc/lazy_attribute.pyx`
  - `misc/lazy_import.pyx`
  - `sage-stubs/misc/lazy_import_cache.pyi` — historical exemption; validate existing exported stub (`misc/lazy_import_cache.py`)
  - `sage-stubs/misc/method_decorator.pyi` — historical exemption; validate existing exported stub (`misc/method_decorator.py`)

- [ ] T005 [US1] Complete Other structure primitives: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/structure/debug_options.pyi` — historical exemption; validate existing exported stub (`structure/debug_options.pyx`)
  - `structure/factorization.py`
  - `structure/factorization_integer.py`
  - `structure/formal_sum.py`
  - `structure/gens_py.py`
  - `structure/global_options.py`
  - `structure/list_clone.pyx`
  - `sage-stubs/structure/list_clone_demo.pyi` — historical exemption; validate existing exported stub (`structure/list_clone_demo.pyx`)
  - `sage-stubs/structure/list_clone_timings.pyi` — historical exemption; validate existing exported stub (`structure/list_clone_timings.py`)
  - `sage-stubs/structure/list_clone_timings_cy.pyi` — historical exemption; validate existing exported stub (`structure/list_clone_timings_cy.pyx`)
  - `structure/mutability.pyx`
  - `structure/nonexact.py`
  - `sage-stubs/structure/parent_base.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `sage-stubs/structure/parent_old.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `sage-stubs/structure/proof/proof.pyi` — historical exemption; validate existing exported stub (`structure/proof/proof.py`)
  - `structure/richcmp.pyx`
  - `structure/sequence.py`
  - `structure/set_factories.py`
  - `sage-stubs/structure/set_factories_example.pyi` — historical exemption; validate existing exported stub (`structure/set_factories_example.py`)
  - `structure/support_view.py`

## Phase 2: Feature acceptance

- [ ] T006 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Check Parent[E](input) → E, E.parent() with the correct owner, Hom(A,B) and Map[A,B] composition/call/domain/codomain, category axioms and dynamic classes, distinct domain/codomain examples, and native coercion/factory dispatch. Reuse typing_tests/category_kernel/homset.py, scripts/check_category_kernel.py, typing-tests/element_ownership.py and unique_representation_*. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
