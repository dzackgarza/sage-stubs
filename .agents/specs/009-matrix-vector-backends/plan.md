# Implementation Plan: Concrete dense and sparse matrix/vector implementations

**Spec**: [spec.md](spec.md) | **Tasks**: [tasks.md](tasks.md) | **Source**: Sage gitlink 6152ff51090be37e6bf503cc062bc9d7e1ca0f6c (see `.agents/plan.md`)

## Summary

Preserve the owner, coefficient domain and result-type changes for every matrix and vector backend; match native class hierarchy and constructor dispatch, including integer inverse and determinant, modular and polynomial matrices.

## Technical Context

PEP 561 .pyi sidecar for the pinned Sage develop; source root `sage-src/src/sage/`, stub root `sage-stubs/`; native declarations are read-only context. Use the repository's existing Sage container, mypy, basedpyright, Ruff, AST checks and Semgrep. No toolchain or validation relaxation.

## Constitution Check

- Prerequisites: [006 Modules, free modules and generic matrices](../006-module-matrix-kernel/spec.md), [007 Finite fields, residue rings and real/complex scalar fields](../007-finite-and-real-fields/spec.md), [004 Core native library boundaries](../004-native-boundaries/spec.md), [008 Symbolic expression and function kernel](../008-symbolic-kernel/spec.md). Finish those contracts before dependent work. Inspect both source and actual consumers; do not order a feature solely by import edges in existing stubs.
- Ownership: literal module paths in tasks.md are exclusive. If a prerequisite signature creates a genuine mutual type dependency, reconcile both owners before completion; no temporary generic fallback or unrelated edits.
- Source-grounded method ownership: CATEGORY_TYPES.md and AGENTS.md apply to every module. Source coverage and direct public API parity include existing files.
- Checks: use the public `just check-file FILE` or `just test-file FILE` during editing; commit and push to trigger private gates; keep the repository's full-tree CI intact. Existing unrelated errors must not be hidden or treated as passing.

## Project Structure

The source and destination paths are specified literally in tasks.md. A source entry such as `structure/parent.pyx` is read at `sage-src/src/sage/structure/parent.pyx` and implemented at `sage-stubs/structure/parent.pyi`. Additional existing stubs are explicitly flagged for source/export audit rather than assumed public source modules.

## Implementation

Work in the task order. For each ownership batch, enumerate and resolve every directly defined public API against pinned source; implement the complete batch and verify it with feature-specific consumer assertions and runtime evidence. Read cross-batch source as needed before committing; never fill a dependency with a placeholder. Batch grouping follows mathematical families and actual subdirectories; a large mutually dependent family may require a single coordinated change.

Feature acceptance: Run typing-tests/dense_matrix_owner_*, matrix_inverse_result_*, matrix_polynomial_dispatch_*; check same-ring arithmetic, cross-ring change, sparse/dense, finite-field and integer/rational results.

Use the existing strict gates and preserve all established mathematical consumer relationships. Complete the final task only after the whole feature is verified. No implementation is claimed by these planning documents.
