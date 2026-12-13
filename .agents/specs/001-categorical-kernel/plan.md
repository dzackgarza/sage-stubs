# Implementation Plan: Categorical kernel: parents, elements, maps and coercion

**Spec**: [spec.md](spec.md) | **Tasks**: [tasks.md](tasks.md) | **Source**: Sage gitlink 9860d3b46694f9a9cda1ea750fb36b9f9bcde89e (see `.agents/plan.md`)

## Summary

The Parent/Element construction and ownership relationship, category membership, category-provided method ownership, map and homset endpoints, composition, coercion and action dispatch must agree across the entire mutually dependent kernel. Keep actual runtime ancestry distinct from category-provider edges; distinguish construction from coercion and ordinary maps from morphisms. Do not put methods on bare Parent merely because a concrete category supplies them.

## Technical Context

PEP 561 .pyi sidecar for the pinned Sage develop; source root `sage-src/src/sage/`, stub root `sage-stubs/`; native declarations are read-only context. Use mypy, basedpyright, Ruff, AST checks and Semgrep. No toolchain or validation relaxation.

## Constitution Check

- Prerequisite for new stub work: T900. Repair the existing tree first. Inspect both source and actual consumers; do not order a feature solely by import edges in existing stubs.
- Ownership: literal module paths in tasks.md are exclusive. If a prerequisite signature creates a genuine mutual type dependency, reconcile both owners before completion; no temporary generic fallback or unrelated edits.
- Source-grounded method ownership: CATEGORY_TYPES.md and AGENTS.md apply to every module. Source coverage and direct public API parity include existing files.
- The implementer obtains the current unit from Spec Kit, edits code and advances the run. The private commit recipe checks the staged tree and returns diagnostics. Resolve failures before moving on. Runtime reconciliation remains independent under constitution IV.

## Project Structure

The source and destination paths are specified literally in tasks.md. A source entry such as `structure/parent.pyx` is read at `sage-src/src/sage/structure/parent.pyx` and implemented at `sage-stubs/structure/parent.pyi`. Additional existing stubs are explicitly flagged for source/export audit rather than assumed public source modules.

## Implementation

Start with the repair units in [tasks.md](tasks.md). Restore existing declarations before adding any missing ones. T900 requires zero type and lint errors across the tree. A passing subset or a historical error count cannot satisfy this prerequisite. Keep the tree clean at every subsequent task. For each ownership batch, enumerate and resolve every directly defined public API against pinned source; implement the complete batch and verify it with feature-specific static consumer assertions. Read cross-batch source as needed before committing; never fill a dependency with a placeholder. Batch grouping follows mathematical families and actual subdirectories; a large mutually dependent family may require a single coordinated change.

Feature acceptance: Check Parent[E](input) → E, E.parent() with the correct owner, Hom(A,B) and Map[A,B] composition/call/domain/codomain, category axioms and dynamic classes, distinct domain/codomain examples, and native coercion/factory dispatch. Reuse typing_tests/category_kernel/homset.py, scripts/check_category_kernel.py, typing-tests/element_ownership.py and typing-tests/unique_representation_types.py.

Use the existing strict gates and preserve all established mathematical consumer relationships. Complete the final task only after the whole feature is verified. No implementation is claimed by these planning documents.
