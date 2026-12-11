# Sage type-sidecar implementation architecture

Source revision: [`824503f67031d041a369400f5035b6127c27b608`](https://github.com/dzackgarza/sage-stubs/tree/824503f67031d041a369400f5035b6127c27b608) · inspected 2026-12-11. This describes the implemented source at that revision.

[Browse diagrams](docs/architecture/README.md) · [Machine-readable model](docs/architecture/model.json) · [Source ownership census](docs/architecture/source-files.csv)

## Implemented boundary

The distribution contains **Sage and cypari2 static type sidecars** plus executable authoring, validation and automation tools. The `.pyi` corpus describes interfaces; installed Sage/cypari2 implement mathematical behavior. Setuptools selects `sage-stubs*` and `cypari2-stubs*`; the tracked Python package initializers are empty or whitespace-only. This map therefore separates declaration dependencies from the tools that actually read/write files or execute processes. [Distribution](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/pyproject.toml), [root exports](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/all.pyi), [cypari2 exports](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/cypari2-stubs/__init__.pyi).

The `sage-src` gitlink pins **9860d3b46694f9a9cda1ea750fb36b9f9bcde89e** in `dzackgarza/sage`. Its files are external to this Git tree; extraction/coverage scripts reference `sage-src/src/sage`. The pinned commit is the source-input boundary, independently of version text retained in scripts and stub headers. The package metadata currently says `11.0.0rc0`, while the extraction header string still names Sage 10.7; neither string substitutes for the gitlink. [Source declaration](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/.gitmodules), [extraction root](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/populate_all_stubs.py), [header constant](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/stubgen_common.py), [metadata](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/pyproject.toml).

## Declaration hierarchy

The hierarchy below covers every top-level `sage-stubs` source family. Each family includes its deeper modules, `.pyi` declarations and package initializers; [the census](docs/architecture/source-files.csv) gives exact file ownership. A family describes the interfaces actually declared, without promising complete runtime fidelity. The model preserves individual domain nodes rather than treating the entire Sage API as one opaque box.

### Object and category foundations

| Source family / model suffix | Declared responsibility | Evidence |
|---|---|---|
| `structure` / `foundation.structure` | SageObject, Parent/Element ownership, coercion, unique representation, conversion and factorization. | [parent.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/structure/parent.pyi) |
| `categories` / `foundation.categories` | Categories, axioms, functors, actions, homsets/maps/morphisms and provider method containers. | [category.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/categories/category.pyi) |
| `sets` / `foundation.sets` | Set parents, subsets, families, enumerated/disjoint/image/condition sets. | [set.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/sets/set.pyi) |
| `arith` / `foundation.arith` | Integer/rational arithmetic functions, ranges and arithmetic support. | [all.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/arith/all.pyi) |
| `misc` / `foundation.misc` | Caching, lazy import, decorators, serialization, inspection and utility APIs. | [abstract_method.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/misc/abstract_method.pyi) |
| `data_structures` / `foundation.data_structures` | Graphs of dependencies, bitsets, heaps, mutable data and combinatorial containers. | [binary_search.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/data_structures/binary_search.pyi) |

### Algebra and linear structures

| Source family / model suffix | Declared responsibility | Evidence |
|---|---|---|
| `rings` / `algebra.rings` | Integer/rational/real/complex scalars, polynomial/series, finite/local/number/function fields, ideals and ring morphisms. | [ring.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/rings/ring.pyi) |
| `modules` / `algebra.modules` | Free modules, vector elements, modules with basis and subquotient/morphism APIs. | [free_module.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/modules/free_module.pyi) |
| `matrix` / `algebra.matrix` | Constructor dispatch, scalar-aware matrix parents, dense/sparse/specialized matrices and algorithms. | [matrix_space.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/matrix/matrix_space.pyi) |
| `algebras` / `algebra.algebras` | Associative, Lie, enveloping, Clifford, Hopf and related algebra element/parent interfaces. | [affine_nil_temperley_lieb.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/algebras/affine_nil_temperley_lieb.pyi) |
| `groups` / `algebra.groups` | Permutation/matrix/abelian/free/braid and finitely presented groups and morphisms. | [abelian_aut.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/groups/abelian_gps/abelian_aut.pyi) |
| `monoids` / `algebra.monoids` | Free, string and indexed monoid parents/elements. | [automatic_semigroup.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/monoids/automatic_semigroup.pyi) |
| `quivers` / `algebra.quivers` | Path algebras, quiver representations and morphisms. | [algebra.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/quivers/algebra.pyi) |
| `tensor` / `algebra.tensor` | Tensor modules, free-module tensors, alternating forms and basis/component APIs. | [alternating_contr_tensor.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/tensor/modules/alternating_contr_tensor.pyi) |

### Geometry and topology

| Source family / model suffix | Declared responsibility | Evidence |
|---|---|---|
| `schemes` / `geometry.schemes` | Generic schemes/maps, affine/projective/toric varieties and elliptic/hyperelliptic/plane curves. | [affine_homset.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/schemes/affine/affine_homset.pyi) |
| `geometry` / `geometry.geometry` | Polyhedra/cones/fans, triangulations, lattice polytopes, hyperplane arrangements and backend interfaces. | [parent.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/geometry/polyhedron/parent.pyi) |
| `manifolds` / `geometry.manifolds` | Topological/differentiable manifolds, charts/maps, vector/tensor fields, metrics and submanifolds. | [calculus_method.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/manifolds/calculus_method.pyi) |
| `topology` / `geometry.topology` | Simplicial/cubical/delta complexes and related topological constructions. | [cell_complex.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/topology/cell_complex.pyi) |
| `homology` / `geometry.homology` | Chain complexes/maps, homology groups and algebraic topological models. | [algebraic_topological_model.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/homology/algebraic_topological_model.pyi) |
| `knots` / `geometry.knots` | Knots, links and diagram/table interfaces. | [free_knotinfo_monoid.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/knots/free_knotinfo_monoid.pyi) |

### Discrete mathematics

| Source family / model suffix | Declared responsibility | Evidence |
|---|---|---|
| `combinat` / `discrete.combinat` | Partitions/tableaux, words, crystals, root systems, posets, designs, species and combinatorial algebras. | [SJT.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/combinat/SJT.pyi) |
| `graphs` / `discrete.graphs` | Graph/digraph objects, generators, graph algorithms and backend adapters. | [graph.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/graphs/graph.pyi) |
| `matroids` / `discrete.matroids` | Abstract, linear, graphic, circuit and specialized matroids with construction APIs. | [basis_exchange_matroid.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/matroids/basis_exchange_matroid.pyi) |
| `sandpiles` / `discrete.sandpiles` | Sandpile graph, configuration and divisor interfaces. | [examples.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/sandpiles/examples.pyi) |
| `game_theory` / `discrete.game_theory` | Normal-form/cooperative games and related solver interfaces. | [catalog.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/game_theory/catalog.pyi) |
| `games` / `discrete.games` | Named game/puzzle data structures and operations. | [hexad.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/games/hexad.pyi) |
| `logic` / `discrete.logic` | Boolean formulas, symbolic logic and truth-table interfaces. | [booleval.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/logic/booleval.pyi) |
| `coding` / `discrete.coding` | Code/encoder/decoder families, channels and algebraic/combinatorial coding APIs. | [abstract_code.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/coding/abstract_code.pyi) |
| `crypto` / `discrete.crypto` | Classical/public-key/stream/block cryptosystem and supporting algebra interfaces. | [des.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/crypto/block_cipher/des.pyi) |
| `sat` / `discrete.sat` | Boolean polynomial conversion and solver backend APIs. | [boolean_polynomials.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/sat/boolean_polynomials.pyi) |

### Analysis, dynamics and arithmetic

| Source family / model suffix | Declared responsibility | Evidence |
|---|---|---|
| `symbolic` / `analysis.symbolic` | Symbolic ring, expressions, assumptions, functions and callable symbolic values. | [expression.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/symbolic/expression.pyi) |
| `functions` / `analysis.functions` | Elementary, special, orthogonal-polynomial and distributional function interfaces. | [airy.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/functions/airy.pyi) |
| `calculus` / `analysis.calculus` | Symbolic variables, differentiation/integration, transforms and functional calculus helpers. | [calculus.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/calculus/calculus.pyi) |
| `numerical` / `analysis.numerical` | Optimization, linear/mixed-integer programming, ODEs and numerical backend interfaces. | [cvxopt_backend.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/numerical/backends/cvxopt_backend.pyi) |
| `stats` / `analysis.stats` | Statistical functions, distributions and time-series interfaces. | [basic_stats.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/stats/basic_stats.pyi) |
| `probability` / `analysis.probability` | Probability spaces and random-variable interfaces. | [probability_distribution.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/probability/probability_distribution.pyi) |
| `dynamics` / `analysis.dynamics` | Arithmetic, symbolic, complex, cellular and interval dynamical systems. | [affine_ds.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/dynamics/arithmetic_dynamics/affine_ds.pyi) |
| `modular` / `analysis.modular` | Modular forms/symbols/abelian varieties, congruence subgroups, modular and Dirichlet data. | [abvar.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/modular/abvar/abvar.pyi) |
| `quadratic_forms` / `analysis.quadratic_forms` | Quadratic/binary forms, genera, lattices and related arithmetic operations. | [binary_qf.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/quadratic_forms/binary_qf.pyi) |
| `lfunctions` / `analysis.lfunctions` | L-series constructors and PARI/Dokchitser/Sympow-style backend facades. | [dokchitser.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/lfunctions/dokchitser.pyi) |

### Runtime and external integration

| Source family / model suffix | Declared responsibility | Evidence |
|---|---|---|
| `libs` / `integration.libs` | Typed surfaces for GAP/PARI/FLINT/GMP/NTL/Singular and other native libraries. | [libgap.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/libs/gap/libgap.pyi) |
| `interfaces` / `integration.interfaces` | Expect/process-backed CAS interfaces and object wrappers. | [axiom.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/interfaces/axiom.pyi) |
| `features` / `integration.features` | Executable/library/package feature checks and optional dependency declarations. | [bitness.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/features/bitness.pyi) |
| `cpython` / `integration.cpython` | Python interpreter/runtime interoperability helpers. | [atexit.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/cpython/atexit.pyi) |
| `ext` / `integration.ext` | Low-level Sage extension, memory and fast-evaluation APIs. | [fast_callable.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/ext/fast_callable.pyi) |
| `databases` / `integration.databases` | Mathematical table/database readers and resource interfaces. | [conway.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/databases/conway.pyi) |
| `ext_data` / `integration.ext_data` | Declaration/package support alongside external mathematical resources. | [postprocess.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/ext_data/nbconvert/postprocess.pyi) |
| `parallel` / `integration.parallel` | Fork/decorator/map-style parallel execution interfaces. | [decorate.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/parallel/decorate.pyi) |
| `repl` / `integration.repl` | Preparser, load/attach, interpreter, rich output and notebook integration. | [preparse.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/repl/preparse.pyi) |
| `cli` / `integration.cli` | Command-line application/configuration interfaces. | [__main__.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/cli/__main__.pyi) |
| `doctest` / `integration.doctest` | Sage test source/parser/runner/control/reporting interfaces. | [__main__.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/doctest/__main__.pyi) |
| `tests` / `integration.tests` | Declarations mirroring Sage test support modules, not this repository contract runners. | [article_heuberger_krenn_kropf_fsm-in-sage.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/tests/article_heuberger_krenn_kropf_fsm-in-sage.pyi) |
| `plot` / `integration.plot` | 2D/3D graphics, primitives, plotting functions and output interfaces. | [animate.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/plot/animate.pyi) |
| `interacts` / `integration.interacts` | Interactive demonstrations and widget-oriented function interfaces. | [algebra.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/interacts/algebra.pyi) |
| `typeset` / `integration.typeset` | ASCII/unicode art, character art and symbol interfaces. | [ascii_art.pyi](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/typeset/ascii_art.pyi) |


The important type edges are visible in written imports/bases. `Parent` is generic in its element type and refers to categories/homsets/maps; `Element` is a protocol with parent-aware methods; category declarations expose runtime provider-class attributes; ring/module/matrix declarations specialize these interfaces. Cypari2 adds `Gen`, `Pari`, conversion-input protocols and `PariError`, consumed by Sage PARI declarations. [Parent](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/structure/parent.pyi), [Element](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/structure/element.pyi), [Category](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/categories/category.pyi), [matrix constructor input](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/sage-stubs/matrix/args.pyi), [PARI value](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/cypari2-stubs/gen.pyi).

## Executable subsystem ownership

| Element | Implemented behavior | Evidence |
|---|---|---|
| `project.generation` | `populate_all_stubs.py` traverses its pinned `.py/.pyx` scope, skips existing stubs, creates package initializers, dispatches to Python AST or line-oriented Cython extraction, and writes new `.pyi` files plus a temporary generated-file list. Shared inference recognizes annotations/defaults/name heuristics and emits the configured fallback header on parser exceptions. | [population](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/populate_all_stubs.py), [Python extraction](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/stubgen_python.py), [Cython extraction](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/stubgen_cython.py), [shared scope/types](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/stubgen_common.py) |
| `project.refinement` | Explicit AST-editing programs modify category/parent/element/map/morphism/homset, variance, ring and free-module type kernels. They check selected pinned-source bases and rewrite stubs with `ast.unparse`. The three retained `repair_analyzer_diagnostics.py`, `repair_typing_semantics.py` and `verify_residual_semantics.py` files are empty in this revision and add no executable behavior. | [category edits](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/refine_category_kernel.py), [second-stage kernels](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/refine_category_kernel_v2.py), [ring edits](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/refine_ring_kernel.py), [module edits](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/refine_free_module_kernel.py) |
| `project.guards` | AST signature/pattern enforcement; repository layout/protected-config/staged-diff checks; category/ring/module shape checks; quality-configuration invariants; negative libgap checker probes; and a source scanner that emits JSON/SARIF quality findings. This map reads the scanner implementation, not stored finding reports. | [stub checks](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/check_stubs.py), [Git/config checks](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/check_guardrails.py), [quality scanner](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/audit_stub_quality.py), [negative probe](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/check_libgap_rejection.py) |
| `project.coverage` | Enumerates scoped source and sidecar module keys, applies configured exemption entries, computes matched/missing/orphan sets and optionally fails a requested threshold. Its source-comparison scope is narrower than this architecture's tracked-file census. | [coverage implementation](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/stub_coverage.py) |
| `project.contracts` | Two consumer-test trees carry static typing examples and explicit `.sage` runtime witnesses for categories, homsets, rings, vectors, matrices, coercion/ownership, asymptotic objects and libgap. | [ownership fixture](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/typing-tests/element_ownership.py), [homset fixture](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/typing_tests/category_kernel/homset.py), [runtime witness](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/typing-tests/matrix_owner_dispatch_runtime.sage) |
| `project.packaging` | Sidecar distribution selection and strict mypy/basedpyright/Ruff configuration. Recipes stage runtime-named `sage`/`cypari2` import roots, run individual/whole-tree gates and build the wheel. | [package/checker config](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/pyproject.toml), [Pyright config](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/pyrightconfig.json), [recipes](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/justfile) |
| `project.automation` | Git hooks prefer shared QC entrypoints and otherwise call local recipes. Staged checks materialize the index; push checks archive outgoing commits. CI defines quality/typing jobs, source population/refinement, artifact exports and explicit named-branch merge/push jobs. These are executable workflow definitions, not evidence those jobs have succeeded. | [pre-commit](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/.githooks/pre-commit), [pre-push](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/.githooks/pre-push), [quality workflow](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/.github/workflows/stub-quality.yml), [population workflow](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/.github/workflows/populate-stubs.yml) |
| `project.workflow` | SpecKit path/template/Markdown helpers plus `stub_queue.py`, which reads feature dependencies/tasks and prints a queue. The planning records it consumes were not used to infer implemented architecture. | [queue implementation](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/stub_queue.py), [template helper](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/.specify/scripts/bash/setup-plan.sh) |

## Main data flows and state

**Authoring.** The pinned source tree feeds population and selected refinement checks. Population writes only absent targets; refinement programs rewrite selected existing declarations. These are explicit development tools, not code executed when a user imports Sage. Generated and subsequently refined declarations coexist in the corpus; retained generator headers describe provenance strings and do not establish present type accuracy. [Population loop](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/populate_all_stubs.py), [AST rewrite](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/refine_category_kernel.py).

**Consumption and checking.** Sidecar installation makes declarations available to static analyzers. Local/CI recipes create temporary `sage` and `cypari2` symlinks, run checker/AST/coverage gates and feed the consumer snippets to mypy/basedpyright. Explicit `.sage` cases invoke an already prepared executable through `SAGE_BIN`. The root recipes additionally inspect exact staged or outgoing Git snapshots, so their mutation/validation scope is different from a whole working-tree scan. [Recipes](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/justfile), [typing workflow](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/.github/workflows/typing-contracts.yml).

**Persistence.** Stub source and configuration are durable repository data. Authoring writes source; coverage/quality tools print or write report data; CI can upload artifacts and explicitly commit/push generated/refined source when its workflow condition and gates permit. Temporary import roots, archived outgoing trees and checker caches are tool state. There is no application database or service runtime. Existing `STUB_QUALITY_STATUS.json`, planning/design/audit records and serialized refinement archive are excluded from semantic evidence and source census; executable tools, configuration, tests and all declaration/package files are retained. [Quality output](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/scripts/audit_stub_quality.py), [workflow publication route](https://github.com/dzackgarza/sage-stubs/blob/824503f67031d041a369400f5035b6127c27b608/.github/workflows/populate-stubs.yml).

## Source-tree coverage

The pinned Git tree contains **3,434 tracked entries**. The [source census](docs/architecture/source-files.csv) assigns **3,260 implementation, configuration, build, and test files** to model elements; **174 entries** are classified below. Git blob IDs and byte counts identify the inspected snapshot. File classification checks ownership coverage; it does not assert that every line of every file was semantically read.

| Source role | Files |
|---|---:|
| configuration | 45 |
| package-initialization | 195 |
| test | 22 |
| tooling | 22 |
| type-declaration | 2,976 |

| Owning model element | Census files |
|---|---:|
| `project.automation` | 20 |
| `project.contracts` | 21 |
| `project.coverage` | 1 |
| `project.declarations.algebra.algebras` | 133 |
| `project.declarations.algebra.groups` | 115 |
| `project.declarations.algebra.matrix` | 57 |
| `project.declarations.algebra.modules` | 78 |
| `project.declarations.algebra.monoids` | 14 |
| `project.declarations.algebra.quivers` | 10 |
| `project.declarations.algebra.rings` | 375 |
| `project.declarations.algebra.tensor` | 22 |
| `project.declarations.analysis.calculus` | 19 |
| `project.declarations.analysis.dynamics` | 26 |
| `project.declarations.analysis.functions` | 22 |
| `project.declarations.analysis.lfunctions` | 7 |
| `project.declarations.analysis.modular` | 158 |
| `project.declarations.analysis.numerical` | 28 |
| `project.declarations.analysis.probability` | 4 |
| `project.declarations.analysis.quadratic_forms` | 38 |
| `project.declarations.analysis.stats` | 18 |
| `project.declarations.analysis.symbolic` | 31 |
| `project.declarations.discrete.coding` | 50 |
| `project.declarations.discrete.combinat` | 414 |
| `project.declarations.discrete.crypto` | 35 |
| `project.declarations.discrete.game_theory` | 8 |
| `project.declarations.discrete.games` | 6 |
| `project.declarations.discrete.graphs` | 97 |
| `project.declarations.discrete.logic` | 8 |
| `project.declarations.discrete.matroids` | 30 |
| `project.declarations.discrete.sandpiles` | 4 |
| `project.declarations.discrete.sat` | 14 |
| `project.declarations.foundation.arith` | 9 |
| `project.declarations.foundation.categories` | 240 |
| `project.declarations.foundation.data_structures` | 11 |
| `project.declarations.foundation.misc` | 98 |
| `project.declarations.foundation.sets` | 23 |
| `project.declarations.foundation.structure` | 37 |
| `project.declarations.geometry.geometry` | 104 |
| `project.declarations.geometry.homology` | 16 |
| `project.declarations.geometry.knots` | 8 |
| `project.declarations.geometry.manifolds` | 76 |
| `project.declarations.geometry.schemes` | 185 |
| `project.declarations.geometry.topology` | 17 |
| `project.declarations.integration.cli` | 9 |
| `project.declarations.integration.cpython` | 10 |
| `project.declarations.integration.databases` | 17 |
| `project.declarations.integration.doctest` | 15 |
| `project.declarations.integration.ext` | 5 |
| `project.declarations.integration.ext_data` | 5 |
| `project.declarations.integration.features` | 62 |
| `project.declarations.integration.interacts` | 9 |
| `project.declarations.integration.interfaces` | 59 |
| `project.declarations.integration.libs` | 116 |
| `project.declarations.integration.parallel` | 9 |
| `project.declarations.integration.plot` | 52 |
| `project.declarations.integration.repl` | 46 |
| `project.declarations.integration.tests` | 93 |
| `project.declarations.integration.typeset` | 8 |
| `project.exports` | 7 |
| `project.generation` | 4 |
| `project.guards` | 10 |
| `project.packaging` | 8 |
| `project.pari` | 5 |
| `project.refinement` | 8 |
| `project.workflow` | 16 |

The following counts concern excluded entries within the named prefixes or exact root paths. Implementation files under the same prefix remain in the census. These exclusions do not omit implementation based on a generic filename filter.

| Prefix or exact path | Excluded entries | Classification |
|---|---:|---|
| `.agents/` | 149 | Narrative/reference text or stored data; implementation/configuration files are retained separately |
| `.agents/` | 2 | Non-code assets or stored data; not implementation |
| `.claude/` | 9 | Narrative/reference text or stored data; implementation/configuration files are retained separately |
| `.specify/` | 6 | Narrative/reference text or stored data; implementation/configuration files are retained separately |
| `.stub-refine/` | 1 | Non-code assets or stored data; not implementation |
| `AGENTS.md` | 1 | Repository instructions or narrative documentation |
| `CATEGORY_TYPES.md` | 1 | Narrative/reference text or stored data; implementation/configuration files are retained separately |
| `README.md` | 1 | Repository instructions or narrative documentation |
| `STUB_QUALITY_STATUS.json` | 1 | Stored quality-report output; not implementation or architecture evidence |
| `TYPE_REFINEMENT_PHASES.md` | 1 | Narrative/reference text or stored data; implementation/configuration files are retained separately |
| `docs/` | 1 | Narrative/reference text or stored data; implementation/configuration files are retained separately |
| `sage-src` | 1 | Pinned external source gitlink; not a file in this tree |

## Regenerating the standard model exports

The canonical model is [model.c4](docs/architecture/model.c4). [Rendered views](docs/architecture/README.md) and [native model JSON](docs/architecture/model.json) are generated by LikeC4 1.61.1. From the repository root, with Node >=22.23.3:

```sh
npx --yes likec4@1.61.1 validate --max-warnings 0 docs/architecture
npx --yes likec4@1.61.1 export markdown docs/architecture
npx --yes likec4@1.61.1 export json --pretty --skip-layout -o docs/architecture/model.json docs/architecture
```

The model was validated and both exports were regenerated. This documentation change does not execute mathematical workloads or claim runtime test results.
