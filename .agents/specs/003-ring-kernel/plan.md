# Implementation Plan: Ring, field, ideal and scalar kernel

**Spec**: [spec.md](spec.md) | **Tasks**: [tasks.md](tasks.md) | **Source**: Sage gitlink 9860d3b46694f9a9cda1ea750fb36b9f9bcde89e (see `.agents/plan.md`)

## Summary

Stabilize Ring/Field and element families, ring-category guarantees, ring maps and ideals, quotient/localization/fraction constructions, ZZ and QQ. Preserve coefficient, base-ring and element relationships; an extension need not have the original element type. Distinguish ideal ownership from the ambient ring and a quotient element from its representative.

## Technical Context

PEP 561 .pyi sidecar for the pinned Sage develop; source root `sage-src/src/sage/`, stub root `sage-stubs/`; native declarations are read-only context. Use the repository's existing Sage container, mypy, basedpyright, Ruff, AST checks and Semgrep. No toolchain or validation relaxation.

## Constitution Check

- Prerequisites: [001 Categorical kernel: parents, elements, maps and coercion](../001-categorical-kernel/spec.md), [002 Sets, enumeration and elementary algebraic categories](../002-sets-and-algebraic-categories/spec.md). Finish those contracts before dependent work. Inspect both source and actual consumers; do not order a feature solely by import edges in existing stubs.
- Ownership: literal module paths in tasks.md are exclusive. If a prerequisite signature creates a genuine mutual type dependency, reconcile both owners before completion; no temporary generic fallback or unrelated edits.
- Source-grounded method ownership: CATEGORY_TYPES.md and AGENTS.md apply to every module. Source coverage and direct public API parity include existing files.
- Checks: use the public `just check-file FILE` or `just test-file FILE` during editing; commit and push to trigger private gates; keep the repository's full-tree CI intact. Existing unrelated errors must not be hidden or treated as passing.

## Project Structure

The source and destination paths are specified literally in tasks.md. A source entry such as `structure/parent.pyx` is read at `sage-src/src/sage/structure/parent.pyx` and implemented at `sage-stubs/structure/parent.pyi`. Additional existing stubs are explicitly flagged for source/export audit rather than assumed public source modules.

## Implementation

Work in the task order. For each ownership batch, enumerate and resolve every directly defined public API against pinned source; implement the complete batch and verify it with feature-specific consumer assertions and runtime evidence. Read cross-batch source as needed before committing; never fill a dependency with a placeholder. Batch grouping follows mathematical families and actual subdirectories; a large mutually dependent family may require a single coordinated change.

Feature acceptance: Reuse typing_tests/ring_kernel/parents_and_homomorphisms.py and scripts/check_ring_kernel.py; test integer/rational construction, ZZ→QQ, ideals/quotients, fraction inclusion, morphism endpoints and mixed arithmetic with distinct input and result types.

Use the existing strict gates and preserve all established mathematical consumer relationships. Complete the final task only after the whole feature is verified. No implementation is claimed by these planning documents.
