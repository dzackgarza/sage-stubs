# Product design

## Purpose and user

The owner's typed Sage code (a consumer that declares sage-stubs as a git dependency: ~/research/pyproject.toml:35) runs strict mypy and basedpyright. The user wants calls on kernel objects (parents, elements, maps, coercion, categories, factories, cached methods) to infer the type the pinned Sage source (11.0.rc0 at 9860d3b4) produces, and wrong uses to be reported. Conventional model: typeshed (PEP 561 stubs; positive cases with `assert_type` and negative cases as `# type: ignore` lines checked with warn-unused-ignores, in `stdlib/@tests/test_cases`, see typeshed `tests/REGRESSION.md`).

**Source authority (owner decisions 2026-12-09)**: upstream sagemath/sage develop head. The fork dzackgarza/sage develop merged upstream 8c9249af (11.0.rc0) as 9860d3b4, and the `sage-src` gitlink is pinned there (commit 26b5845). A newer upstream head is merged into the fork and the gitlink follows.

## Before (measured at 9c13b13 with mypy 2.0.0 strict and the repository config, probe files of Spec Kit run 0bcdd181, whose cases are the rows of spec.md's contract table; basedpyright agrees on probe.py)

Rows that 001 changes:

| Line | Result now | Source |
|---|---|---|
| `isinstance(x, Element)` | error: only runtime-checkable protocols allowed; `Element` is a `Protocol` (structure/element.pyi:24), so any structurally matching object counts as an element | `cdef class Element(SageObject)`, element.pyx:368 |
| `ZZ(3).no_such_method`, `ZZ.no_such_method` | no diagnostic: `Element.__getattr__` and `CategoryObject.__getattr__` return `_CategoryAttribute` (element.pyi:56, category_object.pyi:67) for every name | element.pyx:431 and category_object.pyx:791 forward only to the category's element and parent classes; they are not a lookup that accepts any name |
| `x.parent().zero()`, `.one()` for `x: Integer` (the same `.parent().zero()` / `.one()` pattern occurs in owner code on other receivers: sage-extensions coble.py:250 on a matrix or form, :338 on a group element; those receivers are narrowed by 006 and 016/017) | error `"SageObject" not callable`, revealed `object \| Any`. At 8e19151 these type-checked (`Parent.zero -> Element`, parent.pyi:79); 573ead7 removed them | `Parent` defines no `zero`, `one` or `gen` (structure/parent.pyx); they come from the category |
| `@cached_method` on a user method | error under `disallow_any_expr`: `Expression type contains "Any"` (misc/cachefunc.pyi:151-160, `Callable[..., Hashable]`) | cachefunc.pyx `cached_method` returns a `CachedMethod` wrapping the function |

Rows that already hold and that 001 keeps (regression cases, not targets): `ZZ(3)` is `Integer`; `ZZ(object())` is an error; for `A: Parent[Integer]`, `B: Parent[Rational]`: `B.coerce_map_from(A)` is `Morphism[Integer, Rational] | None`, `m(y)` is `Rational`, `n * m` is `Map[Integer, Integer]`, `m * m` is an error, an unchecked call of a `coerce_map_from` result is an error; `Hom(ZZ, ZZ)` is `Homset[Map[Integer, Integer], Integer, Integer]`; `x.parent()` is `Parent[Integer]`.

The QQ erasure (`QQ.coerce_map_from(ZZ)` is `Morphism[Integer, Element] | None`) is real but belongs to 003 (see Scope).

Beyond these consumer rows, 001's main deliverable is source parity: each kernel stub declares exactly what its module defines (tasks.md Acceptance, module items 1-2). That enumeration is the acceptance of each module task; the consumer rows above are the acceptance of the group tasks.

## Decisions

Scope: 001 owns the kernel modules only (structure/, categories/ kernel, misc/ support listed in tasks.md). It delivers the mechanism; each concrete parent's element type is delivered by the feature that owns that parent's stub (ZZ, QQ: 003; number fields: 011). The 001 contracts therefore check the mechanism on annotated values (`A: Parent[Integer]`, `B: Parent[Rational]`, `f: Map[Integer, Rational]`) plus `ZZ`, whose stub already carries `Integer` (integer_ring.pyi:17). The runtime witnesses use the real `ZZ` and `QQ`. The QQ rows of "After" are 003's result, not 001's.

