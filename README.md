# sage-stubs

PEP 561 stub-only package for the newest Sage develop (currently 11.0.rc0).

Provides `.pyi` type stubs for the Sage category infrastructure surface
(Category, CategoryWithAxiom, Parent, Element, Morphism, Homset, cached_method,
abstract_method, LazyImport, etc.) so that mypy can analyze code that imports
from `sage.categories.*`, `sage.structure.*`, and `sage.misc.*`.

## Usage

Install alongside `sage-mypy-category-plugin`:

```bash
sage -python -m pip install sage-mypy-category-plugin sage-stubs
```

Because this package follows the PEP 561 `<package>-stubs` naming convention,
mypy automatically discovers these stubs for `sage.*` imports without any
`mypy_path` configuration.

## Version coupling

This package is versioned to the Sage release it covers:

| sage-stubs version | Sage version |
|--------------------|--------------|
| 11.0.0rc0         | 11.0.rc0     |

## Scope

The project targets full source-grounded Python-facing parity with the pinned Sage develop. File presence does not imply semantic completion; see the [dependency-ordered Spec Kit feature plan](.agents/plan.md) and run `just queue` for the current work. The original plugin-facing infrastructure includes:

- `sage.categories.category` — Category, CategoryWithParameters, JoinCategory
- `sage.categories.category_with_axiom` — CategoryWithAxiom variants, all_axioms
- `sage.categories.cartesian_product` — CartesianProductsCategory, cartesian_product
- `sage.categories.functor` — Functor
- `sage.categories.homset` — Homset
- `sage.categories.morphism` — Morphism
- `sage.categories.additive_magmas` and related category provider modules —
  provider container shells required by projected Sage category MROs
- `sage.categories.additive_groups`,
  `sage.categories.commutative_additive_groups`,
  `sage.categories.commutative_additive_monoids`,
  `sage.categories.commutative_additive_semigroups`,
  `sage.categories.semirings`, and `sage.categories.sets_with_partial_maps` —
  manifest-referenced category shells for real fixtures and `category_specs`
- `sage.structure.category_object` — CategoryObject
- `sage.structure.element` — Element
- `sage.structure.parent` — Parent
- `sage.misc.abstract_method` — abstract_method, AbstractMethod
- `sage.misc.cachefunc` — cached_method
- `sage.misc.lazy_import` — LazyImport
- `sage.sets.condition_set` — ConditionSet
- `sage.matrix.matrix2` — Matrix
- `sage.rings.real_mpfi` — RealIntervalField
- `sage.rings.polynomial.ore_polynomial_ring` — OrePolynomialRing
- `sage.combinat.posets.posets` — FinitePoset


## Development feedback

Maintain a prepared Python 3.12 environment with `just test-prepare` (or run
`just setup` once to prepare tools, install the tracked hooks, and initialize
the pinned Sage source). Static stub work does not need a Sage installation.
For runtime witnesses, set `SAGE_BIN` to an already prepared Sage executable
matching the supported version. The private `runtime` suite is available to
maintainers at the runtime-acceptance milestone; CI currently runs the full
static suite and wheel build without provisioning a Sage runtime.

Only two focused recipes are public:

```sh
just check-file sage-stubs/structure/element.pyi
just test-file typing_tests/category_kernel/homset.py
# With the Sage runtime prepared:
just test-file typing-tests/unique_representation_runtime.sage
```

Each takes one existing file, prepares nothing, and has a 60-second process
budget. The static typing test analyzes imports but reports diagnostics for
the selected contract rather than unrelated dependency files.

| Trigger | Owner | Scope |
|---|---|---|
| Edit | Public focused recipe | Syntax/undefined names or one typing/runtime witness |
| Commit | Private `test-commit` | Shared staged syntax check, index guardrails and stub contracts; quality configuration invariants |
| Push | Private `test-push` | Shared outgoing syntax check, Ruff formatting/lint and strict mypy on changed committed stubs/typing contracts |
| CI | Private `test-ci` | Whole-tree strict mypy, basedpyright, Ruff, stub guardrails, Semgrep, semantic audit, source coverage/orphans, all static typing contracts and wheel build |
| Review | PR reviewer | Mathematical source correspondence, ownership, completeness and acceptance evidence |

Git hooks delegate changed-file syntax to the shared `ai-review-ci` checker.

The [feedback-loop specification](.agents/feedback-loop.md) records each command's
actual scope, bound and timing record, and which shared feedback defaults are not
yet met.
Sage-specific rules and quality-configuration invariants live under
`scripts/`, `.semgrep/` and the project typing configuration. Workflows
call the private CI recipe's individual gates and retain their reports.
Builds, source setup, formatting, coverage, queue inspection and broad
acceptance recipes are private; they are for their designated maintainers,
hooks and CI, not the agent edit loop. No local full-tree sweep is required
before a normal commit or push.
