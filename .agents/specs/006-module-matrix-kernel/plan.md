# Implementation Plan: Modules, free modules and generic matrices

**Spec**: [spec.md](spec.md) | **Tasks**: [tasks.md](tasks.md) | **Source**: Sage gitlink 6152ff51090be37e6bf503cc062bc9d7e1ca0f6c (see `.agents/plan.md`)

## Summary

Jointly stabilize the cyclic generic vector/matrix/module boundary, including module category membership distinct from nominal implementation classes, scalar and element parameters, matrix-space owners, linear maps, kernels, images and base change. Native implementations must refine these contracts rather than force a change to the generic interface.

## Technical Context

PEP 561 .pyi sidecar for the pinned Sage develop; source root `sage-src/src/sage/`, stub root `sage-stubs/`; native declarations are read-only context. Use the repository's existing Sage container, mypy, basedpyright, Ruff, AST checks and Semgrep. No toolchain or validation relaxation.

## Constitution Check

- Prerequisites: [003 Ring, field, ideal and scalar kernel](../003-ring-kernel/spec.md), [005 Polynomial parent, element, ideal and constructor kernel](../005-polynomial-kernel/spec.md), [002 Sets, enumeration and elementary algebraic categories](../002-sets-and-algebraic-categories/spec.md). Finish those contracts before dependent work. Inspect both source and actual consumers; do not order a feature solely by import edges in existing stubs.
- Ownership: literal module paths in tasks.md are exclusive. If a prerequisite signature creates a genuine mutual type dependency, reconcile both owners before completion; no temporary generic fallback or unrelated edits.
- Source-grounded method ownership: CATEGORY_TYPES.md and AGENTS.md apply to every module. Source coverage and direct public API parity include existing files.
- Checks: use the public `just check-file FILE` or `just test-file FILE` during editing; commit and push to trigger private gates; keep the repository's full-tree CI intact. Existing unrelated errors must not be hidden or treated as passing.

## Project Structure

The source and destination paths are specified literally in tasks.md. A source entry such as `structure/parent.pyx` is read at `sage-src/src/sage/structure/parent.pyx` and implemented at `sage-stubs/structure/parent.pyi`. Additional existing stubs are explicitly flagged for source/export audit rather than assumed public source modules.

## Implementation

Work in the task order. For each ownership batch, enumerate and resolve every directly defined public API against pinned source; implement the complete batch and verify it with feature-specific consumer assertions and runtime evidence. Read cross-batch source as needed before committing; never fill a dependency with a placeholder. Batch grouping follows mathematical families and actual subdirectories; a large mutually dependent family may require a single coordinated change.

Feature acceptance: Reuse scripts/check_free_module_kernel.py, typing_tests/free_module_kernel/scalars_and_vectors.py and typing-tests/matrix_owner_dispatch_*, matrix_inverse_result_*, matrix_polynomial_dispatch_*. Test change_ring, row/column vectors, matrix multiplication, inverse over nonfields, morphism endpoints and incompatible scalars.

Use the existing strict gates and preserve all established mathematical consumer relationships. Complete the final task only after the whole feature is verified. No implementation is claimed by these planning documents.
