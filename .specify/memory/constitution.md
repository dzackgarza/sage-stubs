# sage-stubs Constitution

## I. Source is the specification
The source authority is upstream sagemath/sage develop head, merged into dzackgarza/sage develop, built into the research image `ghcr.io/dzackgarza/sage:develop`, and pinned as the `sage-src` gitlink (now 9860d3b46694f9a9cda1ea750fb36b9f9bcde89e, Sage 11.0.rc0). Read .py/.pyx implementations, docstrings and relevant .pxd declarations before writing. Enumerate directly defined public APIs and aliases, preserve native inheritance and runtime category-provider edges, and justify every signature at source. Do not fabricate APIs or mistake file presence for parity.

## II. Mathematical ownership and precision
Use CATEGORY_TYPES.md and AGENTS.md: distinguish categories, objects, parents, elements, scalar/coefficient types, maps and morphisms. Category guarantees come from inherited method providers, not representative implementation classes. Preserve parameter relationships, overload dispatch and genuine result-domain changes; no universal Element, object or Any as a substitute for a known domain. No suppressions, casts, or invented nominal ancestry.

## III. Foundation-first closure
Features are coherent mathematical interfaces with exclusive literal file ownership. Finish the dependency contracts before dependent implementations; resolve genuine mutually recursive types together. A downstream feature cannot redefine an upstream abstraction to satisfy a local checker. If a source-proven prerequisite is absent, finish that prerequisite in its owning feature first, update dependencies and rerun affected consumer contracts. Mere import references are not evidence of mathematical precedence.

## IV. Evidence and complete acceptance
Each task covers every listed source module, including existing stubs. Read source, enumerate, resolve, implement and run strict mypy and basedpyright consumer contracts. Reconciliation with the running Sage is not part of a task: an automated job runs stubtest and runtime checks against the published research image independently of the task loop, and its findings are triaged into repair tasks. Keep all existing lint, semantic audit, Semgrep and full-tree CI gates. No new suppressions, changed gate settings or placeholder stubs; by owner decision (2026-12-10) the push hook rejects a touched stub that has more strict mypy errors than at revision 8e19151, not every stub with an error. A feature is complete only when all its tasks and its feature-wide acceptance checks are complete; a red global gate remains red and must be remediated, never waived. Final release requires just check green on the full tree and source/runtime parity, established by the reconciliation job.

## V. One queue
The Spec Kit tasks.md checkboxes are the only outstanding-work queue. Historic phase cards are provenance, not executable work. Use the dependency-ordered feature index, claim a ready feature task, and land checked tasks with their source-grounded changes and evidence. Never tick a task based on a generated skeleton or historical coverage.

**Version**: 1.1.0 | **Ratified**: 2026-12-04 | **Last Amended**: 2026-12-10
