# Implementation Plan: Categorical kernel: parents, elements, maps and coercion

**Spec**: [spec.md](spec.md) | **Tasks**: [tasks.md](tasks.md) | **Source**: Sage gitlink 6152ff51090be37e6bf503cc062bc9d7e1ca0f6c (see `.agents/plan.md`)

## Summary

The Parent/Element construction and ownership relationship, category membership, category-provided method ownership, map and homset endpoints, composition, coercion and action dispatch must agree across the entire mutually dependent kernel. Keep actual runtime ancestry distinct from category-provider edges; distinguish construction from coercion and ordinary maps from morphisms. Do not put methods on bare Parent merely because a concrete category supplies them.

## Technical Context

PEP 561 .pyi sidecar for the pinned Sage develop; source root `sage-src/src/sage/`, stub root `sage-stubs/`; native declarations are read-only context. Use the repository's existing Sage container, mypy, basedpyright, Ruff, AST checks and Semgrep. No toolchain or validation relaxation.

## Constitution Check

- Prerequisites: None. Finish those contracts before dependent work. Inspect both source and actual consumers; do not order a feature solely by import edges in existing stubs.
- Ownership: literal module paths in tasks.md are exclusive. If a prerequisite signature creates a genuine mutual type dependency, reconcile both owners before completion; no temporary generic fallback or unrelated edits.
- Source-grounded method ownership: CATEGORY_TYPES.md and AGENTS.md apply to every module. Source coverage and direct public API parity include existing files.
- Checks: each task meets the Acceptance section of tasks.md. During editing use `just check-file FILE` and `just test-file FILE`; runtime witnesses run with `SAGE_BIN=~/.local/bin/sage` (the reproducible Sage container); basedpyright contracts run through `just test-ci contracts-pyright`. The full-tree comparison runs once per group attempt, never after single edits. Existing unrelated errors must not be hidden or treated as passing.

## Project Structure

The source and destination paths are specified literally in tasks.md. A source entry such as `structure/parent.pyx` is read at `sage-src/src/sage/structure/parent.pyx` and implemented at `sage-stubs/structure/parent.pyi`. Additional existing stubs are explicitly flagged for source/export audit rather than assumed public source modules.

## Implementation

Work in the task order. For each ownership batch, enumerate and resolve every directly defined public API against pinned source; implement the complete batch and verify it with feature-specific consumer assertions and runtime evidence. Read cross-batch source as needed before committing; never fill a dependency with a placeholder. Batch grouping follows mathematical families and actual subdirectories; a large mutually dependent family may require a single coordinated change.

Feature acceptance: Check Parent[E](input) → E, E.parent() with the correct owner, Hom(A,B) and Map[A,B] composition/call/domain/codomain, category axioms and dynamic classes, distinct domain/codomain examples, and native coercion/factory dispatch. Reuse typing_tests/category_kernel/homset.py, scripts/check_category_kernel.py, typing-tests/element_ownership.py and unique_representation_*.

Use the existing strict gates and preserve all established mathematical consumer relationships. Complete the final task only after the whole feature is verified. No implementation is claimed by these planning documents.
