# Sage develop parity: dependency-ordered Spec Kit features

The authoritative work queue is `just queue`, derived from [Spec Kit feature tasks](specs/). The previous eighteen phase cards and sweep queue are historical evidence only; do not claim work there. Preserve their source citations and the existing exemption file. No completion status has been migrated merely from a coverage claim.

## Planning baseline

- Repository baseline: `c2c1ac791b8f526b246d2a10fe8b35a6b7edafe4`.
- Source gitlink: `9860d3b46694f9a9cda1ea750fb36b9f9bcde89e` (dzackgarza/sage develop merged with upstream sagemath/sage develop 8c9249af, Sage 11.0.rc0; repinned 2026-12-10, earlier 6152ff5 and `68d7e0e4d056f82449c8daeca7e7c21b0691c8c7`, 10.10.beta8). The inventory counts below were taken at the earlier pin. Complete recursive Git tree retrieved from the upstream GitHub Git Trees API (not truncated). The local submodule was not initialized; these are verified literal source paths, not a claim that their implementations have been reviewed.
- Current coverage filter yields 2754 source module keys, 121 existing exemptions and **2633 in-scope modules**, of which 2618 have a stub and 15 lack one. File presence is not semantic completion. Every in-scope module and existing non-initializer Sage stub belongs to exactly one feature.
- Existing exclusions and stub-only/export paths are reviewed, not silently deleted. Package initializers and exempt modules without stubs are audited in the final feature.

## Prerequisite for new stub work

