# Implementation Plan: Crystals and rigged configurations

**Spec**: [spec.md](spec.md) | **Tasks**: [tasks.md](tasks.md) | **Source**: Sage gitlink 6152ff51090be37e6bf503cc062bc9d7e1ca0f6c (see `.agents/plan.md`)

## Summary

Preserve weight and crystal index sets and operator return types, including partial raising/lowering maps. Complete the crystal and rigged-configuration source subtrees.

## Technical Context

PEP 561 .pyi sidecar for the pinned Sage develop; source root `sage-src/src/sage/`, stub root `sage-stubs/`; native declarations are read-only context. Use the repository's existing Sage container, mypy, basedpyright, Ruff, AST checks and Semgrep. No toolchain or validation relaxation.

## Constitution Check

- Prerequisites: [020 Root systems, Weyl and Coxeter groups](../020-root-systems/spec.md), [019 Combinatorial enumeration and primitive objects](../019-enumerative-combinatorics/spec.md), [021 Symmetric and quasisymmetric functions, species and combinatorial algebras](../021-symmetric-functions/spec.md). Finish those contracts before dependent work. Inspect both source and actual consumers; do not order a feature solely by import edges in existing stubs.
- Ownership: literal module paths in tasks.md are exclusive. If a prerequisite signature creates a genuine mutual type dependency, reconcile both owners before completion; no temporary generic fallback or unrelated edits.
- Source-grounded method ownership: CATEGORY_TYPES.md and AGENTS.md apply to every module. Source coverage and direct public API parity include existing files.
- Checks: use the public `just check-file FILE` or `just test-file FILE` during editing; commit and push to trigger private gates; keep the repository's full-tree CI intact. Existing unrelated errors must not be hidden or treated as passing.

## Project Structure

The source and destination paths are specified literally in tasks.md. A source entry such as `structure/parent.pyx` is read at `sage-src/src/sage/structure/parent.pyx` and implemented at `sage-stubs/structure/parent.pyi`. Additional existing stubs are explicitly flagged for source/export audit rather than assumed public source modules.

## Implementation

Work in the task order. For each ownership batch, enumerate and resolve every directly defined public API against pinned source; implement the complete batch and verify it with feature-specific consumer assertions and runtime evidence. Read cross-batch source as needed before committing; never fill a dependency with a placeholder. Batch grouping follows mathematical families and actual subdirectories; a large mutually dependent family may require a single coordinated change.

Feature acceptance: Test crystal weight, tensor products, undefined operators, tableaux/rigged bijections and weight-indexed enumeration.

Use the existing strict gates and preserve all established mathematical consumer relationships. Complete the final task only after the whole feature is verified. No implementation is claimed by these planning documents.