1. **Map and Homset are parameterised by element types** (existing convention, categories/map.pyi:23, typing_tests/category_kernel/homset.py). Users write `Map[Integer, Rational]`. Rejected: parameterising by parent types. Python typing has no associated or higher-kinded types, so a `Map[P, Q]` cannot derive the element type `f(a)` returns from `Q`; every call result would erase. Limits of the chosen form, stated in the spec:
   - two parents with the same element class (two `Zmod(n)`) are not statically distinct; a composition across them is caught only by the run-time `TypeError` (categories/map.pyx:941);
   - `e.parent()` is `Parent[E]` (structure/element.pyi:28), and `Hom(A, B).domain()`, `f.domain()`, `f.codomain()` are `Parent[D]` and `Parent[C]`. Methods of the concrete parent are not reachable through them. An element stub whose source fixes its parent (for example `Integer.parent()` is always `ZZ`) narrows `parent()` in that stub; that is the owning feature's task (003 for `Integer`). 
   - `dynamic_class(name, bases, cls)`, `C.parent_class` and `C.element_class` return `type`: the class is computed from run-time arguments, and Python typing cannot express a class with computed bases.
2. **Construction input keeps the existing shared input type.** `Parent[E].__call__(x: ElementConstructorInput, ...) -> E` (structure/parent.pyi:87-91), the union of Sage elements, Python numbers, `str` and sequences of them. Precedent: typeshed narrows constructor input to what can convert, `int.__new__(cls, x: ConvertibleToInt = 0, /)` (stdlib/builtins.pyi), so `int(object())` is a static error while `int("abc")` passes and fails at run time. Same here: `ZZ("3")` and `ZZ("abc")` are `Integer`; `ZZ(object())` is a static error, and the static negative case "a construction from an unsupported input type" stays. Rejected alternatives: `object` (loses that negative case and the AGENTS.md rule to annotate the intended type); a per-parent input type through a second type parameter or a protocol on `_element_constructor_` (needs every parent stub in other features to change, and still conflicts with inherited `__call__`). The `[override]` conflicts of subclasses that narrow `__call__` are owned by the features of those subclasses; 001 does not change the alias, which ~215 stubs use.
3. **Category-provided methods come from static inheritance only**, as CATEGORY_TYPES.md encodes: a concrete parent stub derives from its category's `ParentMethods` (integer_ring.pyi:17). 001 removes `__getattr__` from `Element` and `CategoryObject`, following the typing guide (python/typing `docs/guides/writing_stubs.rst`, "Attribute Access": `__getattr__` only where the class accepts any name). A misspelled attribute becomes an `attr-defined` error. `sage-mypy-category-plugin` (README "Usage") rewrites the class MRO for mypy and registers no attribute hook (plugin SPEC.md, "Step 4"), so it does not depend on `__getattr__`; basedpyright users get exactly the statically inherited methods. Caller result for `x.parent().zero()` with `x: Integer`: an `attr-defined` error on `Parent[Integer]`, a clear diagnostic in place of the present `"SageObject" not callable`. It becomes `Integer` when 003 narrows `Integer.parent()` to `IntegerRing_class` (decision 1); 001 does not change it.
4. **`@cached_method`** keeps the decorated signature with no `Any` (the change is decision 7: the `key` parameter, now `Callable[..., Hashable]` at misc/cachefunc.pyi:151-160). `C().m()` is `int`. The defect shows under this repository's `disallow_any_expr`; consumers without that setting see no change.
5. **`UniqueFactory` keeps its existing generic** `UniqueFactory[_Key, _Product, _Extra, _Arguments]` (factory.pyi:28-42); callers parameterise it, and `class G(UniqueFactory[int, int])` gives `G("G")(3)` as `int` today. 001 changes only what source parity requires.
6. **Every element base is a nominal class with its source bases**: the 20 `cdef class`es of element.pyx (`Element(SageObject)` at :368, `ModuleElement`, `RingElement`, ..., `Vector`, `Matrix`; the stub now declares 19 of them as `Protocol` subclasses, element.pyi:24-193); `Vector` and `Matrix` keep their scalar parameter as `Generic[_Scalar]`. `isinstance(x, Element)` type-checks and narrows. Commit 030a848 made it a `Protocol` because enumerated and facade sets can yield plain Python objects; that need is met in the set stubs, which type their element parameter as what they yield (for example `int`), not by making every object an `Element`. `Parent`'s element parameter has no bound, so `Parent[int]` is valid. Where this raises diagnostics in those stubs (002), the repair is a 001 task under the rule below.
7. **`@cached_method(key=...)`** takes `key: Callable[Concatenate[Owner, P], Hashable] | None`, the decorated method's own signature (cachefunc.pyx:1891 calls `self.key(self._instance, *args, **kwds)`); no `Any` remains. A `key` given as a lambda gets no parameter context from the keyword-only overload, so its parameters are untyped; the caller writes a typed `def` for `key`, as with any typed callback.


