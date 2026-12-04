# sage-stubs

PEP 561 stub-only package for Sage 10.7.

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
| 10.7.x             | 10.7         |

## Scope

The project targets full source-grounded Python-facing Sage 10.7 parity. File presence does not imply semantic completion; see the [dependency-ordered Spec Kit feature plan](.agents/plan.md) and run `just queue` for the current work. The original plugin-facing infrastructure includes:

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
