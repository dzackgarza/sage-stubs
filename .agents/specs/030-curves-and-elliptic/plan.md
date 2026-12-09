# Implementation Plan: Algebraic curves, elliptic and hyperelliptic curves

**Spec**: [spec.md](spec.md) | **Tasks**: [tasks.md](tasks.md) | **Source**: Sage gitlink 6152ff51090be37e6bf503cc062bc9d7e1ca0f6c (see `.agents/plan.md`)

## Summary

Preserve base fields, curve point parent types, Jacobians, divisors, isogeny domain/codomain, Weierstrass coordinates, and exact arithmetic versus numerical periods.

## Technical Context

PEP 561 .pyi sidecar for the pinned Sage develop; source root `sage-src/src/sage/`, stub root `sage-stubs/`; native declarations are read-only context. Use the repository's existing Sage container, mypy, basedpyright, Ruff, AST checks and Semgrep. No toolchain or validation relaxation.

## Constitution Check

- Prerequisites: [029 Scheme, point and morphism kernel](../029-scheme-kernel/spec.md), [014 Function fields and Drinfeld modules](../014-function-fields/spec.md), [011 Number fields, orders, ideals and algebraic numbers](../011-number-fields/spec.md), [015 Presented modules, tensors and quadratic forms](../015-presented-modules-and-forms/spec.md). Finish those contracts before dependent work. Inspect both source and actual consumers; do not order a feature solely by import edges in existing stubs.
- Ownership: literal module paths in tasks.md are exclusive. If a prerequisite signature creates a genuine mutual type dependency, reconcile both owners before completion; no temporary generic fallback or unrelated edits.
- Source-grounded method ownership: CATEGORY_TYPES.md and AGENTS.md apply to every module. Source coverage and direct public API parity include existing files.
- Checks: use the public `just check-file FILE` or `just test-file FILE` during editing; commit and push to trigger private gates; keep the repository's full-tree CI intact. Existing unrelated errors must not be hidden or treated as passing.

## Project Structure

The source and destination paths are specified literally in tasks.md. A source entry such as `structure/parent.pyx` is read at `sage-src/src/sage/structure/parent.pyx` and implemented at `sage-stubs/structure/parent.pyi`. Additional existing stubs are explicitly flagged for source/export audit rather than assumed public source modules.

## Implementation

Work in the task order. For each ownership batch, enumerate and resolve every directly defined public API against pinned source; implement the complete batch and verify it with feature-specific consumer assertions and runtime evidence. Read cross-batch source as needed before committing; never fill a dependency with a placeholder. Batch grouping follows mathematical families and actual subdirectories; a large mutually dependent family may require a single coordinated change.

Feature acceptance: Test curves over QQ and finite fields, elliptic point arithmetic, isogenies, Jacobians, base extension and hyperelliptic point types.

Use the existing strict gates and preserve all established mathematical consumer relationships. Complete the final task only after the whole feature is verified. No implementation is claimed by these planning documents.