8. **Arithmetic on the element bases** (stubtest at 11.0.beta5 lists `Element.__add__`, `__sub__`, `__mod__`, `__floordiv__`, `__matmul__` and others as missing). In the source, `Element.__add__` (element.pyx:1163) calls `left._add_(right)` when both operands have the same parent, and otherwise asks the coercion model for a common parent; `_add_` (element.pyx:1238) is only ever called with an operand of the same parent. So:
   - the hooks take `other: Self` (same parent); their results follow each source: `_add_`, `_sub_`, `_mul_` return `Self`; `_div_` returns `Element` on `RingElement` (element.pyx:2753-2761 returns `frac(self, other)`, an element of the fraction field) and `Self` on `MultiplicativeGroupElement` (`self * ~right`, element.pyx:2625) and on `FieldElement`;
   - division follows typeshed's `int.__truediv__ -> float`: on `Element`, `__truediv__` and `__rtruediv__` take `(Self) -> Element` then `(Element) -> Element`; `RingElement` adds `(int) -> Element` first; `FieldElement` puts `(Self | int) -> Self` first and `MultiplicativeGroupElement` puts `(Self) -> Self` first, and both keep the inherited `(Element) -> Element` rung (division across parents goes through the coercion model, element.pyx `__truediv__`); `Integer`'s own stub (003) adds `(Integer | int) -> Rational`. 573ead7's `Element.__truediv__(Self) -> Element` is replaced by this ladder;
   - the operators follow typeshed's ladder for mixed operands (`fractions.Fraction.__add__`: overloads `(int | Fraction) -> Fraction`, `(float) -> float`, ..., stdlib/fractions.pyi:43-46): on `Element`, `__add__(self, right: Self) -> Self` then `__add__(self, right: Element) -> Element`; `RingElement` puts `(int) -> Self` first, since every Sage ring coerces from `ZZ`. A subclass whose source fixes a mixed result (for example `Integer + Rational -> Rational`) adds that overload before the inherited ones, in its own stub;
   - `__mul__` keeps the same ladder; module and matrix elements add their action overloads (`Vector * Matrix`, scalar times vector) before it, from their sources. The `Self`-only `__mul__` that 573ead7 added is replaced, since it rejects these actions.
   - the reflected operators mirror the ladder, as in fractions.pyi:42-54 (Sage compiles with `c_api_binop_methods=True`, so `Element.__add__` serves both orders): on `Element`, `__radd__`, `__rsub__`, `__rmul__` take `(Self) -> Self` then `(Element) -> Element`; `RingElement` puts `(int) -> Self` first. The present `RingElement.__rmul__(ElementConstructorInput) -> Element` (element.pyi:127) is replaced.
   - Python `float` operands are not in the base ladder: `x + 0.5` is a static error for a generic ring element (at run time it depends on the parent: `GF(5)(2) + 0.5` raises `TypeError`). Parents whose source accepts floats add the rung in their own stubs: `Integer` (003; `ZZ(3) + 0.5` is `float`), polynomials (010).
   Caller result: `a + b` for two `Integer`s is `Integer`; `x + 1`, `1 + x`, `1 - x` and `2 * x` for a ring element `x` are its own type; `x / 2` for a ring element is `Element`, for a field element its own type; `ZZ(3) / ZZ(4)` is `Element` after 001 and `Rational` once 003 adds `Integer`'s overload; elements of two unrelated parents give `Element`.