Complete the [repair tasks and T900](specs/001-categorical-kernel/tasks.md#repair-existing-interfaces-before-extending-coverage) first. Fix existing declarations until both stub trees and their static consumer contracts pass type and lint checks. Preserve that result at every task boundary. A smaller, correctly typed interface takes priority over adding more declarations.

## Dependency ordering

The front of the graph is deliberately small and deep: category/owner/map/coercion kernel → sets and algebraic categories → scalar/ring kernel → generic polynomial and matrix/module interfaces → concrete arithmetic, matrix and module families. Foreign library boundaries are established before consumers. Category providers are assigned to the corresponding mathematical family, not bulk-completed as an isolated directory. Higher mathematics depends on those interfaces. A broad late feature never gets to redefine an upstream owner.

An AST scan of current stub imports gives the reason for prioritizing these owners (counts of explicit from-import occurrences): Element 912, Parent 531, Integer 525, Ring 287, Polynomial 232, SageObject 202, Category 191, Rational 139, free-module elements 134, Morphism 131, generic FreeModule 113, Matrix0 107, symbolic Expression 91. Existing stubs are diagnostic evidence, not proof of Sage contracts.

The sequence represents **contract** dependencies, not an acyclic claim about Sage imports. Actual source may reveal mutually recursive annotations. In that case reconcile the real boundary together, keep one owner for each file, and update the prerequisite graph rather than introduce temporary erased types. A mere import of an advanced type does not require completing the entire advanced domain before the foundational API; the source-backed part of that type's contract must already be valid. Inspect and complete the necessary owner contract first.

| ID | Feature | Requires completed features | In-scope modules | Other existing stubs |
|---|---|---|---:|---:|
| 001 | [Categorical kernel: parents, elements, maps and coercion](specs/001-categorical-kernel/spec.md) | — | 54 | 18 |
| 002 | [Sets, enumeration and elementary algebraic categories](specs/002-sets-and-algebraic-categories/spec.md) | 001 | 61 | 12 |
| 003 | [Ring, field, ideal and scalar kernel](specs/003-ring-kernel/spec.md) | 001, 002 | 67 | 3 |
| 004 | [Core native library boundaries](specs/004-native-boundaries/spec.md) | 001 | 61 | 1 |
| 005 | [Polynomial parent, element, ideal and constructor kernel](specs/005-polynomial-kernel/spec.md) | 003, 004 | 24 | 0 |
| 006 | [Modules, free modules and generic matrices](specs/006-module-matrix-kernel/spec.md) | 003, 005, 002 | 45 | 5 |
| 007 | [Finite fields, residue rings and real/complex scalar fields](specs/007-finite-and-real-fields/spec.md) | 003, 004, 005 | 44 | 0 |
| 008 | [Symbolic expression and function kernel](specs/008-symbolic-kernel/spec.md) | 003, 007, 005 | 20 | 7 |
| 009 | [Concrete dense and sparse matrix/vector implementations](specs/009-matrix-vector-backends/spec.md) | 006, 007, 004, 008 | 59 | 1 |
| 010 | [Polynomial algorithms and concrete backends](specs/010-polynomial-backends/spec.md) | 005, 007, 009, 004 | 72 | 1 |
| 011 | [Number fields, orders, ideals and algebraic numbers](specs/011-number-fields/spec.md) | 003, 010, 009, 004 | 31 | 0 |
| 012 | [Valuations, completions and p-adic arithmetic](specs/012-valuations-and-padics/spec.md) | 011, 007, 005 | 64 | 2 |
| 013 | [Formal series, Tate algebras and asymptotic rings](specs/013-series-and-asymptotics/spec.md) | 010, 012 | 27 | 0 |
| 014 | [Function fields and Drinfeld modules](specs/014-function-fields/spec.md) | 011, 012, 010 | 49 | 10 |
| 015 | [Presented modules, tensors and quadratic forms](specs/015-presented-modules-and-forms/spec.md) | 006, 009, 011 | 78 | 0 |
| 016 | [Abstract, finitely presented and abelian groups](specs/016-abstract-and-abelian-groups/spec.md) | 002, 003, 004 | 32 | 0 |
| 017 | [Permutation, matrix and arithmetic groups](specs/017-permutation-matrix-groups/spec.md) | 016, 009, 011 | 60 | 1 |
| 018 | [Algebra, coalgebra and Hopf structures; basic constructions](specs/018-algebra-categories-and-core/spec.md) | 006, 005, 016 | 55 | 12 |
| 019 | [Combinatorial enumeration and primitive objects](specs/019-enumerative-combinatorics/spec.md) | 002, 003, 005 | 98 | 1 |
| 020 | [Root systems, Weyl and Coxeter groups](specs/020-root-systems/spec.md) | 019, 017, 015 | 64 | 4 |
| 021 | [Symmetric and quasisymmetric functions, species and combinatorial algebras](specs/021-symmetric-functions/spec.md) | 018, 019, 010 | 67 | 0 |
| 022 | [Lie, conformal, Kac–Moody and quantum algebras](specs/022-lie-and-quantum/spec.md) | 018, 020 | 64 | 12 |
| 023 | [Hecke, Steenrod and remaining specialized algebras](specs/023-specialized-algebras/spec.md) | 018, 020, 021, 022 | 30 | 0 |
| 024 | [Crystals and rigged configurations](specs/024-crystals-and-combinatorics/spec.md) | 020, 019, 021 | 63 | 2 |
| 025 | [Designs, cluster quivers and residual combinatorial algorithms](specs/025-designs-and-combinatorial-algorithms/spec.md) | 019, 021, 020, 009 | 108 | 1 |
| 026 | [Graphs, matroids and quivers](specs/026-graphs-and-matroids/spec.md) | 019, 006 | 127 | 1 |
| 027 | [Chain complexes, simplicial objects and topology](specs/027-homology-and-topology/spec.md) | 015, 026 | 39 | 1 |
| 028 | [Convex, polyhedral and lattice geometry](specs/028-convex-and-lattice-geometry/spec.md) | 015, 009, 011 | 88 | 1 |
| 029 | [Scheme, point and morphism kernel](specs/029-scheme-kernel/spec.md) | 010, 011, 018 | 35 | 0 |
| 030 | [Algebraic curves, elliptic and hyperelliptic curves](specs/030-curves-and-elliptic/spec.md) | 029, 014, 011, 015 | 99 | 0 |
| 031 | [Toric schemes, Berkovich geometry and dynamics](specs/031-toric-and-dynamical/spec.md) | 029, 028, 012 | 36 | 0 |
| 032 | [Arithmetic groups, Hecke modules and modular symbols](specs/032-hecke-and-modular-symbols/spec.md) | 015, 011, 017 | 44 | 1 |
| 033 | [Modular forms, abelian varieties and arithmetic analytic constructions](specs/033-modular-forms/spec.md) | 032, 030, 013, 014 | 85 | 0 |
| 034 | [Calculus and special functions](specs/034-symbolic-and-calculus/spec.md) | 008 | 37 | 0 |
| 035 | [Manifolds, differential geometry and vector bundles](specs/035-manifolds/spec.md) | 015, 034, 027 | 70 | 1 |
| 036 | [Coding, cryptography and discrete optimization](specs/036-applied-mathematics/spec.md) | 026, 007, 010 | 91 | 0 |
| 037 | [Numerical mathematics, probability and statistics](specs/037-numerics-and-statistics/spec.md) | 009, 034 | 43 | 0 |
| 038 | [Remaining external library wrappers and interfaces](specs/038-external-interfaces/spec.md) | 004, 034, 017 | 80 | 0 |
| 039 | [Utilities, containers, feature discovery and infrastructure](specs/039-utilities-and-infrastructure/spec.md) | 001, 002 | 155 | 20 |
| 040 | [Plotting, REPL, documentation and remaining nonmathematical surface](specs/040-presentation-and-tooling/spec.md) | 039, 034, 037, 038 | 208 | 0 |
| 041 | [Residual category surface, re-exports and release parity](specs/041-category-residue-and-release/spec.md) | 001, 002, 003, 004, 005, 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016, 017, 018, 019, 020, 021, 022, 023, 024, 025, 026, 027, 028, 029, 030, 031, 032, 033, 034, 035, 036, 037, 038, 039, 040 | 0 | 39 |

## Execution

1. Consult the feature index and dependency statuses. Maintainers may use the private `just queue` report (or `just queue --all` for waiting features).
2. Select the earliest ready task. Read its spec, plan and literal source paths; initialize the pinned source with the repository's existing setup procedure before implementation. To select a feature for the actual Spec Kit workflow, set `SPECIFY_FEATURE_DIRECTORY=.agents/specs/NNN-feature-name` and invoke the corresponding Spec Kit skills. This location uses Spec Kit's supported directory override and honors the existing guardrail that plans live under .agents.
3. Follow AGENTS.md and the constitution. Read full source and native declarations; resolve signatures and land complete implementation tasks with evidence; check the task in the same change. Keep task checkboxes as the only status source. A feature is complete only when every task, including final acceptance, is checked.
4. Use the unchanged strict full-tree gates; never generate skeletons, erase types or relax checks. The full parity release must pass all repository gates.

The ordering is a dependency-constrained priority, not a mandate to serialize disjoint ready features. Work on different ready features may proceed concurrently if ownership and prerequisite contracts do not overlap.
