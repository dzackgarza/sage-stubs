# Implementation Plan: Algebra, coalgebra and Hopf structures; basic constructions

**Spec**: [spec.md](spec.md) | **Tasks**: [tasks.md](tasks.md) | **Source**: Sage gitlink 9860d3b46694f9a9cda1ea750fb36b9f9bcde89e (see `.agents/plan.md`)

## Summary

Use category-owned algebra/module methods, scalar and basis types, coproduct and tensor targets, unit and counit types, and separate presentations from quotient elements.

## Technical Context

PEP 561 .pyi sidecar for the pinned Sage develop; source root `sage-src/src/sage/`, stub root `sage-stubs/`; native declarations are read-only context. Use the repository's existing Sage container, mypy, basedpyright, Ruff, AST checks and Semgrep. No toolchain or validation relaxation.

## Constitution Check

- Prerequisites: [006 Modules, free modules and generic matrices](../006-module-matrix-kernel/spec.md), [005 Polynomial parent, element, ideal and constructor kernel](../005-polynomial-kernel/spec.md), [016 Abstract, finitely presented and abelian groups](../016-abstract-and-abelian-groups/spec.md). Finish those contracts before dependent work. Inspect both source and actual consumers; do not order a feature solely by import edges in existing stubs.
- Ownership: literal module paths in tasks.md are exclusive. If a prerequisite signature creates a genuine mutual type dependency, reconcile both owners before completion; no temporary generic fallback or unrelated edits.
- Source-grounded method ownership: CATEGORY_TYPES.md and AGENTS.md apply to every module. Source coverage and direct public API parity include existing files.
- Checks: use the public `just check-file FILE` or `just test-file FILE` during editing; commit and push to trigger private gates; keep the repository's full-tree CI intact. Existing unrelated errors must not be hidden or treated as passing.

## Project Structure

The source and destination paths are specified literally in tasks.md. A source entry such as `structure/parent.pyx` is read at `sage-src/src/sage/structure/parent.pyx` and implemented at `sage-stubs/structure/parent.pyi`. Additional existing stubs are explicitly flagged for source/export audit rather than assumed public source modules.

## Implementation

Work in the task order. For each ownership batch, enumerate and resolve every directly defined public API against pinned source; implement the complete batch and verify it with feature-specific consumer assertions and runtime evidence. Read cross-batch source as needed before committing; never fill a dependency with a placeholder. Batch grouping follows mathematical families and actual subdirectories; a large mutually dependent family may require a single coordinated change.

Feature acceptance: Check associative/nonassociative, graded, coalgebra/Hopf and based algebra consumers, tensor and group algebra construction, quotient and augmentation maps.

Use the existing strict gates and preserve all established mathematical consumer relationships. Complete the final task only after the whole feature is verified. No implementation is claimed by these planning documents.