## Starting state of the delivery (measured)

9c13b13 contains Freebuff's checkpoint 573ead7 (box unchecked). It already removed `Parent.zero`, `algebra`, `structure_morphism`, added `Element.__mul__`/`__truediv__` (element.pyi:82-83), and changed 67 stub files: 15 owned by 001 and 52 owned by 18 other features (002, 003, 006, 007, 008, 010, 011, 012, 014, 015, 018, 020, 021, 022, 023, 027, 028, 032; owner taken from each feature's tasks.md). Some of those 52 edits widen types (for example `algebras/down_up_algebra.pyi`, `scalar: ... -> Element`), which FR-003 forbids.

Full-tree counts (`~/.cache/sage-fallout/run.sh`, same commands as `just test-ci mypy` / `basedpyright`):

| Tree | mypy errors | `[override]` | basedpyright errors | files above 8e19151 (mypy / bp) |
|---|---:|---:|---:|---:|
| 8e19151 (baseline) | 2046 | 1249 | 8059 | — |
| 9c13b13 | 2017 | 1236 | 8001 | 58 (+75) / 50 (+64) |
| 9c13b13 with decisions 3 and 6 applied (every element base nominal, `__getattr__` removed) | 2033 | 1252 | 8220 | 64 (+95) / 111 (+295) |

At 9c13b13 the totals are at or below the baseline but the per-file rule fails in 58 (mypy) and 50 (basedpyright) files. With the candidate, basedpyright's total exceeds the baseline (8220 against 8059, +161) and mypy's `[override]` count too (1252 against 1249); the repair tasks cover that excess, and decisions 3 and 6 bring 64 files (+95) in mypy and 111 files (+295) in basedpyright above the baseline (`design/fallout.tsv`, 121 files). The decision 8 ladders are not in this candidate; they replace 573ead7's `Self`-only `__mul__`, the source of the `Vector.__mul__` `[override]` conflict at element.pyi:176.

## Disposition of 573ead7's edits outside 001

001 restores none of the 52 non-001 stub files that 573ead7 changed (design/573ead7-outside-001.txt): at 8e19151, 30 of them carry 287 strict mypy errors (measured 2026-12-10 with the push hook's command), so a restore would put back errors only to repair them. Each owning feature's module task rewrites such a file from its source and re-derives any signature that 573ead7 widened; the planner marks those tasks. A 001 repair task that touches one of these files re-derives 573ead7's widenings in the signatures it touches.

## Static acceptance

[FR-008](spec.md) and [the repair tasks](tasks.md#repair-existing-interfaces-before-extending-coverage) govern static acceptance. The measurements above explain earlier conflicts. They give no allowance for errors in completed work. Resolve each conflict from the module's source. An overload must preserve the inherited cases and the more precise subclass result.

## Reconciliation with the running Sage (independent of the task loop)

A separate automated job runs stubtest and the runtime checks against the published research image `ghcr.io/dzackgarza/sage:develop` with the planner's allowlist, in CI on each push and on each new image. It never blocks a task commit. Its findings are triaged by the planner into repair tasks of the owning feature; an allowlist entry needs a stated reason. The job and its CI wiring are a planner scaffolding task before implementation. The existing `typing-tests/*_runtime.sage` witnesses run in that job, not in the task loop.

## Delivery route

Spec Kit binds the first open unit in [tasks.md](tasks.md). The implementer reads pinned sources, edits stubs and submits through Spec Kit. The workflow runs the private checks and returns diagnostics. The planner owns acceptance and adds repairs for any residual findings before T900. The workflow owns commits and pushes.

## After (001's result)

`isinstance(x, Element)` type-checks and narrows; `ZZ(3).no_such_method` and `ZZ.no_such_method` are `attr-defined` errors; `x.parent().zero()` is an `attr-defined` error until 003 narrows `Integer.parent()`; `@cached_method` on a user method passes strict mode and `C().m()` is `int`. Every "already holds" row above still holds. With 003's QQ stub, the `B` rows hold for `QQ`. Repeated use needs nothing beyond the dependency.

No other configuration, prerequisite or concept is introduced.
