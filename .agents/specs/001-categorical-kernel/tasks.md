# Tasks: Categorical kernel: parents, elements, maps and coercion

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: — complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is one commit. A module task is complete when its stub meets the Acceptance section below for that module; a group acceptance task is complete when the group's contracts pass and the full tree is clean under FR-008. The scaffolding tasks T000b, T000c, T000e, T000d and T000f land before implementation. The planner owns [runtime reconciliation](reconciliation/tasks.md) independently under constitution IV. Tasks are ordered as listed. `structure/element.pyx` and `structure/parent.pyx` are mutually recursive: their two tasks land in one commit.

## Acceptance

Every module task:

1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.
2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.
3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing.

Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic.

Every group acceptance task:

1. The group's static contract file passes `just test-file` (mypy and basedpyright). It holds the cases of spec.md's relationship table and negative list that the task names, the positive cases with `assert_type`, and the negative cases as lines that must fail, marked `# type: ignore[CODE]  # pyright: ignore[RULE]`; both analyzers report an unused ignore when such a line stops failing (the convention of typeshed's `test_cases`).
2. The complete tree and all static consumer contracts still pass under FR-008.

<!-- itree-task-document:v1:start -->
## Scaffolding (planner, before implementation)

### Unit 1: T000b
Paths: .agents/specs/001-categorical-kernel/design/contracts-passing-8e19151.txt, .agents/specs/001-categorical-kernel/design/mypy-baseline-8e19151.json, .agents/specs/001-categorical-kernel/design/basedpyright-baseline-8e19151.json

- [x] T000b id = "T000b"
    order = 0
    prerequisites = []
    requirements = []
    evidence = {"resolved": [{"kind": "commit", "repository": "dzackgarza/sage-stubs", "sha": "056fdae35781dfc31ac4d5d20dcd455a570e69b8", "url": "https://github.com/dzackgarza/sage-stubs/commit/056fdae35781dfc31ac4d5d20dcd455a570e69b8"}]}
    goals = []
    description = "Write `design/contracts-passing-8e19151.txt` (the static contract files, `.py` in `typing_tests/` and `typing-tests/`, that pass `just test-file`'s mypy and basedpyright at 8e19151) and `design/mypy-baseline-8e19151.json` (per-file strict mypy error counts of the tree at 8e19151, by `just test-ci mypy`'s command) and `design/basedpyright-baseline-8e19151.json` (basedpyright `--writebaseline` on that tree, by `just test-ci basedpyright`'s command). Acceptance: the mypy file's counts sum to 2046, and basedpyright with `--baselinefile design/basedpyright-baseline-8e19151.json` reports no error on the 8e19151 tree (the baseline file holds 8075 entries against the 8059 errors of `--outputjson`, measured 2026-12-10 with basedpyright 1.40.2)."
    acceptance = "the mypy file's counts sum to 2046, and basedpyright with `--baselinefile design/basedpyright-baseline-8e19151.json` reports no error on the 8e19151 tree (the baseline file holds 8075 entries against the 8059 errors of `--outputjson`, measured 2026-12-10 with basedpyright 1.40.2)."
### Unit 2: T000c
Paths: justfile, scripts/check_guardrails.py

- [x] T000c id = "T000c"
    order = 1
    prerequisites = ["T000b"]
    requirements = []
    evidence = {"resolved": [{"kind": "commit", "repository": "dzackgarza/sage-stubs", "sha": "dcd4fa794055afc1061e51752b5c71f5857fb648", "url": "https://github.com/dzackgarza/sage-stubs/commit/dcd4fa794055afc1061e51752b5c71f5857fb648"}]}
    goals = []
    description = "Permit tooling changes only for native planner units that declare them in the committed plan. Keep the guard against tooling changes in stub units. `just test-file` checks a static contract file with basedpyright as well as mypy, and a private recipe `_group-acceptance` runs the comparison of group item 2 against the two baselines; `test-commit` runs every file of `design/contracts-passing-8e19151.txt` in one mypy and one basedpyright run on each commit, and runs `_group-acceptance` when the staged `.agents/specs/001-categorical-kernel/tasks.md` change checks a group acceptance task (T007, T019, T035, T056, T077, T078). Acceptance: `just test-file typing_tests/category_kernel/homset.py` reports both analyzers; `_group-acceptance` passes on the tree at 8e19151, and on the tree at this task (whose `.pyi` files equal 9c13b13's) it fails and lists, for mypy, exactly the files above their baseline count (design.md, \"Starting state of the delivery\": 58 at 9c13b13) and, for basedpyright, exactly the files with an error that `design/basedpyright-baseline-8e19151.json` does not match. The planner writes repair tasks for those files into the first group before T007."
    acceptance = "`just test-file typing_tests/category_kernel/homset.py` reports both analyzers; `_group-acceptance` passes on the tree at 8e19151, and on the tree at this task (whose `.pyi` files equal 9c13b13's) it fails and lists, for mypy, exactly the files above their baseline count (design.md, \"Starting state of the delivery\": 58 at 9c13b13) and, for basedpyright, exactly the files with an error that `design/basedpyright-baseline-8e19151.json` does not match. The planner writes repair tasks for those files into the first group before T007."
### Unit 3: T000e
Paths: justfile

- [x] T000e id = "T000e"
    order = 2
    prerequisites = ["T000c"]
    requirements = []
    evidence = {"resolved": [{"kind": "commit", "repository": "dzackgarza/sage-stubs", "sha": "4ea6de065947342db04473f6e04de6b1d93239c1", "url": "https://github.com/dzackgarza/sage-stubs/commit/4ea6de065947342db04473f6e04de6b1d93239c1"}]}
    goals = []
    description = "The push hook `_outgoing-contracts` rejects a touched stub only when the hook's strict mypy command reports more errors for it than the same command reports for that file in the tree at 8e19151 (a file absent there: zero) (owner decision 2026-12-10). Acceptance: a commit touching a stub at its baseline count pushes; one that adds an error is rejected."
    acceptance = "a commit touching a stub at its baseline count pushes; one that adds an error is rejected."
### Unit 4: T000d
Paths: .github/workflows/sage-reconciliation.yml

- [x] T000d id = "T000d"
    order = 3
    prerequisites = ["T000e"]
    requirements = []
    evidence = {"resolved": [{"kind": "commit", "repository": "dzackgarza/sage-stubs", "sha": "8edde8750ec1e64e2bd552c027b63830193e7806", "url": "https://github.com/dzackgarza/sage-stubs/commit/8edde8750ec1e64e2bd552c027b63830193e7806"}]}
    goals = []
    description = "A CI workflow `sage-reconciliation.yml` runs, in `ghcr.io/dzackgarza/sage:develop`, `mypy.stubtest` over the 001 modules with `design/stubtest-allowlist-001.txt` and every `typing-tests/*_runtime.sage` witness, on each push to main and on each published image. It never gates a task. Acceptance: triggered on push to main, daily by schedule (which also picks up a newly published image), and by `workflow_dispatch`."
    acceptance = "triggered on push to main, daily by schedule (which also picks up a newly published image), and by `workflow_dispatch`."
### Unit 5: T000f
Paths: .agents/specs/**/tasks.md

- [x] T000f id = "T000f"
    order = 4
    prerequisites = ["T000d"]
    requirements = []
    evidence = {"resolved": [{"kind": "commit", "repository": "dzackgarza/sage-stubs", "sha": "90fc25397f8544584817e57cdf9a4b1d2680ea7c", "url": "https://github.com/dzackgarza/sage-stubs/commit/90fc25397f8544584817e57cdf9a4b1d2680ea7c"}]}
    goals = []
    description = "The planner adds to each owning feature's tasks.md the note that 573ead7 changed the module's stub and that its widened signatures are re-derived from source, for each path of `design/573ead7-outside-001.txt`. Acceptance: each of the 52 paths is named in its owning feature's task."
    acceptance = "each of the 52 paths is named in its owning feature's task."

## Tooling

### Unit 7: T000
Paths: scripts/stub_coverage.py

- [x] T000 id = "T000"
    order = 5
    prerequisites = ["T000f"]
    requirements = []
    evidence = {"resolved": [{"kind": "commit", "repository": "dzackgarza/sage-stubs", "sha": "39aff7e87d27246034e228e83c884f0151317993", "url": "https://github.com/dzackgarza/sage-stubs/commit/39aff7e87d27246034e228e83c884f0151317993"}]}
    goals = []
    description = "[US1] `scripts/stub_coverage.py`: `load_exempt` reads only the exemption sections of `.agents/phases/phase-01-exempt.md`, not the bullets under \"In-scope missing (not exempt)\"; `just coverage` then counts `categories/poor_man_map` as an in-scope module with a stub (covered), not as exempt."
    acceptance = "[US1] `scripts/stub_coverage.py`: `load_exempt` reads only the exemption sections of `.agents/phases/phase-01-exempt.md`, not the bullets under \"In-scope missing (not exempt)\"; `just coverage` then counts `categories/poor_man_map` as an in-scope module with a stub (covered), not as exempt."

## Repair existing interfaces before extending coverage

The [CI reports for 6d1c881](https://github.com/dzackgarza/sage-stubs/actions/runs/49141611343) identify 2,433 affected files. Each repair uses the source for the listed stubs. Fix existing signatures and lint findings only. The planner assigns remaining diagnostics, including failures in both consumer trees, at their source owner before T900. For a stub without a matching file, establish the native definition or export at the pin before assigning a signature change. T900 covers the current interfaces. For each later interface change, the planner assigns its required dependent repairs to the same submission before work starts. Keep the zero-error requirement throughout.

### Unit 7a: T099
Paths: justfile

- [x] T099 id = "T099"
    order = 6
    prerequisites = ["T000"]
    requirements = []
    evidence = {"resolved": [{"kind": "commit", "repository": "dzackgarza/sage-stubs", "sha": "135fc1b30bc5b76417342e987e8a7935741babb9", "url": "https://github.com/dzackgarza/sage-stubs/commit/135fc1b30bc5b76417342e987e8a7935741babb9"}]}
    goals = []
    description = "Wire full-tree static feedback into `test-commit` for each Spec Kit submission under FR-008. Reject regressions during repair and require a clean tree at T900 and thereafter."
    acceptance = "Wire full-tree static feedback into `test-commit` for each Spec Kit submission under FR-008. Reject regressions during repair and require a clean tree at T900 and thereafter."

### Unit R100: T100
Paths: sage-stubs/structure/element_wrapper.pyi

- [x] T100 id = "T100"
    order = 7
    prerequisites = ["T099"]
    requirements = []
    evidence = {"resolved": [{"kind": "commit", "repository": "dzackgarza/sage-stubs", "sha": "fd050c23068f193483a4f1d7e48b2347f2f7593f", "url": "https://github.com/dzackgarza/sage-stubs/commit/fd050c23068f193483a4f1d7e48b2347f2f7593f"}]}
    goals = []
    description = "Repair the incompatible `__richcmp__` override in `ElementWrapperCheckWrappedClass` from `structure/element_wrapper.pyx`."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit 7b: T100a
Paths: justfile

- [x] T100a id = "T100a"
    order = 8
    prerequisites = ["T100"]
    requirements = []
    evidence = {"resolved": [{"kind": "commit", "repository": "dzackgarza/sage-stubs", "sha": "227e9c4371c4ca0119c8124dc77437fa466b4362", "url": "https://github.com/dzackgarza/sage-stubs/commit/227e9c4371c4ca0119c8124dc77437fa466b4362"}]}
    goals = []
    description = "Planner. Shorten full-tree feedback in `test-commit` under FR-008. Compare the uncached check of T100's staged interfaces and consumers with the previous recipe on those inputs. Require the same ordered diagnostics and faster feedback under SC-004. Verify concurrent analysis, disabled temporary mypy cache writes, and invalidation on configuration, environment or input changes. Use the staged files even with conflicting unstaged edits."
    acceptance = "Planner. Shorten full-tree feedback in `test-commit` under FR-008. Compare the uncached check of T100's staged interfaces and consumers with the previous recipe on those inputs. Require the same ordered diagnostics and faster feedback under SC-004. Verify concurrent analysis, disabled temporary mypy cache writes, and invalidation on configuration, environment or input changes. Use the staged files even with conflicting unstaged edits."

### Unit 7c: T100b
Paths: .agents/specs/001-categorical-kernel/tasks.md

- [x] T100b id = "T100b"
    order = 9
    prerequisites = ["T100a"]
    requirements = []
    evidence = {"resolved": [{"kind": "commit", "repository": "dzackgarza/sage-stubs", "sha": "d4caca3ffd47333430773cbeb44d6bdf13e5f183", "url": "https://github.com/dzackgarza/sage-stubs/commit/d4caca3ffd47333430773cbeb44d6bdf13e5f183"}]}
    goals = []
    description = "Planner. Confirm that this submission reuses T100a's complete report without rerunning either analyzer. Confirm FR-008 still compares all findings, including simultaneous lint and type failures, and would reject the same nonempty report at T900."
    acceptance = "Planner. Confirm that this submission reuses T100a's complete report without rerunning either analyzer. Confirm FR-008 still compares all findings, including simultaneous lint and type failures, and would reject the same nonempty report at T900."

### Unit 7d: T100c
Paths: justfile

- [x] T100c id = "T100c"
    order = 10
    prerequisites = ["T100b"]
    requirements = []
    evidence = {"resolved": [{"kind": "commit", "repository": "dzackgarza/sage-stubs", "sha": "16574204a891c4d4dfbe988308b43960b92291e6", "url": "https://github.com/dzackgarza/sage-stubs/commit/16574204a891c4d4dfbe988308b43960b92291e6"}]}
    goals = []
    description = "Planner. Make the repository's private `test-commit` own the complete submission policy for every Spec Kit implementer. Verify the committed contents through the native task boundary."
    acceptance = "Planner. Make the repository's private `test-commit` own the complete submission policy for every Spec Kit implementer. Verify the committed contents through the native task boundary."

### Unit 7e: T100d
Paths: justfile

- [ ] T100d id = "T100d"
    order = 11
    prerequisites = ["T100c"]
    requirements = ["FR-008"]
    evidence = {"pending": "Native planner delivery of the bound-path acceptance correction."}
    goals = []
    description = "Planner. Enforce FR-008 for every path in the bound repair unit, including assigned files left unchanged in the submitted tree."
    acceptance = "The existing full-tree static gate rejects any diagnostic in a bound repair file or any new diagnostic elsewhere; it reuses the same report and adds no checker execution."

### Unit R101: T101
Paths: sage-stubs/structure/element.pyi, sage-stubs/structure/gens_py.pyi, sage-stubs/structure/indexed_generators.pyi, sage-stubs/structure/list_clone_demo.pyi, sage-stubs/structure/list_clone_timings.pyi, sage-stubs/structure/list_clone_timings_cy.pyi, sage-stubs/structure/mutability.pyi, sage-stubs/structure/richcmp.pyi

- [ ] T101 id = "T101"
    order = 12
    prerequisites = ["T100d"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/structure stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R102: T102
Paths: sage-stubs/categories/algebra_functor.pyi

- [ ] T102 id = "T102"
    order = 13
    prerequisites = ["T101"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R103: T103
Paths: sage-stubs/categories/algebras_with_several_realizations.pyi, sage-stubs/categories/aperiodic_semigroups.pyi, sage-stubs/categories/bialgebras_with_basis.pyi, sage-stubs/categories/cartesian_product.pyi

- [ ] T103 id = "T103"
    order = 14
    prerequisites = ["T102"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R104: T104
Paths: sage-stubs/categories/category.pyi, sage-stubs/categories/commutative_algebra_ideals.pyi

- [ ] T104 id = "T104"
    order = 15
    prerequisites = ["T103"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R105: T105
Paths: sage-stubs/categories/commutative_rings.pyi, sage-stubs/categories/complex_reflection_or_generalized_coxeter_groups.pyi, sage-stubs/categories/coxeter_group_algebras.pyi, sage-stubs/categories/coxeter_groups.pyi, sage-stubs/categories/crystals.pyi

- [ ] T105 id = "T105"
    order = 16
    prerequisites = ["T104"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R106: T106
Paths: sage-stubs/categories/cw_complexes.pyi, sage-stubs/categories/enumerated_sets.pyi

- [ ] T106 id = "T106"
    order = 17
    prerequisites = ["T105"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R107: T107
Paths: sage-stubs/categories/filtered_modules.pyi, sage-stubs/categories/filtered_modules_with_basis.pyi, sage-stubs/categories/finite_complex_reflection_groups.pyi

- [ ] T107 id = "T107"
    order = 18
    prerequisites = ["T106"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R108: T108
Paths: sage-stubs/categories/finite_dimensional_bialgebras_with_basis.pyi, sage-stubs/categories/finite_dimensional_coalgebras_with_basis.pyi, sage-stubs/categories/finite_dimensional_graded_lie_algebras_with_basis.pyi, sage-stubs/categories/finite_dimensional_lie_algebras_with_basis.pyi, sage-stubs/categories/finite_dimensional_modules_with_basis.pyi, sage-stubs/categories/finite_dimensional_nilpotent_lie_algebras_with_basis.pyi

- [ ] T108 id = "T108"
    order = 19
    prerequisites = ["T107"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R109: T109
Paths: sage-stubs/categories/finite_dimensional_semisimple_algebras_with_basis.pyi, sage-stubs/categories/finite_permutation_groups.pyi

- [ ] T109 id = "T109"
    order = 20
    prerequisites = ["T108"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R110: T110
Paths: sage-stubs/categories/finitely_generated_lambda_bracket_algebras.pyi, sage-stubs/categories/finitely_generated_lie_conformal_algebras.pyi, sage-stubs/categories/function_fields.pyi, sage-stubs/categories/g_sets.pyi

- [ ] T110 id = "T110"
    order = 21
    prerequisites = ["T109"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R111: T111
Paths: sage-stubs/categories/generalized_coxeter_groups.pyi, sage-stubs/categories/graded_algebras_with_basis.pyi, sage-stubs/categories/graded_bialgebras.pyi, sage-stubs/categories/graded_bialgebras_with_basis.pyi, sage-stubs/categories/graded_hopf_algebras.pyi

- [ ] T111 id = "T111"
    order = 22
    prerequisites = ["T110"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R112: T112
Paths: sage-stubs/categories/graded_lie_algebras.pyi, sage-stubs/categories/graded_lie_algebras_with_basis.pyi, sage-stubs/categories/graded_lie_conformal_algebras.pyi, sage-stubs/categories/graded_modules.pyi, sage-stubs/categories/graded_modules_with_basis.pyi, sage-stubs/categories/graphs.pyi, sage-stubs/categories/group_algebras.pyi, sage-stubs/categories/groupoid.pyi

- [ ] T112 id = "T112"
    order = 23
    prerequisites = ["T111"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R113: T113
Paths: sage-stubs/categories/h_trivial_semigroups.pyi, sage-stubs/categories/hecke_modules.pyi, sage-stubs/categories/highest_weight_crystals.pyi, sage-stubs/categories/homset.pyi, sage-stubs/categories/hopf_algebras.pyi

- [ ] T113 id = "T113"
    order = 24
    prerequisites = ["T112"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R114: T114
Paths: sage-stubs/categories/isomorphic_objects.pyi, sage-stubs/categories/j_trivial_semigroups.pyi, sage-stubs/categories/kac_moody_algebras.pyi, sage-stubs/categories/l_trivial_semigroups.pyi

- [ ] T114 id = "T114"
    order = 25
    prerequisites = ["T113"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R115: T115
Paths: sage-stubs/categories/lie_algebras.pyi, sage-stubs/categories/lie_algebras_with_basis.pyi, sage-stubs/categories/lie_conformal_algebras_with_basis.pyi, sage-stubs/categories/lie_groups.pyi, sage-stubs/categories/loop_crystals.pyi

- [ ] T115 id = "T115"
    order = 26
    prerequisites = ["T114"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R116: T116
Paths: sage-stubs/categories/manifolds.pyi, sage-stubs/categories/map.pyi, sage-stubs/categories/modular_abelian_varieties.pyi, sage-stubs/categories/modules.pyi, sage-stubs/categories/modules_with_basis.pyi

- [ ] T116 id = "T116"
    order = 27
    prerequisites = ["T115"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R117: T117
Paths: sage-stubs/categories/modules_with_several_realizations.pyi, sage-stubs/categories/morphism.pyi, sage-stubs/categories/number_fields.pyi, sage-stubs/categories/ore_modules.pyi, sage-stubs/categories/partially_ordered_monoids.pyi

- [ ] T117 id = "T117"
    order = 28
    prerequisites = ["T116"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R118: T118
Paths: sage-stubs/categories/permutation_groups.pyi, sage-stubs/categories/pointed_sets.pyi, sage-stubs/categories/polyhedra.pyi, sage-stubs/categories/posets.pyi, sage-stubs/categories/quantum_group_representations.pyi, sage-stubs/categories/quotients.pyi

- [ ] T118 id = "T118"
    order = 29
    prerequisites = ["T117"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R119: T119
Paths: sage-stubs/categories/r_trivial_semigroups.pyi, sage-stubs/categories/regular_supercrystals.pyi, sage-stubs/categories/rings.pyi

- [ ] T119 id = "T119"
    order = 30
    prerequisites = ["T118"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R120: T120
Paths: sage-stubs/categories/schemes.pyi, sage-stubs/categories/semisimple_algebras.pyi, sage-stubs/categories/sets_cat.pyi, sage-stubs/categories/shephard_groups.pyi

- [ ] T120 id = "T120"
    order = 31
    prerequisites = ["T119"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R121: T121
Paths: sage-stubs/categories/simplicial_complexes.pyi, sage-stubs/categories/simplicial_sets.pyi, sage-stubs/categories/subobjects.pyi

- [ ] T121 id = "T121"
    order = 32
    prerequisites = ["T120"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R122: T122
Paths: sage-stubs/categories/supercrystals.pyi, sage-stubs/categories/triangular_kac_moody_algebras.pyi, sage-stubs/categories/tutorial.pyi

- [ ] T122 id = "T122"
    order = 33
    prerequisites = ["T121"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R123: T123
Paths: sage-stubs/categories/weyl_groups.pyi

- [ ] T123 id = "T123"
    order = 34
    prerequisites = ["T122"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R124: T124
Paths: sage-stubs/categories/examples/algebras_with_basis.pyi, sage-stubs/categories/examples/commutative_additive_monoids.pyi, sage-stubs/categories/examples/commutative_additive_semigroups.pyi, sage-stubs/categories/examples/coxeter_groups.pyi, sage-stubs/categories/examples/crystals.pyi, sage-stubs/categories/examples/cw_complexes.pyi, sage-stubs/categories/examples/facade_sets.pyi, sage-stubs/categories/examples/filtered_algebras_with_basis.pyi

- [ ] T124 id = "T124"
    order = 35
    prerequisites = ["T123"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories/examples stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R125: T125
Paths: sage-stubs/categories/examples/filtered_modules_with_basis.pyi, sage-stubs/categories/examples/finite_coxeter_groups.pyi, sage-stubs/categories/examples/finite_dimensional_algebras_with_basis.pyi, sage-stubs/categories/examples/finite_dimensional_lie_algebras_with_basis.pyi, sage-stubs/categories/examples/finite_enumerated_sets.pyi, sage-stubs/categories/examples/finite_monoids.pyi, sage-stubs/categories/examples/finite_semigroups.pyi, sage-stubs/categories/examples/finite_weyl_groups.pyi

- [ ] T125 id = "T125"
    order = 36
    prerequisites = ["T124"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories/examples stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R126: T126
Paths: sage-stubs/categories/examples/graded_connected_hopf_algebras_with_basis.pyi, sage-stubs/categories/examples/graded_modules_with_basis.pyi, sage-stubs/categories/examples/graphs.pyi, sage-stubs/categories/examples/hopf_algebras_with_basis.pyi, sage-stubs/categories/examples/infinite_enumerated_sets.pyi, sage-stubs/categories/examples/lie_algebras.pyi, sage-stubs/categories/examples/lie_algebras_with_basis.pyi, sage-stubs/categories/examples/magmas.pyi

- [ ] T126 id = "T126"
    order = 37
    prerequisites = ["T125"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories/examples stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R127: T127
Paths: sage-stubs/categories/examples/manifolds.pyi, sage-stubs/categories/examples/monoids.pyi, sage-stubs/categories/examples/posets.pyi, sage-stubs/categories/examples/semigroups.pyi, sage-stubs/categories/examples/semigroups_cython.pyi, sage-stubs/categories/examples/semirings.pyi, sage-stubs/categories/examples/sets_cat.pyi, sage-stubs/categories/examples/sets_with_grading.pyi

- [ ] T127 id = "T127"
    order = 38
    prerequisites = ["T126"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories/examples stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R128: T128
Paths: sage-stubs/categories/examples/with_realizations.pyi

- [ ] T128 id = "T128"
    order = 39
    prerequisites = ["T127"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/categories/examples stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R129: T129
Paths: sage-stubs/rings/algebraic_closure_finite_field.pyi, sage-stubs/rings/all.pyi, sage-stubs/rings/big_oh.pyi, sage-stubs/rings/commutative_algebra.pyi, sage-stubs/rings/complex_arb.pyi, sage-stubs/rings/complex_double.pyi, sage-stubs/rings/complex_interval.pyi

- [ ] T129 id = "T129"
    order = 40
    prerequisites = ["T128"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R130: T130
Paths: sage-stubs/rings/complex_interval_field.pyi, sage-stubs/rings/complex_mpc.pyi, sage-stubs/rings/complex_mpfr.pyi, sage-stubs/rings/derivation.pyi, sage-stubs/rings/factorint_pari.pyi

- [ ] T130 id = "T130"
    order = 41
    prerequisites = ["T129"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R131: T131
Paths: sage-stubs/rings/fast_arith.pyi, sage-stubs/rings/fraction_field_FpT.pyi, sage-stubs/rings/fraction_field_element.pyi, sage-stubs/rings/homset.pyi, sage-stubs/rings/ideal.pyi

- [ ] T131 id = "T131"
    order = 42
    prerequisites = ["T130"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R132: T132
Paths: sage-stubs/rings/infinity.pyi, sage-stubs/rings/integer.pyi, sage-stubs/rings/integer_ring.pyi, sage-stubs/rings/khuri_makdisi.pyi, sage-stubs/rings/laurent_series_ring_element.pyi, sage-stubs/rings/lazy_series.pyi, sage-stubs/rings/lazy_series_ring.pyi, sage-stubs/rings/lazy_species.pyi

- [ ] T132 id = "T132"
    order = 43
    prerequisites = ["T131"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R133: T133
Paths: sage-stubs/rings/multi_power_series_ring.pyi, sage-stubs/rings/multi_power_series_ring_element.pyi, sage-stubs/rings/noncommutative_ideals.pyi

- [ ] T133 id = "T133"
    order = 44
    prerequisites = ["T132"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R134: T134
Paths: sage-stubs/rings/power_series_ring.pyi, sage-stubs/rings/power_series_ring_element.pyi, sage-stubs/rings/puiseux_series_ring.pyi, sage-stubs/rings/qqbar_decorators.pyi

- [ ] T134 id = "T134"
    order = 45
    prerequisites = ["T133"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R135: T135
Paths: sage-stubs/rings/rational.pyi, sage-stubs/rings/rational_field.pyi, sage-stubs/rings/real_arb.pyi, sage-stubs/rings/real_double_element_gsl.pyi, sage-stubs/rings/real_lazy.pyi

- [ ] T135 id = "T135"
    order = 46
    prerequisites = ["T134"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R136: T136
Paths: sage-stubs/rings/real_mpfi.pyi, sage-stubs/rings/real_mpfr.pyi, sage-stubs/rings/ring.pyi, sage-stubs/rings/ring_extension.pyi, sage-stubs/rings/ring_extension_element.pyi, sage-stubs/rings/ring_extension_homset.pyi

- [ ] T136 id = "T136"
    order = 47
    prerequisites = ["T135"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R137: T137
Paths: sage-stubs/rings/ring_extension_morphism.pyi, sage-stubs/rings/species.pyi, sage-stubs/rings/tate_algebra_element.pyi, sage-stubs/rings/universal_cyclotomic_field.pyi

- [ ] T137 id = "T137"
    order = 48
    prerequisites = ["T136"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R138: T138
Paths: sage-stubs/rings/asymptotic/asymptotic_ring.pyi, sage-stubs/rings/asymptotic/growth_group.pyi, sage-stubs/rings/asymptotic/growth_group_cartesian.pyi, sage-stubs/rings/asymptotic/misc.pyi, sage-stubs/rings/asymptotic/term_monoid.pyi

- [ ] T138 id = "T138"
    order = 49
    prerequisites = ["T137"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/asymptotic stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R139: T139
Paths: sage-stubs/rings/convert/all.pyi

- [ ] T139 id = "T139"
    order = 50
    prerequisites = ["T138"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/convert stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R140: T140
Paths: sage-stubs/rings/finite_rings/element_base.pyi, sage-stubs/rings/finite_rings/element_givaro.pyi, sage-stubs/rings/finite_rings/element_ntl_gf2e.pyi, sage-stubs/rings/finite_rings/element_pari_ffelt.pyi, sage-stubs/rings/finite_rings/finite_field_base.pyi, sage-stubs/rings/finite_rings/finite_field_constructor.pyi, sage-stubs/rings/finite_rings/finite_field_givaro.pyi, sage-stubs/rings/finite_rings/finite_field_ntl_gf2e.pyi

- [ ] T140 id = "T140"
    order = 51
    prerequisites = ["T139"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/finite_rings stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R141: T141
Paths: sage-stubs/rings/finite_rings/finite_field_prime_modn.pyi, sage-stubs/rings/finite_rings/hom_finite_field.pyi, sage-stubs/rings/finite_rings/hom_prime_finite_field.pyi, sage-stubs/rings/finite_rings/homset.pyi, sage-stubs/rings/finite_rings/integer_mod.pyi, sage-stubs/rings/finite_rings/integer_mod_ring.pyi, sage-stubs/rings/finite_rings/maps_finite_field.pyi, sage-stubs/rings/finite_rings/residue_field.pyi

- [ ] T141 id = "T141"
    order = 52
    prerequisites = ["T140"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/finite_rings stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R142: T142
Paths: sage-stubs/rings/finite_rings/residue_field_givaro.pyi, sage-stubs/rings/finite_rings/residue_field_ntl_gf2e.pyi, sage-stubs/rings/finite_rings/residue_field_pari_ffelt.pyi

- [ ] T142 id = "T142"
    order = 53
    prerequisites = ["T141"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/finite_rings stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R143: T143
Paths: sage-stubs/rings/function_field/constructor.pyi, sage-stubs/rings/function_field/differential.pyi, sage-stubs/rings/function_field/divisor.pyi, sage-stubs/rings/function_field/element.pyi, sage-stubs/rings/function_field/extensions.pyi, sage-stubs/rings/function_field/function_field.pyi, sage-stubs/rings/function_field/function_field_polymod.pyi, sage-stubs/rings/function_field/function_field_rational.pyi

- [ ] T143 id = "T143"
    order = 54
    prerequisites = ["T142"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/function_field stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R144: T144
Paths: sage-stubs/rings/function_field/ideal.pyi, sage-stubs/rings/function_field/jacobian_base.pyi, sage-stubs/rings/function_field/jacobian_unique_hess.pyi, sage-stubs/rings/function_field/maps.pyi, sage-stubs/rings/function_field/order_basis.pyi, sage-stubs/rings/function_field/order_polymod.pyi, sage-stubs/rings/function_field/order_rational.pyi, sage-stubs/rings/function_field/valuation.pyi

- [ ] T144 id = "T144"
    order = 55
    prerequisites = ["T143"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/function_field stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R145: T145
Paths: sage-stubs/rings/function_field/drinfeld_modules/action.pyi, sage-stubs/rings/function_field/drinfeld_modules/drinfeld_module.pyi, sage-stubs/rings/function_field/drinfeld_modules/homset.pyi, sage-stubs/rings/function_field/drinfeld_modules/morphism.pyi

- [ ] T145 id = "T145"
    order = 56
    prerequisites = ["T144"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/function_field/drinfeld_modules stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R146: T146
Paths: sage-stubs/rings/invariants/all.pyi

- [ ] T146 id = "T146"
    order = 57
    prerequisites = ["T145"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/invariants stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R147: T147
Paths: sage-stubs/rings/number_field/class_group.pyi, sage-stubs/rings/number_field/galois_group.pyi, sage-stubs/rings/number_field/homset.pyi, sage-stubs/rings/number_field/maps.pyi, sage-stubs/rings/number_field/morphism.pyi, sage-stubs/rings/number_field/number_field.pyi, sage-stubs/rings/number_field/number_field_element.pyi, sage-stubs/rings/number_field/number_field_element_quadratic.pyi

- [ ] T147 id = "T147"
    order = 58
    prerequisites = ["T146"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/number_field stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R148: T148
Paths: sage-stubs/rings/number_field/number_field_ideal.pyi, sage-stubs/rings/number_field/number_field_ideal_rel.pyi, sage-stubs/rings/number_field/number_field_rel.pyi, sage-stubs/rings/number_field/order.pyi, sage-stubs/rings/number_field/order_ideal.pyi, sage-stubs/rings/number_field/structure.pyi

- [ ] T148 id = "T148"
    order = 59
    prerequisites = ["T147"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/number_field stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R149: T149
Paths: sage-stubs/rings/padics/eisenstein_extension_generic.pyi, sage-stubs/rings/padics/factory.pyi, sage-stubs/rings/padics/generic_nodes.pyi, sage-stubs/rings/padics/lattice_precision.pyi, sage-stubs/rings/padics/morphism.pyi, sage-stubs/rings/padics/padic_ZZ_pX_CA_element.pyi, sage-stubs/rings/padics/padic_ZZ_pX_CR_element.pyi, sage-stubs/rings/padics/padic_ZZ_pX_FM_element.pyi

- [ ] T149 id = "T149"
    order = 60
    prerequisites = ["T148"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/padics stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R150: T150
Paths: sage-stubs/rings/padics/padic_ZZ_pX_element.pyi, sage-stubs/rings/padics/padic_base_generic.pyi, sage-stubs/rings/padics/padic_base_leaves.pyi, sage-stubs/rings/padics/padic_capped_absolute_element.pyi, sage-stubs/rings/padics/padic_capped_relative_element.pyi, sage-stubs/rings/padics/padic_extension_generic.pyi, sage-stubs/rings/padics/padic_extension_leaves.pyi, sage-stubs/rings/padics/padic_fixed_mod_element.pyi

- [ ] T150 id = "T150"
    order = 61
    prerequisites = ["T149"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/padics stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R151: T151
Paths: sage-stubs/rings/padics/padic_floating_point_element.pyi, sage-stubs/rings/padics/padic_generic.pyi, sage-stubs/rings/padics/padic_generic_element.pyi, sage-stubs/rings/padics/padic_lattice_element.pyi, sage-stubs/rings/padics/padic_relaxed_element.pyi, sage-stubs/rings/padics/padic_valuation.pyi, sage-stubs/rings/padics/pow_computer_flint.pyi, sage-stubs/rings/padics/qadic_flint_CA.pyi

- [ ] T151 id = "T151"
    order = 62
    prerequisites = ["T150"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/padics stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R152: T152
Paths: sage-stubs/rings/padics/qadic_flint_CR.pyi, sage-stubs/rings/padics/qadic_flint_FM.pyi, sage-stubs/rings/padics/qadic_flint_FP.pyi, sage-stubs/rings/padics/relative_extension_leaves.pyi, sage-stubs/rings/padics/relative_ramified_CA.pyi, sage-stubs/rings/padics/relative_ramified_CR.pyi, sage-stubs/rings/padics/relative_ramified_FM.pyi, sage-stubs/rings/padics/relative_ramified_FP.pyi

- [ ] T152 id = "T152"
    order = 63
    prerequisites = ["T151"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/padics stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R153: T153
Paths: sage-stubs/rings/padics/unramified_extension_generic.pyi, sage-stubs/rings/padics/witt_vector.pyi

- [ ] T153 id = "T153"
    order = 64
    prerequisites = ["T152"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/padics stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R154: T154
Paths: sage-stubs/rings/polynomial/flatten.pyi, sage-stubs/rings/polynomial/groebner_fan.pyi, sage-stubs/rings/polynomial/infinite_polynomial_element.pyi, sage-stubs/rings/polynomial/infinite_polynomial_ring.pyi

- [ ] T154 id = "T154"
    order = 65
    prerequisites = ["T153"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R155: T155
Paths: sage-stubs/rings/polynomial/laurent_polynomial.pyi, sage-stubs/rings/polynomial/laurent_polynomial_ideal.pyi, sage-stubs/rings/polynomial/laurent_polynomial_mpair.pyi, sage-stubs/rings/polynomial/multi_polynomial_element.pyi

- [ ] T155 id = "T155"
    order = 66
    prerequisites = ["T154"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R156: T156
Paths: sage-stubs/rings/polynomial/multi_polynomial_ideal.pyi, sage-stubs/rings/polynomial/multi_polynomial_libsingular.pyi, sage-stubs/rings/polynomial/multi_polynomial_ring_base.pyi, sage-stubs/rings/polynomial/ore_function_field.pyi

- [ ] T156 id = "T156"
    order = 67
    prerequisites = ["T155"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R157: T157
Paths: sage-stubs/rings/polynomial/ore_polynomial_element.pyi, sage-stubs/rings/polynomial/ore_polynomial_ring.pyi, sage-stubs/rings/polynomial/plural.pyi, sage-stubs/rings/polynomial/polydict.pyi, sage-stubs/rings/polynomial/polynomial_element.pyi, sage-stubs/rings/polynomial/polynomial_element_generic.pyi

- [ ] T157 id = "T157"
    order = 68
    prerequisites = ["T156"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R158: T158
Paths: sage-stubs/rings/polynomial/polynomial_integer_dense_flint.pyi, sage-stubs/rings/polynomial/polynomial_integer_dense_ntl.pyi, sage-stubs/rings/polynomial/polynomial_modn_dense_ntl.pyi, sage-stubs/rings/polynomial/polynomial_quotient_ring.pyi, sage-stubs/rings/polynomial/polynomial_rational_flint.pyi

- [ ] T158 id = "T158"
    order = 69
    prerequisites = ["T157"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R159: T159
Paths: sage-stubs/rings/polynomial/polynomial_ring.pyi, sage-stubs/rings/polynomial/q_integer_valued_polynomials.pyi

- [ ] T159 id = "T159"
    order = 70
    prerequisites = ["T158"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R160: T160
Paths: sage-stubs/rings/polynomial/skew_polynomial_element.pyi, sage-stubs/rings/polynomial/symmetric_ideal.pyi

- [ ] T160 id = "T160"
    order = 71
    prerequisites = ["T159"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R162: T162
Paths: sage-stubs/rings/polynomial/padics/polynomial_padic_capped_relative_dense.pyi

- [ ] T162 id = "T162"
    order = 72
    prerequisites = ["T160"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial/padics stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R163: T163
Paths: sage-stubs/rings/polynomial/pbori/gbcore.pyi

- [ ] T163 id = "T163"
    order = 73
    prerequisites = ["T162"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial/pbori stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R164: T164
Paths: sage-stubs/rings/polynomial/pbori/pbori.pyi

- [ ] T164 id = "T164"
    order = 74
    prerequisites = ["T163"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial/pbori stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R166: T166
Paths: sage-stubs/rings/semirings/non_negative_integer_semiring.pyi, sage-stubs/rings/semirings/tropical_mpolynomial.pyi, sage-stubs/rings/semirings/tropical_polynomial.pyi, sage-stubs/rings/semirings/tropical_semiring.pyi

- [ ] T166 id = "T166"
    order = 75
    prerequisites = ["T164"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/semirings stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R167: T167
Paths: sage-stubs/rings/valuation/augmented_valuation.pyi, sage-stubs/rings/valuation/developing_valuation.pyi, sage-stubs/rings/valuation/gauss_valuation.pyi, sage-stubs/rings/valuation/inductive_valuation.pyi, sage-stubs/rings/valuation/limit_valuation.pyi, sage-stubs/rings/valuation/mapped_valuation.pyi, sage-stubs/rings/valuation/scaled_valuation.pyi, sage-stubs/rings/valuation/trivial_valuation.pyi

- [ ] T167 id = "T167"
    order = 76
    prerequisites = ["T166"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/valuation stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R168: T168
Paths: sage-stubs/rings/valuation/valuation.pyi, sage-stubs/rings/valuation/valuation_space.pyi, sage-stubs/rings/valuation/value_group.pyi

- [ ] T168 id = "T168"
    order = 77
    prerequisites = ["T167"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/rings/valuation stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R169: T169
Paths: sage-stubs/modules/diamond_cutting.pyi, sage-stubs/modules/filtered_vector_space.pyi, sage-stubs/modules/free_module.pyi, sage-stubs/modules/free_module_element.pyi, sage-stubs/modules/free_module_homspace.pyi, sage-stubs/modules/free_module_integer.pyi, sage-stubs/modules/free_module_morphism.pyi, sage-stubs/modules/free_module_pseudohomspace.pyi

- [ ] T169 id = "T169"
    order = 78
    prerequisites = ["T168"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modules stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R170: T170
Paths: sage-stubs/modules/free_module_pseudomorphism.pyi, sage-stubs/modules/free_quadratic_module.pyi, sage-stubs/modules/free_quadratic_module_integer_symmetric.pyi, sage-stubs/modules/matrix_morphism.pyi, sage-stubs/modules/misc.pyi, sage-stubs/modules/module.pyi, sage-stubs/modules/module_functors.pyi, sage-stubs/modules/multi_filtered_vector_space.pyi

- [ ] T170 id = "T170"
    order = 79
    prerequisites = ["T169"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modules stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R171: T171
Paths: sage-stubs/modules/numpy_util.pyi, sage-stubs/modules/ore_module.pyi, sage-stubs/modules/ore_module_element.pyi, sage-stubs/modules/ore_module_homspace.pyi, sage-stubs/modules/ore_module_morphism.pyi, sage-stubs/modules/quotient_module.pyi, sage-stubs/modules/submodule.pyi

- [ ] T171 id = "T171"
    order = 80
    prerequisites = ["T170"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modules stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R172: T172
Paths: sage-stubs/modules/torsion_quadratic_module.pyi, sage-stubs/modules/vector_double_dense.pyi, sage-stubs/modules/vector_integer_dense.pyi, sage-stubs/modules/vector_mod2_dense.pyi, sage-stubs/modules/vector_numpy_dense.pyi

- [ ] T172 id = "T172"
    order = 81
    prerequisites = ["T171"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modules stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R173: T173
Paths: sage-stubs/modules/vector_rational_dense.pyi, sage-stubs/modules/vector_space_homspace.pyi, sage-stubs/modules/vector_space_morphism.pyi

- [ ] T173 id = "T173"
    order = 82
    prerequisites = ["T172"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modules stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R174: T174
Paths: sage-stubs/modules/fg_pid/fgp_element.pyi, sage-stubs/modules/fg_pid/fgp_module.pyi, sage-stubs/modules/fg_pid/fgp_morphism.pyi

- [ ] T174 id = "T174"
    order = 83
    prerequisites = ["T173"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modules/fg_pid stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R175: T175
Paths: sage-stubs/modules/fp_graded/element.pyi, sage-stubs/modules/fp_graded/free_element.pyi, sage-stubs/modules/fp_graded/free_homspace.pyi, sage-stubs/modules/fp_graded/free_module.pyi, sage-stubs/modules/fp_graded/free_morphism.pyi, sage-stubs/modules/fp_graded/homspace.pyi, sage-stubs/modules/fp_graded/module.pyi, sage-stubs/modules/fp_graded/morphism.pyi

- [ ] T175 id = "T175"
    order = 84
    prerequisites = ["T174"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modules/fp_graded stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R176: T176
Paths: sage-stubs/modules/fp_graded/steenrod/homspace.pyi, sage-stubs/modules/fp_graded/steenrod/module.pyi, sage-stubs/modules/fp_graded/steenrod/morphism.pyi

- [ ] T176 id = "T176"
    order = 85
    prerequisites = ["T175"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modules/fp_graded/steenrod stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R177: T177
Paths: sage-stubs/modules/with_basis/cell_module.pyi, sage-stubs/modules/with_basis/indexed_element.pyi, sage-stubs/modules/with_basis/representation.pyi, sage-stubs/modules/with_basis/subquotient.pyi

- [ ] T177 id = "T177"
    order = 86
    prerequisites = ["T176"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modules/with_basis stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R178: T178
Paths: sage-stubs/matrix/action.pyi, sage-stubs/matrix/args.pyi, sage-stubs/matrix/benchmark.pyi, sage-stubs/matrix/berlekamp_massey.pyi, sage-stubs/matrix/compute_J_ideal.pyi, sage-stubs/matrix/constructor.pyi, sage-stubs/matrix/echelon_matrix.pyi

- [ ] T178 id = "T178"
    order = 87
    prerequisites = ["T177"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/matrix stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R179: T179
Paths: sage-stubs/matrix/matrix.pyi, sage-stubs/matrix/matrix0.pyi, sage-stubs/matrix/matrix1.pyi, sage-stubs/matrix/matrix2.pyi, sage-stubs/matrix/matrix_complex_ball_dense.pyi, sage-stubs/matrix/matrix_cyclo_dense.pyi, sage-stubs/matrix/matrix_double_dense.pyi

- [ ] T179 id = "T179"
    order = 88
    prerequisites = ["T178"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/matrix stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R180: T180
Paths: sage-stubs/matrix/matrix_double_sparse.pyi, sage-stubs/matrix/matrix_gap.pyi, sage-stubs/matrix/matrix_generic_dense.pyi, sage-stubs/matrix/matrix_generic_sparse.pyi, sage-stubs/matrix/matrix_gf2e_dense.pyi, sage-stubs/matrix/matrix_gfpn_dense.pyi, sage-stubs/matrix/matrix_integer_dense.pyi

- [ ] T180 id = "T180"
    order = 89
    prerequisites = ["T179"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/matrix stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R181: T181
Paths: sage-stubs/matrix/matrix_integer_sparse.pyi, sage-stubs/matrix/matrix_misc.pyi, sage-stubs/matrix/matrix_mod2_dense.pyi, sage-stubs/matrix/matrix_modn_dense_double.pyi, sage-stubs/matrix/matrix_modn_dense_float.pyi, sage-stubs/matrix/matrix_modn_sparse.pyi

- [ ] T181 id = "T181"
    order = 90
    prerequisites = ["T180"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/matrix stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R182: T182
Paths: sage-stubs/matrix/matrix_mpolynomial_dense.pyi, sage-stubs/matrix/matrix_numpy_dense.pyi, sage-stubs/matrix/matrix_numpy_integer_dense.pyi, sage-stubs/matrix/matrix_rational_dense.pyi, sage-stubs/matrix/matrix_rational_sparse.pyi, sage-stubs/matrix/matrix_space.pyi

- [ ] T182 id = "T182"
    order = 91
    prerequisites = ["T181"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/matrix stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R183: T183
Paths: sage-stubs/matrix/matrix_sparse.pyi, sage-stubs/matrix/matrix_symbolic_dense.pyi, sage-stubs/matrix/matrix_symbolic_sparse.pyi, sage-stubs/matrix/operation_table.pyi, sage-stubs/matrix/special.pyi

- [ ] T183 id = "T183"
    order = 92
    prerequisites = ["T182"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/matrix stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R185: T185
Paths: sage-stubs/version.pyi

- [ ] T185 id = "T185"
    order = 93
    prerequisites = ["T183"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R186: T186
Paths: sage-stubs/algebras/affine_nil_temperley_lieb.pyi, sage-stubs/algebras/askey_wilson.pyi, sage-stubs/algebras/associated_graded.pyi, sage-stubs/algebras/cellular_basis.pyi, sage-stubs/algebras/clifford_algebra.pyi, sage-stubs/algebras/clifford_algebra_element.pyi, sage-stubs/algebras/down_up_algebra.pyi

- [ ] T186 id = "T186"
    order = 94
    prerequisites = ["T185"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/algebras stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R187: T187
Paths: sage-stubs/algebras/finite_gca.pyi, sage-stubs/algebras/free_algebra.pyi, sage-stubs/algebras/free_algebra_element.pyi, sage-stubs/algebras/free_algebra_quotient.pyi, sage-stubs/algebras/free_zinbiel_algebra.pyi, sage-stubs/algebras/iwahori_hecke_algebra.pyi

- [ ] T187 id = "T187"
    order = 95
    prerequisites = ["T186"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/algebras stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R188: T188
Paths: sage-stubs/algebras/nil_coxeter_algebra.pyi, sage-stubs/algebras/q_system.pyi, sage-stubs/algebras/quantum_matrix_coordinate_algebra.pyi

- [ ] T188 id = "T188"
    order = 96
    prerequisites = ["T187"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/algebras stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R189: T189
Paths: sage-stubs/algebras/shuffle_algebra.pyi, sage-stubs/algebras/tensor_algebra.pyi, sage-stubs/algebras/weyl_algebra.pyi

- [ ] T189 id = "T189"
    order = 97
    prerequisites = ["T188"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/algebras stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R190: T190
Paths: sage-stubs/algebras/finite_dimensional_algebras/finite_dimensional_algebra.pyi, sage-stubs/algebras/finite_dimensional_algebras/finite_dimensional_algebra_morphism.pyi

- [ ] T190 id = "T190"
    order = 98
    prerequisites = ["T189"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/algebras/finite_dimensional_algebras stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R200: T200
Paths: sage-stubs/algebras/steenrod/steenrod_algebra.pyi, sage-stubs/algebras/steenrod/steenrod_algebra_bases.pyi, sage-stubs/algebras/steenrod/steenrod_algebra_misc.pyi

- [ ] T200 id = "T200"
    order = 99
    prerequisites = ["T190"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/algebras/steenrod stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R201: T201
Paths: sage-stubs/arith/all.pyi, sage-stubs/arith/functions.pyi, sage-stubs/arith/power.pyi

- [ ] T201 id = "T201"
    order = 100
    prerequisites = ["T200"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/arith stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R202: T202
Paths: sage-stubs/calculus/desolvers.pyi, sage-stubs/calculus/expr.pyi, sage-stubs/calculus/functional.pyi

- [ ] T202 id = "T202"
    order = 101
    prerequisites = ["T201"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/calculus stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R203: T203
Paths: sage-stubs/calculus/riemann.pyi

- [ ] T203 id = "T203"
    order = 102
    prerequisites = ["T202"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/calculus stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R204: T204
Paths: sage-stubs/calculus/transforms/dft.pyi

- [ ] T204 id = "T204"
    order = 103
    prerequisites = ["T203"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/calculus/transforms stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R205: T205
Paths: sage-stubs/cli/__main__.pyi, sage-stubs/cli/eval_cmd.pyi, sage-stubs/cli/interactive_shell_cmd.pyi, sage-stubs/cli/notebook_cmd.pyi, sage-stubs/cli/options.pyi, sage-stubs/cli/run_file_cmd.pyi, sage-stubs/cli/version_cmd.pyi

- [ ] T205 id = "T205"
    order = 104
    prerequisites = ["T204"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/cli stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R206: T206
Paths: sage-stubs/coding/abstract_code.pyi, sage-stubs/coding/ag_code.pyi, sage-stubs/coding/ag_code_decoders.pyi, sage-stubs/coding/bch_code.pyi, sage-stubs/coding/binary_code.pyi, sage-stubs/coding/bounds_catalog.pyi, sage-stubs/coding/channel.pyi, sage-stubs/coding/channels_catalog.pyi

- [ ] T206 id = "T206"
    order = 105
    prerequisites = ["T205"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/coding stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R207: T207
Paths: sage-stubs/coding/code_bounds.pyi, sage-stubs/coding/code_constructions.pyi, sage-stubs/coding/codes_catalog.pyi, sage-stubs/coding/cyclic_code.pyi, sage-stubs/coding/databases.pyi, sage-stubs/coding/decoders_catalog.pyi, sage-stubs/coding/delsarte_bounds.pyi

- [ ] T207 id = "T207"
    order = 106
    prerequisites = ["T206"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/coding stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R208: T208
Paths: sage-stubs/coding/encoders_catalog.pyi, sage-stubs/coding/extended_code.pyi, sage-stubs/coding/gabidulin_code.pyi, sage-stubs/coding/golay_code.pyi, sage-stubs/coding/goppa_code.pyi, sage-stubs/coding/grs_code.pyi, sage-stubs/coding/guava.pyi

- [ ] T208 id = "T208"
    order = 107
    prerequisites = ["T207"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/coding stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R209: T209
Paths: sage-stubs/coding/hamming_code.pyi, sage-stubs/coding/information_set_decoder.pyi, sage-stubs/coding/kasami_codes.pyi, sage-stubs/coding/linear_code.pyi, sage-stubs/coding/linear_code_no_metric.pyi, sage-stubs/coding/linear_rank_metric.pyi, sage-stubs/coding/parity_check_code.pyi, sage-stubs/coding/punctured_code.pyi

- [ ] T209 id = "T209"
    order = 108
    prerequisites = ["T208"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/coding stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R210: T210
Paths: sage-stubs/coding/reed_muller_code.pyi, sage-stubs/coding/self_dual_codes.pyi, sage-stubs/coding/subfield_subcode.pyi, sage-stubs/coding/two_weight_db.pyi

- [ ] T210 id = "T210"
    order = 109
    prerequisites = ["T209"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/coding stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R211: T211
Paths: sage-stubs/coding/codecan/autgroup_can_label.pyi, sage-stubs/coding/codecan/codecan.pyi

- [ ] T211 id = "T211"
    order = 110
    prerequisites = ["T210"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/coding/codecan stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R212: T212
Paths: sage-stubs/coding/guruswami_sudan/gs_decoder.pyi, sage-stubs/coding/guruswami_sudan/interpolation.pyi, sage-stubs/coding/guruswami_sudan/utils.pyi

- [ ] T212 id = "T212"
    order = 111
    prerequisites = ["T211"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/coding/guruswami_sudan stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R214: T214
Paths: sage-stubs/combinat/SJT.pyi, sage-stubs/combinat/affine_permutation.pyi, sage-stubs/combinat/algebraic_combinatorics.pyi, sage-stubs/combinat/alternating_sign_matrix.pyi, sage-stubs/combinat/backtrack.pyi, sage-stubs/combinat/baxter_permutations.pyi, sage-stubs/combinat/bijectionist.pyi

- [ ] T214 id = "T214"
    order = 112
    prerequisites = ["T212"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R215: T215
Paths: sage-stubs/combinat/binary_recurrence_sequences.pyi, sage-stubs/combinat/binary_tree.pyi, sage-stubs/combinat/blob_algebra.pyi, sage-stubs/combinat/cartesian_product.pyi, sage-stubs/combinat/catalog_partitions.pyi, sage-stubs/combinat/cluster_complex.pyi, sage-stubs/combinat/combinat_cython.pyi

- [ ] T215 id = "T215"
    order = 113
    prerequisites = ["T214"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R216: T216
Paths: sage-stubs/combinat/combination.pyi, sage-stubs/combinat/combinatorial_map.pyi, sage-stubs/combinat/composition.pyi, sage-stubs/combinat/composition_signed.pyi, sage-stubs/combinat/composition_tableau.pyi, sage-stubs/combinat/constellation.pyi, sage-stubs/combinat/counting.pyi

- [ ] T216 id = "T216"
    order = 114
    prerequisites = ["T215"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R217: T217
Paths: sage-stubs/combinat/cyclic_sieving_phenomenon.pyi, sage-stubs/combinat/debruijn_sequence.pyi, sage-stubs/combinat/decorated_permutation.pyi, sage-stubs/combinat/degree_sequences.pyi, sage-stubs/combinat/derangements.pyi, sage-stubs/combinat/descent_algebra.pyi, sage-stubs/combinat/diagram_algebras.pyi

- [ ] T217 id = "T217"
    order = 115
    prerequisites = ["T216"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R218: T218
Paths: sage-stubs/combinat/dlx.pyi, sage-stubs/combinat/dyck_word.pyi, sage-stubs/combinat/e_one_star.pyi, sage-stubs/combinat/enumerated_sets.pyi, sage-stubs/combinat/enumeration_mod_permgroup.pyi, sage-stubs/combinat/expnums.pyi, sage-stubs/combinat/family.pyi, sage-stubs/combinat/fast_vector_partitions.pyi

- [ ] T218 id = "T218"
    order = 116
    prerequisites = ["T217"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R219: T219
Paths: sage-stubs/combinat/finite_state_machine.pyi, sage-stubs/combinat/finite_state_machine_generators.pyi, sage-stubs/combinat/fqsym.pyi, sage-stubs/combinat/free_dendriform_algebra.pyi, sage-stubs/combinat/free_module.pyi, sage-stubs/combinat/free_prelie_algebra.pyi, sage-stubs/combinat/fully_commutative_elements.pyi, sage-stubs/combinat/fully_packed_loop.pyi

- [ ] T219 id = "T219"
    order = 117
    prerequisites = ["T218"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R220: T220
Paths: sage-stubs/combinat/gelfand_tsetlin_patterns.pyi, sage-stubs/combinat/graph_path.pyi, sage-stubs/combinat/gray_codes.pyi, sage-stubs/combinat/grossman_larson_algebras.pyi, sage-stubs/combinat/growth.pyi, sage-stubs/combinat/hall_polynomial.pyi, sage-stubs/combinat/hillman_grassl.pyi, sage-stubs/combinat/integer_matrices.pyi

- [ ] T220 id = "T220"
    order = 118
    prerequisites = ["T219"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R221: T221
Paths: sage-stubs/combinat/integer_vector.pyi, sage-stubs/combinat/integer_vector_weighted.pyi, sage-stubs/combinat/integer_vectors_mod_permgroup.pyi, sage-stubs/combinat/interval_posets.pyi, sage-stubs/combinat/k_tableau.pyi, sage-stubs/combinat/kazhdan_lusztig.pyi, sage-stubs/combinat/key_polynomial.pyi, sage-stubs/combinat/knutson_tao_puzzles.pyi

- [ ] T221 id = "T221"
    order = 119
    prerequisites = ["T220"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R222: T222
Paths: sage-stubs/combinat/lr_tableau.pyi, sage-stubs/combinat/misc.pyi, sage-stubs/combinat/multiset_partition_into_sets_ordered.pyi, sage-stubs/combinat/necklace.pyi, sage-stubs/combinat/non_decreasing_parking_function.pyi, sage-stubs/combinat/nu_dyck_word.pyi, sage-stubs/combinat/nu_tamari_lattice.pyi, sage-stubs/combinat/ordered_tree.pyi

- [ ] T222 id = "T222"
    order = 120
    prerequisites = ["T221"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R223: T223
Paths: sage-stubs/combinat/output.pyi, sage-stubs/combinat/parallelogram_polyomino.pyi, sage-stubs/combinat/parking_functions.pyi, sage-stubs/combinat/partition.pyi, sage-stubs/combinat/partition_algebra.pyi, sage-stubs/combinat/partition_kleshchev.pyi, sage-stubs/combinat/partition_shifting_algebras.pyi, sage-stubs/combinat/partition_tuple.pyi

- [ ] T223 id = "T223"
    order = 121
    prerequisites = ["T222"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R224: T224
Paths: sage-stubs/combinat/partitions.pyi, sage-stubs/combinat/perfect_matching.pyi, sage-stubs/combinat/permutation.pyi, sage-stubs/combinat/permutation_cython.pyi, sage-stubs/combinat/plane_partition.pyi, sage-stubs/combinat/q_analogues.pyi, sage-stubs/combinat/q_bernoulli.pyi, sage-stubs/combinat/quickref.pyi

- [ ] T224 id = "T224"
    order = 122
    prerequisites = ["T223"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R225: T225
Paths: sage-stubs/combinat/ranker.pyi, sage-stubs/combinat/recognizable_series.pyi, sage-stubs/combinat/regular_sequence.pyi, sage-stubs/combinat/regular_sequence_bounded.pyi, sage-stubs/combinat/restricted_growth.pyi, sage-stubs/combinat/ribbon.pyi, sage-stubs/combinat/ribbon_shaped_tableau.pyi, sage-stubs/combinat/ribbon_tableau.pyi

- [ ] T225 id = "T225"
    order = 123
    prerequisites = ["T224"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R226: T226
Paths: sage-stubs/combinat/rooted_tree.pyi, sage-stubs/combinat/rsk.pyi, sage-stubs/combinat/schubert_polynomial.pyi, sage-stubs/combinat/set_partition.pyi, sage-stubs/combinat/set_partition_iterator.pyi, sage-stubs/combinat/set_partition_ordered.pyi, sage-stubs/combinat/shard_order.pyi, sage-stubs/combinat/shifted_primed_tableau.pyi

- [ ] T226 id = "T226"
    order = 124
    prerequisites = ["T225"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R227: T227
Paths: sage-stubs/combinat/shuffle.pyi, sage-stubs/combinat/sidon_sets.pyi, sage-stubs/combinat/similarity_class_type.pyi, sage-stubs/combinat/sine_gordon.pyi, sage-stubs/combinat/six_vertex_model.pyi, sage-stubs/combinat/skew_partition.pyi, sage-stubs/combinat/skew_tableau.pyi, sage-stubs/combinat/sloane_functions.pyi

- [ ] T227 id = "T227"
    order = 125
    prerequisites = ["T226"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R228: T228
Paths: sage-stubs/combinat/specht_module.pyi, sage-stubs/combinat/subset.pyi, sage-stubs/combinat/subsets_hereditary.pyi, sage-stubs/combinat/subsets_pairwise.pyi, sage-stubs/combinat/subword.pyi, sage-stubs/combinat/subword_complex.pyi, sage-stubs/combinat/subword_complex_c.pyi, sage-stubs/combinat/super_tableau.pyi

- [ ] T228 id = "T228"
    order = 126
    prerequisites = ["T227"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R229: T229
Paths: sage-stubs/combinat/superpartition.pyi, sage-stubs/combinat/symmetric_group_algebra.pyi, sage-stubs/combinat/symmetric_group_representations.pyi, sage-stubs/combinat/t_sequences.pyi, sage-stubs/combinat/tableau.pyi, sage-stubs/combinat/tableau_residues.pyi, sage-stubs/combinat/tableau_tuple.pyi, sage-stubs/combinat/tamari_blossoming_tree.pyi

- [ ] T229 id = "T229"
    order = 127
    prerequisites = ["T228"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R230: T230
Paths: sage-stubs/combinat/tamari_lattices.pyi, sage-stubs/combinat/tiling.pyi, sage-stubs/combinat/tools.pyi, sage-stubs/combinat/triangles_FHM.pyi, sage-stubs/combinat/tuple.pyi, sage-stubs/combinat/tutorial.pyi, sage-stubs/combinat/vector_partition.pyi, sage-stubs/combinat/yang_baxter_graph.pyi

- [ ] T230 id = "T230"
    order = 128
    prerequisites = ["T229"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R231: T231
Paths: sage-stubs/combinat/chas/fsym.pyi, sage-stubs/combinat/chas/wqsym.pyi

- [ ] T231 id = "T231"
    order = 129
    prerequisites = ["T230"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/chas stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R232: T232
Paths: sage-stubs/combinat/cluster_algebra_quiver/interact.pyi, sage-stubs/combinat/cluster_algebra_quiver/mutation_class.pyi, sage-stubs/combinat/cluster_algebra_quiver/mutation_type.pyi, sage-stubs/combinat/cluster_algebra_quiver/quiver.pyi, sage-stubs/combinat/cluster_algebra_quiver/quiver_mutation_type.pyi

- [ ] T232 id = "T232"
    order = 130
    prerequisites = ["T231"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/cluster_algebra_quiver stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R233: T233
Paths: sage-stubs/combinat/crystals/affine.pyi, sage-stubs/combinat/crystals/affine_factorization.pyi, sage-stubs/combinat/crystals/affinization.pyi, sage-stubs/combinat/crystals/alcove_path.pyi, sage-stubs/combinat/crystals/bkk_crystals.pyi, sage-stubs/combinat/crystals/catalog.pyi, sage-stubs/combinat/crystals/catalog_elementary_crystals.pyi, sage-stubs/combinat/crystals/catalog_infinity_crystals.pyi

- [ ] T233 id = "T233"
    order = 131
    prerequisites = ["T232"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/crystals stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R234: T234
Paths: sage-stubs/combinat/crystals/catalog_kirillov_reshetikhin.pyi, sage-stubs/combinat/crystals/direct_sum.pyi, sage-stubs/combinat/crystals/elementary_crystals.pyi, sage-stubs/combinat/crystals/fast_crystals.pyi, sage-stubs/combinat/crystals/fully_commutative_stable_grothendieck.pyi, sage-stubs/combinat/crystals/generalized_young_walls.pyi, sage-stubs/combinat/crystals/highest_weight_crystals.pyi

- [ ] T234 id = "T234"
    order = 132
    prerequisites = ["T233"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/crystals stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R235: T235
Paths: sage-stubs/combinat/crystals/induced_structure.pyi, sage-stubs/combinat/crystals/infinity_crystals.pyi, sage-stubs/combinat/crystals/kac_modules.pyi, sage-stubs/combinat/crystals/kirillov_reshetikhin.pyi, sage-stubs/combinat/crystals/kyoto_path_model.pyi, sage-stubs/combinat/crystals/letters.pyi, sage-stubs/combinat/crystals/littelmann_path.pyi, sage-stubs/combinat/crystals/monomial_crystals.pyi

- [ ] T235 id = "T235"
    order = 133
    prerequisites = ["T234"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/crystals stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R236: T236
Paths: sage-stubs/combinat/crystals/multisegments.pyi, sage-stubs/combinat/crystals/mv_polytopes.pyi, sage-stubs/combinat/crystals/pbw_crystal.pyi, sage-stubs/combinat/crystals/polyhedral_realization.pyi, sage-stubs/combinat/crystals/spins.pyi, sage-stubs/combinat/crystals/star_crystal.pyi, sage-stubs/combinat/crystals/subcrystal.pyi, sage-stubs/combinat/crystals/tensor_product.pyi

- [ ] T236 id = "T236"
    order = 134
    prerequisites = ["T235"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/crystals stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R237: T237
Paths: sage-stubs/combinat/crystals/tensor_product_element.pyi, sage-stubs/combinat/crystals/virtual_crystal.pyi

- [ ] T237 id = "T237"
    order = 135
    prerequisites = ["T236"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/crystals stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R238: T238
Paths: sage-stubs/combinat/designs/MOLS_handbook_data.pyi, sage-stubs/combinat/designs/bibd.pyi, sage-stubs/combinat/designs/covering_array.pyi, sage-stubs/combinat/designs/covering_design.pyi, sage-stubs/combinat/designs/database.pyi, sage-stubs/combinat/designs/design_catalog.pyi, sage-stubs/combinat/designs/designs_pyx.pyi

- [ ] T238 id = "T238"
    order = 136
    prerequisites = ["T237"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/designs stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R239: T239
Paths: sage-stubs/combinat/designs/difference_matrices.pyi, sage-stubs/combinat/designs/evenly_distributed_sets.pyi, sage-stubs/combinat/designs/ext_rep.pyi, sage-stubs/combinat/designs/gen_quadrangles_with_spread.pyi, sage-stubs/combinat/designs/group_divisible_designs.pyi, sage-stubs/combinat/designs/latin_squares.pyi

- [ ] T239 id = "T239"
    order = 137
    prerequisites = ["T238"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/designs stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R240: T240
Paths: sage-stubs/combinat/designs/orthogonal_arrays.pyi, sage-stubs/combinat/designs/orthogonal_arrays_build_recursive.pyi, sage-stubs/combinat/designs/orthogonal_arrays_find_recursive.pyi, sage-stubs/combinat/designs/resolvable_bibd.pyi, sage-stubs/combinat/designs/steiner_quadruple_systems.pyi, sage-stubs/combinat/designs/subhypergraph_search.pyi

- [ ] T240 id = "T240"
    order = 138
    prerequisites = ["T239"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/designs stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R241: T241
Paths: sage-stubs/combinat/integer_lists/__init__.pyi, sage-stubs/combinat/integer_lists/base.pyi, sage-stubs/combinat/integer_lists/nn.pyi

- [ ] T241 id = "T241"
    order = 139
    prerequisites = ["T240"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/integer_lists stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R242: T242
Paths: sage-stubs/combinat/matrices/dancing_links.pyi, sage-stubs/combinat/matrices/dlxcpp.pyi

- [ ] T242 id = "T242"
    order = 140
    prerequisites = ["T241"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/matrices stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R243: T243
Paths: sage-stubs/combinat/ncsf_qsym/combinatorics.pyi, sage-stubs/combinat/ncsf_qsym/generic_basis_code.pyi, sage-stubs/combinat/ncsf_qsym/tutorial.pyi

- [ ] T243 id = "T243"
    order = 141
    prerequisites = ["T242"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/ncsf_qsym stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R244: T244
Paths: sage-stubs/combinat/ncsym/bases.pyi, sage-stubs/combinat/ncsym/dual.pyi, sage-stubs/combinat/ncsym/ncsym.pyi

- [ ] T244 id = "T244"
    order = 142
    prerequisites = ["T243"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/ncsym stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R245: T245
Paths: sage-stubs/combinat/path_tableaux/catalog.pyi, sage-stubs/combinat/path_tableaux/dyck_path.pyi, sage-stubs/combinat/path_tableaux/frieze.pyi, sage-stubs/combinat/path_tableaux/path_tableau.pyi, sage-stubs/combinat/path_tableaux/semistandard.pyi

- [ ] T245 id = "T245"
    order = 143
    prerequisites = ["T244"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/path_tableaux stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R246: T246
Paths: sage-stubs/combinat/posets/bubble_shuffle.pyi, sage-stubs/combinat/posets/cartesian_product.pyi, sage-stubs/combinat/posets/d_complete.pyi, sage-stubs/combinat/posets/elements.pyi, sage-stubs/combinat/posets/forest.pyi, sage-stubs/combinat/posets/hasse_cython.pyi, sage-stubs/combinat/posets/hasse_cython_flint.pyi

- [ ] T246 id = "T246"
    order = 144
    prerequisites = ["T245"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/posets stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R247: T247
Paths: sage-stubs/combinat/posets/hochschild_lattice.pyi, sage-stubs/combinat/posets/incidence_algebras.pyi, sage-stubs/combinat/posets/linear_extension_iterator.pyi, sage-stubs/combinat/posets/mobile.pyi, sage-stubs/combinat/posets/moebius_algebra.pyi, sage-stubs/combinat/posets/poset_examples.pyi

- [ ] T247 id = "T247"
    order = 145
    prerequisites = ["T246"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/posets stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R248: T248
Paths: sage-stubs/combinat/posets/sashes.pyi

- [ ] T248 id = "T248"
    order = 146
    prerequisites = ["T247"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/posets stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R249: T249
Paths: sage-stubs/combinat/rigged_configurations/bij_abstract_class.pyi, sage-stubs/combinat/rigged_configurations/bij_infinity.pyi, sage-stubs/combinat/rigged_configurations/bij_type_A.pyi, sage-stubs/combinat/rigged_configurations/bij_type_A2_dual.pyi, sage-stubs/combinat/rigged_configurations/bij_type_A2_even.pyi, sage-stubs/combinat/rigged_configurations/bij_type_A2_odd.pyi, sage-stubs/combinat/rigged_configurations/bij_type_B.pyi, sage-stubs/combinat/rigged_configurations/bij_type_C.pyi

- [ ] T249 id = "T249"
    order = 147
    prerequisites = ["T248"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/rigged_configurations stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R250: T250
Paths: sage-stubs/combinat/rigged_configurations/bij_type_D.pyi, sage-stubs/combinat/rigged_configurations/bij_type_D_tri.pyi, sage-stubs/combinat/rigged_configurations/bij_type_D_twisted.pyi, sage-stubs/combinat/rigged_configurations/bij_type_E67.pyi, sage-stubs/combinat/rigged_configurations/bijection.pyi, sage-stubs/combinat/rigged_configurations/kleber_tree.pyi, sage-stubs/combinat/rigged_configurations/kr_tableaux.pyi, sage-stubs/combinat/rigged_configurations/rc_crystal.pyi

- [ ] T250 id = "T250"
    order = 148
    prerequisites = ["T249"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/rigged_configurations stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R251: T251
Paths: sage-stubs/combinat/rigged_configurations/rc_infinity.pyi, sage-stubs/combinat/rigged_configurations/rigged_configuration_element.pyi, sage-stubs/combinat/rigged_configurations/rigged_configurations.pyi, sage-stubs/combinat/rigged_configurations/rigged_partition.pyi, sage-stubs/combinat/rigged_configurations/tensor_product_kr_tableaux.pyi, sage-stubs/combinat/rigged_configurations/tensor_product_kr_tableaux_element.pyi

- [ ] T251 id = "T251"
    order = 149
    prerequisites = ["T250"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/rigged_configurations stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R252: T252
Paths: sage-stubs/combinat/root_system/ambient_space.pyi, sage-stubs/combinat/root_system/associahedron.pyi, sage-stubs/combinat/root_system/braid_move_calculator.pyi, sage-stubs/combinat/root_system/braid_orbit.pyi

- [ ] T252 id = "T252"
    order = 150
    prerequisites = ["T251"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/root_system stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R253: T253
Paths: sage-stubs/combinat/root_system/coxeter_type.pyi, sage-stubs/combinat/root_system/dynkin_diagram.pyi, sage-stubs/combinat/root_system/extended_affine_weyl_group.pyi, sage-stubs/combinat/root_system/fundamental_group.pyi, sage-stubs/combinat/root_system/hecke_algebra_representation.pyi, sage-stubs/combinat/root_system/integrable_representations.pyi, sage-stubs/combinat/root_system/non_symmetric_macdonald_polynomials.pyi, sage-stubs/combinat/root_system/pieri_factors.pyi

- [ ] T253 id = "T253"
    order = 151
    prerequisites = ["T252"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/root_system stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R254: T254
Paths: sage-stubs/combinat/root_system/plot.pyi, sage-stubs/combinat/root_system/reflection_group_c.pyi, sage-stubs/combinat/root_system/reflection_group_complex.pyi, sage-stubs/combinat/root_system/reflection_group_element.pyi, sage-stubs/combinat/root_system/reflection_group_real.pyi, sage-stubs/combinat/root_system/root_lattice_realization_algebras.pyi, sage-stubs/combinat/root_system/root_lattice_realizations.pyi, sage-stubs/combinat/root_system/root_space.pyi

- [ ] T254 id = "T254"
    order = 152
    prerequisites = ["T253"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/root_system stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R255: T255
Paths: sage-stubs/combinat/root_system/type_A.pyi, sage-stubs/combinat/root_system/type_A_affine.pyi, sage-stubs/combinat/root_system/type_A_infinity.pyi, sage-stubs/combinat/root_system/type_B.pyi, sage-stubs/combinat/root_system/type_BC_affine.pyi, sage-stubs/combinat/root_system/type_B_affine.pyi, sage-stubs/combinat/root_system/type_C.pyi

- [ ] T255 id = "T255"
    order = 153
    prerequisites = ["T254"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/root_system stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R256: T256
Paths: sage-stubs/combinat/root_system/type_C_affine.pyi, sage-stubs/combinat/root_system/type_D.pyi, sage-stubs/combinat/root_system/type_D_affine.pyi, sage-stubs/combinat/root_system/type_E.pyi, sage-stubs/combinat/root_system/type_E_affine.pyi, sage-stubs/combinat/root_system/type_F.pyi, sage-stubs/combinat/root_system/type_F_affine.pyi, sage-stubs/combinat/root_system/type_G.pyi

- [ ] T256 id = "T256"
    order = 154
    prerequisites = ["T255"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/root_system stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R257: T257
Paths: sage-stubs/combinat/root_system/type_G_affine.pyi, sage-stubs/combinat/root_system/type_H.pyi, sage-stubs/combinat/root_system/type_I.pyi, sage-stubs/combinat/root_system/type_Q.pyi, sage-stubs/combinat/root_system/type_affine.pyi, sage-stubs/combinat/root_system/type_dual.pyi, sage-stubs/combinat/root_system/type_folded.pyi, sage-stubs/combinat/root_system/type_marked.pyi

- [ ] T257 id = "T257"
    order = 155
    prerequisites = ["T256"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/root_system stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R258: T258
Paths: sage-stubs/combinat/root_system/type_reducible.pyi, sage-stubs/combinat/root_system/type_relabel.pyi, sage-stubs/combinat/root_system/type_super_A.pyi, sage-stubs/combinat/root_system/weight_lattice_realizations.pyi, sage-stubs/combinat/root_system/weight_space.pyi, sage-stubs/combinat/root_system/weyl_group.pyi

- [ ] T258 id = "T258"
    order = 156
    prerequisites = ["T257"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/root_system stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R259: T259
Paths: sage-stubs/combinat/sf/abreu_nigro.pyi, sage-stubs/combinat/sf/character.pyi, sage-stubs/combinat/sf/classical.pyi, sage-stubs/combinat/sf/dual.pyi, sage-stubs/combinat/sf/elementary.pyi, sage-stubs/combinat/sf/hall_littlewood.pyi, sage-stubs/combinat/sf/hecke.pyi, sage-stubs/combinat/sf/homogeneous.pyi

- [ ] T259 id = "T259"
    order = 157
    prerequisites = ["T258"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/sf stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R260: T260
Paths: sage-stubs/combinat/sf/jack.pyi, sage-stubs/combinat/sf/k_dual.pyi, sage-stubs/combinat/sf/kfpoly.pyi, sage-stubs/combinat/sf/llt.pyi, sage-stubs/combinat/sf/macdonald.pyi, sage-stubs/combinat/sf/multiplicative.pyi, sage-stubs/combinat/sf/new_kschur.pyi

- [ ] T260 id = "T260"
    order = 158
    prerequisites = ["T259"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/sf stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R261: T261
Paths: sage-stubs/combinat/sf/ns_macdonald.pyi, sage-stubs/combinat/sf/orthogonal.pyi, sage-stubs/combinat/sf/orthotriang.pyi, sage-stubs/combinat/sf/sf.pyi, sage-stubs/combinat/sf/sfa.pyi, sage-stubs/combinat/sf/symplectic.pyi

- [ ] T261 id = "T261"
    order = 159
    prerequisites = ["T260"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/sf stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R262: T262
Paths: sage-stubs/combinat/sf/witt.pyi

- [ ] T262 id = "T262"
    order = 160
    prerequisites = ["T261"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/sf stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R263: T263
Paths: sage-stubs/combinat/species/characteristic_species.pyi, sage-stubs/combinat/species/composition_species.pyi, sage-stubs/combinat/species/cycle_species.pyi, sage-stubs/combinat/species/empty_species.pyi, sage-stubs/combinat/species/functorial_composition_species.pyi, sage-stubs/combinat/species/library.pyi, sage-stubs/combinat/species/linear_order_species.pyi

- [ ] T263 id = "T263"
    order = 161
    prerequisites = ["T262"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/species stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R264: T264
Paths: sage-stubs/combinat/species/misc.pyi, sage-stubs/combinat/species/partition_species.pyi, sage-stubs/combinat/species/permutation_species.pyi, sage-stubs/combinat/species/product_species.pyi, sage-stubs/combinat/species/recursive_species.pyi, sage-stubs/combinat/species/set_species.pyi, sage-stubs/combinat/species/species.pyi

- [ ] T264 id = "T264"
    order = 162
    prerequisites = ["T263"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/species stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R265: T265
Paths: sage-stubs/combinat/species/subset_species.pyi, sage-stubs/combinat/species/sum_species.pyi

- [ ] T265 id = "T265"
    order = 163
    prerequisites = ["T264"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/species stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R266: T266
Paths: sage-stubs/combinat/words/alphabet.pyi, sage-stubs/combinat/words/finite_word.pyi, sage-stubs/combinat/words/infinite_word.pyi, sage-stubs/combinat/words/lyndon_word.pyi, sage-stubs/combinat/words/morphic.pyi, sage-stubs/combinat/words/morphism.pyi, sage-stubs/combinat/words/paths.pyi, sage-stubs/combinat/words/shuffle_product.pyi

- [ ] T266 id = "T266"
    order = 164
    prerequisites = ["T265"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/words stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R267: T267
Paths: sage-stubs/combinat/words/suffix_trees.pyi, sage-stubs/combinat/words/word.pyi, sage-stubs/combinat/words/word_char.pyi, sage-stubs/combinat/words/word_datatypes.pyi, sage-stubs/combinat/words/word_generators.pyi, sage-stubs/combinat/words/word_infinite_datatypes.pyi, sage-stubs/combinat/words/word_options.pyi, sage-stubs/combinat/words/words.pyi

- [ ] T267 id = "T267"
    order = 165
    prerequisites = ["T266"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/combinat/words stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R268: T268
Paths: sage-stubs/cpython/debug.pyi

- [ ] T268 id = "T268"
    order = 166
    prerequisites = ["T267"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/cpython stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R269: T269
Paths: sage-stubs/crypto/boolean_function.pyi, sage-stubs/crypto/cipher.pyi, sage-stubs/crypto/classical.pyi, sage-stubs/crypto/classical_cipher.pyi, sage-stubs/crypto/cryptosystem.pyi, sage-stubs/crypto/lattice.pyi, sage-stubs/crypto/lfsr.pyi, sage-stubs/crypto/lwe.pyi

- [ ] T269 id = "T269"
    order = 167
    prerequisites = ["T268"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/crypto stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R270: T270
Paths: sage-stubs/crypto/sbox.pyi, sage-stubs/crypto/sboxes.pyi, sage-stubs/crypto/stream.pyi, sage-stubs/crypto/stream_cipher.pyi

- [ ] T270 id = "T270"
    order = 168
    prerequisites = ["T269"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/crypto stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R271: T271
Paths: sage-stubs/crypto/block_cipher/des.pyi, sage-stubs/crypto/block_cipher/miniaes.pyi, sage-stubs/crypto/block_cipher/present.pyi, sage-stubs/crypto/block_cipher/sdes.pyi

- [ ] T271 id = "T271"
    order = 169
    prerequisites = ["T270"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/crypto/block_cipher stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R272: T272
Paths: sage-stubs/crypto/mq/rijndael_gf.pyi, sage-stubs/crypto/mq/sbox.pyi, sage-stubs/crypto/mq/sr.pyi

- [ ] T272 id = "T272"
    order = 170
    prerequisites = ["T271"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/crypto/mq stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R274: T274
Paths: sage-stubs/crypto/public_key/key_exchange/key_exchange_base.pyi, sage-stubs/crypto/public_key/key_exchange/sidh.pyi

- [ ] T274 id = "T274"
    order = 171
    prerequisites = ["T272"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/crypto/public_key/key_exchange stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R275: T275
Paths: sage-stubs/data_structures/binary_search.pyi, sage-stubs/data_structures/bitset_base.pyi, sage-stubs/data_structures/mutable_poset.pyi, sage-stubs/data_structures/pairing_heap.pyi, sage-stubs/data_structures/stream.pyi

- [ ] T275 id = "T275"
    order = 172
    prerequisites = ["T274"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/data_structures stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R276: T276
Paths: sage-stubs/databases/conway.pyi, sage-stubs/databases/cremona.pyi, sage-stubs/databases/cubic_hecke_db.pyi, sage-stubs/databases/cunningham_tables.pyi, sage-stubs/databases/db_class_polynomials.pyi, sage-stubs/databases/db_modular_polynomials.pyi, sage-stubs/databases/jones.pyi

- [ ] T276 id = "T276"
    order = 173
    prerequisites = ["T275"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/databases stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R277: T277
Paths: sage-stubs/databases/knotinfo_db.pyi, sage-stubs/databases/odlyzko.pyi, sage-stubs/databases/oeis.pyi, sage-stubs/databases/sloane.pyi, sage-stubs/databases/sql_db.pyi, sage-stubs/databases/stein_watkins.pyi, sage-stubs/databases/symbolic_data.pyi

- [ ] T277 id = "T277"
    order = 174
    prerequisites = ["T276"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/databases stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R278: T278
Paths: sage-stubs/doctest/__main__.pyi, sage-stubs/doctest/check_tolerance.pyi, sage-stubs/doctest/control.pyi, sage-stubs/doctest/external.pyi, sage-stubs/doctest/fixtures.pyi, sage-stubs/doctest/forker.pyi, sage-stubs/doctest/marked_output.pyi, sage-stubs/doctest/parsing.pyi

- [ ] T278 id = "T278"
    order = 175
    prerequisites = ["T277"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/doctest stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R279: T279
Paths: sage-stubs/doctest/reporting.pyi, sage-stubs/doctest/rif_tol.pyi, sage-stubs/doctest/sources.pyi, sage-stubs/doctest/test.pyi, sage-stubs/doctest/util.pyi

- [ ] T279 id = "T279"
    order = 176
    prerequisites = ["T278"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/doctest stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R280: T280
Paths: sage-stubs/dynamics/finite_dynamical_system.pyi, sage-stubs/dynamics/finite_dynamical_system_catalog.pyi

- [ ] T280 id = "T280"
    order = 177
    prerequisites = ["T279"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/dynamics stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R281: T281
Paths: sage-stubs/dynamics/arithmetic_dynamics/affine_ds.pyi, sage-stubs/dynamics/arithmetic_dynamics/berkovich_ds.pyi, sage-stubs/dynamics/arithmetic_dynamics/dynamical_semigroup.pyi, sage-stubs/dynamics/arithmetic_dynamics/endPN_automorphism_group.pyi, sage-stubs/dynamics/arithmetic_dynamics/endPN_minimal_model.pyi, sage-stubs/dynamics/arithmetic_dynamics/generic_ds.pyi, sage-stubs/dynamics/arithmetic_dynamics/product_projective_ds.pyi, sage-stubs/dynamics/arithmetic_dynamics/projective_ds.pyi

- [ ] T281 id = "T281"
    order = 178
    prerequisites = ["T280"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/dynamics/arithmetic_dynamics stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R282: T282
Paths: sage-stubs/dynamics/arithmetic_dynamics/projective_ds_helper.pyi, sage-stubs/dynamics/arithmetic_dynamics/wehlerK3.pyi

- [ ] T282 id = "T282"
    order = 179
    prerequisites = ["T281"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/dynamics/arithmetic_dynamics stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R283: T283
Paths: sage-stubs/dynamics/cellular_automata/catalog.pyi, sage-stubs/dynamics/cellular_automata/elementary.pyi, sage-stubs/dynamics/cellular_automata/glca.pyi, sage-stubs/dynamics/cellular_automata/solitons.pyi

- [ ] T283 id = "T283"
    order = 180
    prerequisites = ["T282"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/dynamics/cellular_automata stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R284: T284
Paths: sage-stubs/dynamics/complex_dynamics/mandel_julia_helper.pyi

- [ ] T284 id = "T284"
    order = 181
    prerequisites = ["T283"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/dynamics/complex_dynamics stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R285: T285
Paths: sage-stubs/ext/fast_callable.pyi, sage-stubs/ext/fast_eval.pyi, sage-stubs/ext/memory.pyi

- [ ] T285 id = "T285"
    order = 182
    prerequisites = ["T284"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/ext stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R286: T286
Paths: sage-stubs/ext_data/nbconvert/postprocess.pyi

- [ ] T286 id = "T286"
    order = 183
    prerequisites = ["T285"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/ext_data/nbconvert stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R287: T287
Paths: sage-stubs/features/bitness.pyi, sage-stubs/features/bliss.pyi, sage-stubs/features/brial.pyi, sage-stubs/features/build_feature.pyi, sage-stubs/features/cddlib.pyi, sage-stubs/features/coxeter3.pyi, sage-stubs/features/csdp.pyi, sage-stubs/features/cython.pyi

- [ ] T287 id = "T287"
    order = 184
    prerequisites = ["T286"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/features stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R288: T288
Paths: sage-stubs/features/databases.pyi, sage-stubs/features/dot2tex.pyi, sage-stubs/features/dvipng.pyi, sage-stubs/features/ecm.pyi, sage-stubs/features/ffmpeg.pyi, sage-stubs/features/flatter.pyi, sage-stubs/features/four_ti_2.pyi, sage-stubs/features/fricas.pyi

- [ ] T288 id = "T288"
    order = 185
    prerequisites = ["T287"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/features stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R289: T289
Paths: sage-stubs/features/gap.pyi, sage-stubs/features/gfan.pyi, sage-stubs/features/giac.pyi, sage-stubs/features/graph_generators.pyi, sage-stubs/features/graphviz.pyi, sage-stubs/features/igraph.pyi, sage-stubs/features/imagemagick.pyi, sage-stubs/features/info.pyi

- [ ] T289 id = "T289"
    order = 186
    prerequisites = ["T288"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/features stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R290: T290
Paths: sage-stubs/features/interfaces.pyi, sage-stubs/features/internet.pyi, sage-stubs/features/jmol.pyi, sage-stubs/features/join_feature.pyi, sage-stubs/features/kenzo.pyi, sage-stubs/features/khoca.pyi, sage-stubs/features/latex.pyi, sage-stubs/features/latte.pyi

- [ ] T290 id = "T290"
    order = 187
    prerequisites = ["T289"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/features stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R291: T291
Paths: sage-stubs/features/libhomfly.pyi, sage-stubs/features/lrs.pyi, sage-stubs/features/mcqd.pyi, sage-stubs/features/meataxe.pyi, sage-stubs/features/meson_editable.pyi, sage-stubs/features/mip_backends.pyi, sage-stubs/features/msolve.pyi, sage-stubs/features/nauty.pyi

- [ ] T291 id = "T291"
    order = 188
    prerequisites = ["T290"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/features stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R292: T292
Paths: sage-stubs/features/normaliz.pyi, sage-stubs/features/palp.pyi, sage-stubs/features/pandoc.pyi, sage-stubs/features/phitigra.pyi, sage-stubs/features/pkg_systems.pyi, sage-stubs/features/polymake.pyi, sage-stubs/features/poppler.pyi, sage-stubs/features/rankwidth.pyi

- [ ] T292 id = "T292"
    order = 189
    prerequisites = ["T291"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/features stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R293: T293
Paths: sage-stubs/features/rubiks.pyi, sage-stubs/features/sagemath.pyi, sage-stubs/features/sat.pyi, sage-stubs/features/singular.pyi, sage-stubs/features/sirocco.pyi, sage-stubs/features/sloane_database.pyi, sage-stubs/features/sphinx.pyi, sage-stubs/features/standard.pyi

- [ ] T293 id = "T293"
    order = 190
    prerequisites = ["T292"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/features stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R294: T294
Paths: sage-stubs/features/symengine_py.pyi, sage-stubs/features/tdlib.pyi, sage-stubs/features/threejs.pyi, sage-stubs/features/topcom.pyi

- [ ] T294 id = "T294"
    order = 191
    prerequisites = ["T293"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/features stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R295: T295
Paths: sage-stubs/functions/hypergeometric.pyi, sage-stubs/functions/log.pyi, sage-stubs/functions/orthogonal_polys.pyi

- [ ] T295 id = "T295"
    order = 192
    prerequisites = ["T294"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/functions stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R296: T296
Paths: sage-stubs/functions/other.pyi, sage-stubs/functions/piecewise.pyi, sage-stubs/functions/prime_pi.pyi, sage-stubs/functions/spike_function.pyi

- [ ] T296 id = "T296"
    order = 193
    prerequisites = ["T295"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/functions stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R297: T297
Paths: sage-stubs/game_theory/catalog.pyi, sage-stubs/game_theory/catalog_normal_form_games.pyi, sage-stubs/game_theory/cooperative_game.pyi, sage-stubs/game_theory/matching_game.pyi, sage-stubs/game_theory/normal_form_game.pyi, sage-stubs/game_theory/parser.pyi

- [ ] T297 id = "T297"
    order = 194
    prerequisites = ["T296"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/game_theory stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R298: T298
Paths: sage-stubs/games/hexad.pyi, sage-stubs/games/quantumino.pyi, sage-stubs/games/sudoku.pyi, sage-stubs/games/sudoku_backtrack.pyi

- [ ] T298 id = "T298"
    order = 195
    prerequisites = ["T297"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/games stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R299: T299
Paths: sage-stubs/geometry/cone.pyi, sage-stubs/geometry/fan.pyi, sage-stubs/geometry/fan_morphism.pyi

- [ ] T299 id = "T299"
    order = 196
    prerequisites = ["T298"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/geometry stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R300: T300
Paths: sage-stubs/geometry/lattice_polytope.pyi, sage-stubs/geometry/point_collection.pyi

- [ ] T300 id = "T300"
    order = 197
    prerequisites = ["T299"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/geometry stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R301: T301
Paths: sage-stubs/geometry/toric_lattice.pyi, sage-stubs/geometry/toric_lattice_element.pyi

- [ ] T301 id = "T301"
    order = 198
    prerequisites = ["T300"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/geometry stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R304: T304
Paths: sage-stubs/geometry/polyhedron/base0.pyi

- [ ] T304 id = "T304"
    order = 199
    prerequisites = ["T301"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/geometry/polyhedron stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R307: T307
Paths: sage-stubs/geometry/polyhedron/parent.pyi

- [ ] T307 id = "T307"
    order = 200
    prerequisites = ["T304"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/geometry/polyhedron stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R323: T323
Paths: sage-stubs/groups/artin.pyi, sage-stubs/groups/braid.pyi, sage-stubs/groups/cactus_group.pyi, sage-stubs/groups/cubic_braid.pyi, sage-stubs/groups/finitely_presented.pyi, sage-stubs/groups/finitely_presented_catalog.pyi, sage-stubs/groups/finitely_presented_named.pyi

- [ ] T323 id = "T323"
    order = 201
    prerequisites = ["T307"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/groups stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R324: T324
Paths: sage-stubs/groups/galois_group_perm.pyi, sage-stubs/groups/generic.pyi, sage-stubs/groups/group_exp.pyi, sage-stubs/groups/group_semidirect_product.pyi, sage-stubs/groups/groups_catalog.pyi, sage-stubs/groups/indexed_free_group.pyi

- [ ] T324 id = "T324"
    order = 202
    prerequisites = ["T323"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/groups stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R325: T325
Paths: sage-stubs/groups/kernel_subgroup.pyi, sage-stubs/groups/libgap_group.pyi, sage-stubs/groups/libgap_morphism.pyi, sage-stubs/groups/raag.pyi

- [ ] T325 id = "T325"
    order = 203
    prerequisites = ["T324"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/groups stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R326: T326
Paths: sage-stubs/groups/abelian_gps/abelian_group.pyi, sage-stubs/groups/abelian_gps/abelian_group_gap.pyi, sage-stubs/groups/abelian_gps/abelian_group_morphism.pyi, sage-stubs/groups/abelian_gps/element_base.pyi

- [ ] T326 id = "T326"
    order = 204
    prerequisites = ["T325"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/groups/abelian_gps stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R327: T327
Paths: sage-stubs/groups/additive_abelian/additive_abelian_group.pyi, sage-stubs/groups/additive_abelian/additive_abelian_wrapper.pyi

- [ ] T327 id = "T327"
    order = 205
    prerequisites = ["T326"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/groups/additive_abelian stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R328: T328
Paths: sage-stubs/groups/affine_gps/affine_group.pyi, sage-stubs/groups/affine_gps/catalog.pyi, sage-stubs/groups/affine_gps/euclidean_group.pyi, sage-stubs/groups/affine_gps/group_element.pyi

- [ ] T328 id = "T328"
    order = 206
    prerequisites = ["T327"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/groups/affine_gps stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R329: T329
Paths: sage-stubs/groups/lie_gps/catalog.pyi, sage-stubs/groups/lie_gps/nilpotent_lie_group.pyi

- [ ] T329 id = "T329"
    order = 207
    prerequisites = ["T328"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/groups/lie_gps stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R330: T330
Paths: sage-stubs/groups/matrix_gps/binary_dihedral.pyi, sage-stubs/groups/matrix_gps/catalog.pyi, sage-stubs/groups/matrix_gps/finitely_generated.pyi, sage-stubs/groups/matrix_gps/finitely_generated_gap.pyi, sage-stubs/groups/matrix_gps/group_element.pyi, sage-stubs/groups/matrix_gps/heisenberg.pyi, sage-stubs/groups/matrix_gps/linear.pyi

- [ ] T330 id = "T330"
    order = 208
    prerequisites = ["T329"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/groups/matrix_gps stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R331: T331
Paths: sage-stubs/groups/matrix_gps/linear_gap.pyi, sage-stubs/groups/matrix_gps/matrix_group.pyi, sage-stubs/groups/matrix_gps/named_group.pyi, sage-stubs/groups/matrix_gps/named_group_gap.pyi, sage-stubs/groups/matrix_gps/orthogonal_gap.pyi, sage-stubs/groups/matrix_gps/pickling_overrides.pyi

- [ ] T331 id = "T331"
    order = 209
    prerequisites = ["T330"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/groups/matrix_gps stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R332: T332
Paths: sage-stubs/groups/matrix_gps/symplectic_gap.pyi, sage-stubs/groups/matrix_gps/unitary_gap.pyi

- [ ] T332 id = "T332"
    order = 210
    prerequisites = ["T331"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/groups/matrix_gps stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R333: T333
Paths: sage-stubs/groups/misc_gps/argument_groups.pyi, sage-stubs/groups/misc_gps/imaginary_groups.pyi, sage-stubs/groups/misc_gps/misc_groups.pyi, sage-stubs/groups/misc_gps/misc_groups_catalog.pyi

- [ ] T333 id = "T333"
    order = 211
    prerequisites = ["T332"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/groups/misc_gps stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R334: T334
Paths: sage-stubs/groups/perm_gps/constructor.pyi, sage-stubs/groups/perm_gps/cubegroup.pyi, sage-stubs/groups/perm_gps/permgroup.pyi, sage-stubs/groups/perm_gps/permgroup_morphism.pyi, sage-stubs/groups/perm_gps/permgroup_named.pyi, sage-stubs/groups/perm_gps/permutation_groups_catalog.pyi, sage-stubs/groups/perm_gps/symgp_conjugacy_class.pyi

- [ ] T334 id = "T334"
    order = 212
    prerequisites = ["T333"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/groups/perm_gps stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R335: T335
Paths: sage-stubs/groups/perm_gps/partn_ref/automorphism_group_canonical_label.pyi, sage-stubs/groups/perm_gps/partn_ref/canonical_augmentation.pyi, sage-stubs/groups/perm_gps/partn_ref/data_structures.pyi, sage-stubs/groups/perm_gps/partn_ref/double_coset.pyi, sage-stubs/groups/perm_gps/partn_ref/refinement_binary.pyi, sage-stubs/groups/perm_gps/partn_ref/refinement_graphs.pyi, sage-stubs/groups/perm_gps/partn_ref/refinement_lists.pyi, sage-stubs/groups/perm_gps/partn_ref/refinement_matrices.pyi

- [ ] T335 id = "T335"
    order = 213
    prerequisites = ["T334"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/groups/perm_gps/partn_ref stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R336: T336
Paths: sage-stubs/groups/perm_gps/partn_ref/refinement_python.pyi, sage-stubs/groups/perm_gps/partn_ref/refinement_sets.pyi

- [ ] T336 id = "T336"
    order = 214
    prerequisites = ["T335"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/groups/perm_gps/partn_ref stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R337: T337
Paths: sage-stubs/groups/perm_gps/partn_ref2/refinement_generic.pyi

- [ ] T337 id = "T337"
    order = 215
    prerequisites = ["T336"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/groups/perm_gps/partn_ref2 stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R338: T338
Paths: sage-stubs/groups/semimonomial_transformations/semimonomial_transformation.pyi, sage-stubs/groups/semimonomial_transformations/semimonomial_transformation_group.pyi

- [ ] T338 id = "T338"
    order = 216
    prerequisites = ["T337"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/groups/semimonomial_transformations stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R339: T339
Paths: sage-stubs/homology/algebraic_topological_model.pyi, sage-stubs/homology/chain_complex.pyi, sage-stubs/homology/chain_complex_homspace.pyi, sage-stubs/homology/chain_complex_morphism.pyi, sage-stubs/homology/chain_homotopy.pyi, sage-stubs/homology/chains.pyi, sage-stubs/homology/free_resolution.pyi

- [ ] T339 id = "T339"
    order = 217
    prerequisites = ["T338"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/homology stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R340: T340
Paths: sage-stubs/homology/hochschild_complex.pyi, sage-stubs/homology/homology_morphism.pyi, sage-stubs/homology/homology_vector_space_with_basis.pyi, sage-stubs/homology/koszul_complex.pyi

- [ ] T340 id = "T340"
    order = 218
    prerequisites = ["T339"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/homology stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R341: T341
Paths: sage-stubs/interacts/algebra.pyi, sage-stubs/interacts/calculus.pyi, sage-stubs/interacts/fractals.pyi, sage-stubs/interacts/geometry.pyi, sage-stubs/interacts/library_cython.pyi, sage-stubs/interacts/statistics.pyi

- [ ] T341 id = "T341"
    order = 219
    prerequisites = ["T340"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/interacts stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R342: T342
Paths: sage-stubs/interfaces/axiom.pyi, sage-stubs/interfaces/ecm.pyi, sage-stubs/interfaces/four_ti_2.pyi, sage-stubs/interfaces/fricas.pyi, sage-stubs/interfaces/fricas_translator.pyi, sage-stubs/interfaces/frobby.pyi, sage-stubs/interfaces/gap.pyi, sage-stubs/interfaces/gap3.pyi

- [ ] T342 id = "T342"
    order = 220
    prerequisites = ["T341"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/interfaces stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R343: T343
Paths: sage-stubs/interfaces/gap_workspace.pyi, sage-stubs/interfaces/genus2reduction.pyi, sage-stubs/interfaces/gfan.pyi, sage-stubs/interfaces/giac.pyi, sage-stubs/interfaces/gnuplot.pyi, sage-stubs/interfaces/jmoldata.pyi, sage-stubs/interfaces/kash.pyi

- [ ] T343 id = "T343"
    order = 221
    prerequisites = ["T342"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/interfaces stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R344: T344
Paths: sage-stubs/interfaces/kenzo.pyi, sage-stubs/interfaces/khoca.pyi, sage-stubs/interfaces/latte.pyi, sage-stubs/interfaces/lie.pyi, sage-stubs/interfaces/lisp.pyi, sage-stubs/interfaces/macaulay2.pyi, sage-stubs/interfaces/magma.pyi, sage-stubs/interfaces/magma_free.pyi

- [ ] T344 id = "T344"
    order = 222
    prerequisites = ["T343"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/interfaces stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R345: T345
Paths: sage-stubs/interfaces/maple.pyi, sage-stubs/interfaces/mathematica.pyi, sage-stubs/interfaces/mathics.pyi, sage-stubs/interfaces/matlab.pyi, sage-stubs/interfaces/maxima.pyi, sage-stubs/interfaces/maxima_abstract.pyi, sage-stubs/interfaces/maxima_lib.pyi, sage-stubs/interfaces/mupad.pyi

- [ ] T345 id = "T345"
    order = 223
    prerequisites = ["T344"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/interfaces stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R346: T346
Paths: sage-stubs/interfaces/mwrank.pyi, sage-stubs/interfaces/octave.pyi, sage-stubs/interfaces/phc.pyi, sage-stubs/interfaces/polymake.pyi, sage-stubs/interfaces/povray.pyi, sage-stubs/interfaces/process.pyi, sage-stubs/interfaces/psage.pyi, sage-stubs/interfaces/qepcad.pyi

- [ ] T346 id = "T346"
    order = 224
    prerequisites = ["T345"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/interfaces stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R347: T347
Paths: sage-stubs/interfaces/quit.pyi, sage-stubs/interfaces/r.pyi, sage-stubs/interfaces/read_data.pyi, sage-stubs/interfaces/regina.pyi, sage-stubs/interfaces/rubik.pyi, sage-stubs/interfaces/sage0.pyi, sage-stubs/interfaces/sagespawn.pyi, sage-stubs/interfaces/scilab.pyi

- [ ] T347 id = "T347"
    order = 225
    prerequisites = ["T346"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/interfaces stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R348: T348
Paths: sage-stubs/interfaces/singular.pyi, sage-stubs/interfaces/sympy.pyi, sage-stubs/interfaces/sympy_wrapper.pyi, sage-stubs/interfaces/tachyon.pyi, sage-stubs/interfaces/tides.pyi

- [ ] T348 id = "T348"
    order = 226
    prerequisites = ["T347"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/interfaces stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R349: T349
Paths: sage-stubs/knots/free_knotinfo_monoid.pyi, sage-stubs/knots/knot.pyi, sage-stubs/knots/knotinfo.pyi, sage-stubs/knots/link.pyi

- [ ] T349 id = "T349"
    order = 227
    prerequisites = ["T348"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/knots stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R350: T350
Paths: sage-stubs/lfunctions/dokchitser.pyi, sage-stubs/lfunctions/sympow.pyi

- [ ] T350 id = "T350"
    order = 228
    prerequisites = ["T349"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/lfunctions stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R351: T351
Paths: sage-stubs/libs/braiding.pyi, sage-stubs/libs/ecl.pyi, sage-stubs/libs/homfly.pyi, sage-stubs/libs/libecm.pyi, sage-stubs/libs/meataxe.pyi, sage-stubs/libs/sirocco.pyi

- [ ] T351 id = "T351"
    order = 229
    prerequisites = ["T350"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R352: T352
Paths: sage-stubs/libs/arb/arith.pyi

- [ ] T352 id = "T352"
    order = 230
    prerequisites = ["T351"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/arb stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R353: T353
Paths: sage-stubs/libs/coxeter3/coxeter.pyi, sage-stubs/libs/coxeter3/coxeter_group.pyi

- [ ] T353 id = "T353"
    order = 231
    prerequisites = ["T352"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/coxeter3 stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R354: T354
Paths: sage-stubs/libs/eclib/constructor.pyi, sage-stubs/libs/eclib/homspace.pyi, sage-stubs/libs/eclib/interface.pyi, sage-stubs/libs/eclib/mat.pyi, sage-stubs/libs/eclib/mwrank.pyi, sage-stubs/libs/eclib/newforms.pyi

- [ ] T354 id = "T354"
    order = 232
    prerequisites = ["T353"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/eclib stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R355: T355
Paths: sage-stubs/libs/flint/arith.pyi, sage-stubs/libs/flint/arith_sage.pyi, sage-stubs/libs/flint/flint_sage.pyi, sage-stubs/libs/flint/fmpq_poly_sage.pyi, sage-stubs/libs/flint/fmpz_factor_sage.pyi, sage-stubs/libs/flint/fmpz_poly.pyi, sage-stubs/libs/flint/fmpz_poly_sage.pyi, sage-stubs/libs/flint/qsieve.pyi

- [ ] T355 id = "T355"
    order = 233
    prerequisites = ["T354"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/flint stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R356: T356
Paths: sage-stubs/libs/flint/qsieve_sage.pyi, sage-stubs/libs/flint/ulong_extras.pyi, sage-stubs/libs/flint/ulong_extras_sage.pyi

- [ ] T356 id = "T356"
    order = 234
    prerequisites = ["T355"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/flint stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R357: T357
Paths: sage-stubs/libs/gap/all_documented_functions.pyi, sage-stubs/libs/gap/assigned_names.pyi, sage-stubs/libs/gap/context_managers.pyi, sage-stubs/libs/gap/gap_functions.pyi, sage-stubs/libs/gap/gap_globals.pyi, sage-stubs/libs/gap/libgap.pyi, sage-stubs/libs/gap/operations.pyi, sage-stubs/libs/gap/saved_workspace.pyi

- [ ] T357 id = "T357"
    order = 235
    prerequisites = ["T356"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/gap stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R358: T358
Paths: sage-stubs/libs/gap/util.pyi

- [ ] T358 id = "T358"
    order = 236
    prerequisites = ["T357"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/gap stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R359: T359
Paths: sage-stubs/libs/giac/giac.pyi

- [ ] T359 id = "T359"
    order = 237
    prerequisites = ["T358"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/giac stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R360: T360
Paths: sage-stubs/libs/gmp/pylong.pyi

- [ ] T360 id = "T360"
    order = 238
    prerequisites = ["T359"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/gmp stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R361: T361
Paths: sage-stubs/libs/gsl/array.pyi

- [ ] T361 id = "T361"
    order = 239
    prerequisites = ["T360"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/gsl stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R362: T362
Paths: sage-stubs/libs/lcalc/lcalc_Lfunction.pyi

- [ ] T362 id = "T362"
    order = 240
    prerequisites = ["T361"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/lcalc stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R363: T363
Paths: sage-stubs/libs/linbox/linbox_flint_interface.pyi

- [ ] T363 id = "T363"
    order = 241
    prerequisites = ["T362"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/linbox stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R364: T364
Paths: sage-stubs/libs/lrcalc/lrcalc.pyi

- [ ] T364 id = "T364"
    order = 242
    prerequisites = ["T363"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/lrcalc stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R365: T365
Paths: sage-stubs/libs/mpmath/utils.pyi

- [ ] T365 id = "T365"
    order = 243
    prerequisites = ["T364"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/mpmath stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R366: T366
Paths: sage-stubs/libs/ntl/convert.pyi, sage-stubs/libs/ntl/error.pyi, sage-stubs/libs/ntl/ntl_GF2.pyi, sage-stubs/libs/ntl/ntl_GF2E.pyi, sage-stubs/libs/ntl/ntl_GF2EContext.pyi, sage-stubs/libs/ntl/ntl_GF2EX.pyi, sage-stubs/libs/ntl/ntl_GF2X.pyi, sage-stubs/libs/ntl/ntl_ZZ.pyi

- [ ] T366 id = "T366"
    order = 244
    prerequisites = ["T365"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/ntl stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R367: T367
Paths: sage-stubs/libs/ntl/ntl_ZZX.pyi, sage-stubs/libs/ntl/ntl_ZZ_p.pyi, sage-stubs/libs/ntl/ntl_ZZ_pContext.pyi, sage-stubs/libs/ntl/ntl_ZZ_pE.pyi, sage-stubs/libs/ntl/ntl_ZZ_pEContext.pyi, sage-stubs/libs/ntl/ntl_ZZ_pEX.pyi, sage-stubs/libs/ntl/ntl_ZZ_pX.pyi, sage-stubs/libs/ntl/ntl_lzz_p.pyi

- [ ] T367 id = "T367"
    order = 245
    prerequisites = ["T366"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/ntl stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R368: T368
Paths: sage-stubs/libs/ntl/ntl_lzz_pContext.pyi, sage-stubs/libs/ntl/ntl_lzz_pX.pyi, sage-stubs/libs/ntl/ntl_mat_GF2.pyi, sage-stubs/libs/ntl/ntl_mat_GF2E.pyi, sage-stubs/libs/ntl/ntl_mat_ZZ.pyi

- [ ] T368 id = "T368"
    order = 246
    prerequisites = ["T367"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/ntl stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R369: T369
Paths: sage-stubs/libs/pari/convert_flint.pyi, sage-stubs/libs/pari/convert_gmp.pyi, sage-stubs/libs/pari/convert_sage.pyi, sage-stubs/libs/pari/convert_sage_complex_double.pyi, sage-stubs/libs/pari/convert_sage_matrix.pyi, sage-stubs/libs/pari/convert_sage_real_double.pyi, sage-stubs/libs/pari/convert_sage_real_mpfr.pyi, sage-stubs/libs/pari/misc.pyi

- [ ] T369 id = "T369"
    order = 247
    prerequisites = ["T368"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/pari stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R370: T370
Paths: sage-stubs/libs/singular/function.pyi, sage-stubs/libs/singular/function_factory.pyi, sage-stubs/libs/singular/groebner_strategy.pyi, sage-stubs/libs/singular/option.pyi, sage-stubs/libs/singular/polynomial.pyi, sage-stubs/libs/singular/ring.pyi, sage-stubs/libs/singular/singular.pyi, sage-stubs/libs/singular/standard_options.pyi

- [ ] T370 id = "T370"
    order = 248
    prerequisites = ["T369"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/singular stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R371: T371
Paths: sage-stubs/libs/symmetrica/symmetrica.pyi

- [ ] T371 id = "T371"
    order = 249
    prerequisites = ["T370"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/libs/symmetrica stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R372: T372
Paths: sage-stubs/logic/boolformula.pyi, sage-stubs/logic/logic.pyi, sage-stubs/logic/logicparser.pyi

- [ ] T372 id = "T372"
    order = 250
    prerequisites = ["T371"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/logic stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R373: T373
Paths: sage-stubs/manifolds/catalog.pyi, sage-stubs/manifolds/chart.pyi, sage-stubs/manifolds/chart_func.pyi, sage-stubs/manifolds/continuous_map.pyi, sage-stubs/manifolds/continuous_map_image.pyi, sage-stubs/manifolds/family.pyi, sage-stubs/manifolds/local_frame.pyi

- [ ] T373 id = "T373"
    order = 251
    prerequisites = ["T372"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/manifolds stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R374: T374
Paths: sage-stubs/manifolds/manifold.pyi, sage-stubs/manifolds/manifold_homset.pyi, sage-stubs/manifolds/operators.pyi, sage-stubs/manifolds/point.pyi, sage-stubs/manifolds/scalarfield.pyi, sage-stubs/manifolds/scalarfield_algebra.pyi, sage-stubs/manifolds/section.pyi, sage-stubs/manifolds/section_module.pyi

- [ ] T374 id = "T374"
    order = 252
    prerequisites = ["T373"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/manifolds stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R375: T375
Paths: sage-stubs/manifolds/subset.pyi, sage-stubs/manifolds/topological_submanifold.pyi, sage-stubs/manifolds/trivialization.pyi, sage-stubs/manifolds/utilities.pyi, sage-stubs/manifolds/vector_bundle_fiber.pyi, sage-stubs/manifolds/vector_bundle_fiber_element.pyi

- [ ] T375 id = "T375"
    order = 253
    prerequisites = ["T374"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/manifolds stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R376: T376
Paths: sage-stubs/manifolds/differentiable/affine_connection.pyi, sage-stubs/manifolds/differentiable/automorphismfield.pyi, sage-stubs/manifolds/differentiable/automorphismfield_group.pyi, sage-stubs/manifolds/differentiable/bundle_connection.pyi, sage-stubs/manifolds/differentiable/characteristic_cohomology_class.pyi, sage-stubs/manifolds/differentiable/chart.pyi, sage-stubs/manifolds/differentiable/curve.pyi, sage-stubs/manifolds/differentiable/de_rham_cohomology.pyi

- [ ] T376 id = "T376"
    order = 254
    prerequisites = ["T375"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/manifolds/differentiable stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R377: T377
Paths: sage-stubs/manifolds/differentiable/degenerate.pyi, sage-stubs/manifolds/differentiable/degenerate_submanifold.pyi, sage-stubs/manifolds/differentiable/diff_form.pyi, sage-stubs/manifolds/differentiable/diff_form_module.pyi, sage-stubs/manifolds/differentiable/diff_map.pyi, sage-stubs/manifolds/differentiable/differentiable_submanifold.pyi, sage-stubs/manifolds/differentiable/integrated_curve.pyi, sage-stubs/manifolds/differentiable/levi_civita_connection.pyi

- [ ] T377 id = "T377"
    order = 255
    prerequisites = ["T376"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/manifolds/differentiable stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R378: T378
Paths: sage-stubs/manifolds/differentiable/manifold.pyi, sage-stubs/manifolds/differentiable/manifold_homset.pyi, sage-stubs/manifolds/differentiable/metric.pyi, sage-stubs/manifolds/differentiable/mixed_form.pyi, sage-stubs/manifolds/differentiable/mixed_form_algebra.pyi, sage-stubs/manifolds/differentiable/multivector_module.pyi, sage-stubs/manifolds/differentiable/multivectorfield.pyi, sage-stubs/manifolds/differentiable/poisson_tensor.pyi

- [ ] T378 id = "T378"
    order = 256
    prerequisites = ["T377"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/manifolds/differentiable stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R379: T379
Paths: sage-stubs/manifolds/differentiable/pseudo_riemannian.pyi, sage-stubs/manifolds/differentiable/pseudo_riemannian_submanifold.pyi, sage-stubs/manifolds/differentiable/scalarfield.pyi, sage-stubs/manifolds/differentiable/scalarfield_algebra.pyi, sage-stubs/manifolds/differentiable/symplectic_form.pyi, sage-stubs/manifolds/differentiable/tangent_space.pyi, sage-stubs/manifolds/differentiable/tangent_vector.pyi, sage-stubs/manifolds/differentiable/tensorfield.pyi

- [ ] T379 id = "T379"
    order = 257
    prerequisites = ["T378"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/manifolds/differentiable stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R380: T380
Paths: sage-stubs/manifolds/differentiable/tensorfield_module.pyi, sage-stubs/manifolds/differentiable/tensorfield_paral.pyi, sage-stubs/manifolds/differentiable/vector_bundle.pyi, sage-stubs/manifolds/differentiable/vectorfield.pyi, sage-stubs/manifolds/differentiable/vectorfield_module.pyi, sage-stubs/manifolds/differentiable/vectorframe.pyi

- [ ] T380 id = "T380"
    order = 258
    prerequisites = ["T379"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/manifolds/differentiable stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R381: T381
Paths: sage-stubs/manifolds/differentiable/examples/euclidean.pyi, sage-stubs/manifolds/differentiable/examples/real_line.pyi, sage-stubs/manifolds/differentiable/examples/sphere.pyi, sage-stubs/manifolds/differentiable/examples/symplectic_space.pyi

- [ ] T381 id = "T381"
    order = 259
    prerequisites = ["T380"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/manifolds/differentiable/examples stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R382: T382
Paths: sage-stubs/manifolds/subsets/closure.pyi

- [ ] T382 id = "T382"
    order = 260
    prerequisites = ["T381"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/manifolds/subsets stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R386: T386
Paths: sage-stubs/misc/banner.pyi, sage-stubs/misc/benchmark.pyi, sage-stubs/misc/bindable_class.pyi, sage-stubs/misc/c3_controlled.pyi, sage-stubs/misc/cachefunc.pyi

- [ ] T386 id = "T386"
    order = 261
    prerequisites = ["T382"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/misc stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R387: T387
Paths: sage-stubs/misc/classgraph.pyi, sage-stubs/misc/compat.pyi, sage-stubs/misc/converting_dict.pyi, sage-stubs/misc/copying.pyi, sage-stubs/misc/decorators.pyi, sage-stubs/misc/dev_tools.pyi, sage-stubs/misc/edit_module.pyi

- [ ] T387 id = "T387"
    order = 262
    prerequisites = ["T386"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/misc stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R388: T388
Paths: sage-stubs/misc/explain_pickle.pyi, sage-stubs/misc/fast_methods.pyi, sage-stubs/misc/flatten.pyi, sage-stubs/misc/functional.pyi, sage-stubs/misc/gperftools.pyi

- [ ] T388 id = "T388"
    order = 263
    prerequisites = ["T387"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/misc stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R389: T389
Paths: sage-stubs/misc/inline_fortran.pyi, sage-stubs/misc/instancedoc.pyi, sage-stubs/misc/lazy_attribute.pyi, sage-stubs/misc/lazy_list.pyi, sage-stubs/misc/lazy_string.pyi

- [ ] T389 id = "T389"
    order = 264
    prerequisites = ["T388"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/misc stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R390: T390
Paths: sage-stubs/misc/misc.pyi, sage-stubs/misc/mrange.pyi, sage-stubs/misc/nested_class.pyi, sage-stubs/misc/package.pyi

- [ ] T390 id = "T390"
    order = 265
    prerequisites = ["T389"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/misc stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R391: T391
Paths: sage-stubs/misc/persist.pyi, sage-stubs/misc/prandom.pyi, sage-stubs/misc/proof.pyi, sage-stubs/misc/random_testing.pyi, sage-stubs/misc/randstate.pyi, sage-stubs/misc/repr.pyi

- [ ] T391 id = "T391"
    order = 266
    prerequisites = ["T390"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/misc stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R392: T392
Paths: sage-stubs/misc/sage_input.pyi, sage-stubs/misc/sage_ostools.pyi, sage-stubs/misc/sagedoc.pyi, sage-stubs/misc/sageinspect.pyi

- [ ] T392 id = "T392"
    order = 267
    prerequisites = ["T391"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/misc stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R393: T393
Paths: sage-stubs/misc/superseded.pyi

- [ ] T393 id = "T393"
    order = 268
    prerequisites = ["T392"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/misc stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R394: T394
Paths: sage-stubs/modular/buzzard.pyi, sage-stubs/modular/congroup.pyi, sage-stubs/modular/congroup_element.pyi, sage-stubs/modular/cusps_nf.pyi, sage-stubs/modular/dims.pyi, sage-stubs/modular/dirichlet.pyi, sage-stubs/modular/etaproducts.pyi, sage-stubs/modular/hypergeometric_misc.pyi

- [ ] T394 id = "T394"
    order = 269
    prerequisites = ["T393"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R395: T395
Paths: sage-stubs/modular/hypergeometric_motive.pyi, sage-stubs/modular/multiple_zeta.pyi, sage-stubs/modular/multiple_zeta_F_algebra.pyi

- [ ] T395 id = "T395"
    order = 270
    prerequisites = ["T394"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R396: T396
Paths: sage-stubs/modular/abvar/abvar_ambient_jacobian.pyi, sage-stubs/modular/abvar/abvar_newform.pyi, sage-stubs/modular/abvar/constructor.pyi, sage-stubs/modular/abvar/cuspidal_subgroup.pyi, sage-stubs/modular/abvar/finite_subgroup.pyi, sage-stubs/modular/abvar/homology.pyi, sage-stubs/modular/abvar/homspace.pyi

- [ ] T396 id = "T396"
    order = 271
    prerequisites = ["T395"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/abvar stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R397: T397
Paths: sage-stubs/modular/abvar/lseries.pyi, sage-stubs/modular/abvar/morphism.pyi, sage-stubs/modular/abvar/torsion_point.pyi, sage-stubs/modular/abvar/torsion_subgroup.pyi

- [ ] T397 id = "T397"
    order = 272
    prerequisites = ["T396"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/abvar stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R398: T398
Paths: sage-stubs/modular/arithgroup/arithgroup_perm.pyi, sage-stubs/modular/arithgroup/congroup.pyi, sage-stubs/modular/arithgroup/congroup_gamma.pyi, sage-stubs/modular/arithgroup/congroup_gammaH.pyi

- [ ] T398 id = "T398"
    order = 273
    prerequisites = ["T397"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/arithgroup stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R400: T400
Paths: sage-stubs/modular/btquotients/__init__.pyi, sage-stubs/modular/btquotients/pautomorphicform.pyi

- [ ] T400 id = "T400"
    order = 274
    prerequisites = ["T398"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/btquotients stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R401: T401
Paths: sage-stubs/modular/drinfeld_modform/congroup_gamma0.pyi, sage-stubs/modular/drinfeld_modform/element.pyi, sage-stubs/modular/drinfeld_modform/ring.pyi, sage-stubs/modular/drinfeld_modform/tutorial.pyi

- [ ] T401 id = "T401"
    order = 275
    prerequisites = ["T400"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/drinfeld_modform stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R402: T402
Paths: sage-stubs/modular/hecke/algebra.pyi, sage-stubs/modular/hecke/degenmap.pyi, sage-stubs/modular/hecke/element.pyi, sage-stubs/modular/hecke/hecke_operator.pyi, sage-stubs/modular/hecke/homspace.pyi, sage-stubs/modular/hecke/morphism.pyi

- [ ] T402 id = "T402"
    order = 276
    prerequisites = ["T401"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/hecke stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R403: T403
Paths: sage-stubs/modular/local_comp/liftings.pyi, sage-stubs/modular/local_comp/local_comp.pyi, sage-stubs/modular/local_comp/smoothchar.pyi, sage-stubs/modular/local_comp/type_space.pyi

- [ ] T403 id = "T403"
    order = 277
    prerequisites = ["T402"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/local_comp stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R404: T404
Paths: sage-stubs/modular/modform/ambient.pyi, sage-stubs/modular/modform/ambient_R.pyi, sage-stubs/modular/modform/ambient_eps.pyi, sage-stubs/modular/modform/ambient_g0.pyi, sage-stubs/modular/modform/ambient_g1.pyi, sage-stubs/modular/modform/constructor.pyi, sage-stubs/modular/modform/cuspidal_submodule.pyi, sage-stubs/modular/modform/defaults.pyi

- [ ] T404 id = "T404"
    order = 278
    prerequisites = ["T403"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/modform stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R405: T405
Paths: sage-stubs/modular/modform/eis_series_cython.pyi, sage-stubs/modular/modform/eisenstein_submodule.pyi, sage-stubs/modular/modform/half_integral.pyi, sage-stubs/modular/modform/hecke_operator_on_qexp.pyi, sage-stubs/modular/modform/j_invariant.pyi, sage-stubs/modular/modform/l_series_gross_zagier.pyi

- [ ] T405 id = "T405"
    order = 279
    prerequisites = ["T404"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/modform stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R406: T406
Paths: sage-stubs/modular/modform/l_series_gross_zagier_coeffs.pyi, sage-stubs/modular/modform/notes.pyi, sage-stubs/modular/modform/numerical.pyi, sage-stubs/modular/modform/periods.pyi, sage-stubs/modular/modform/ring.pyi, sage-stubs/modular/modform/space.pyi, sage-stubs/modular/modform/submodule.pyi, sage-stubs/modular/modform/theta.pyi

- [ ] T406 id = "T406"
    order = 280
    prerequisites = ["T405"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/modform stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R407: T407
Paths: sage-stubs/modular/modform/vm_basis.pyi, sage-stubs/modular/modform/weight1.pyi

- [ ] T407 id = "T407"
    order = 281
    prerequisites = ["T406"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/modform stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R408: T408
Paths: sage-stubs/modular/modform_hecketriangle/abstract_space.pyi, sage-stubs/modular/modform_hecketriangle/analytic_type.pyi, sage-stubs/modular/modform_hecketriangle/constructor.pyi, sage-stubs/modular/modform_hecketriangle/functors.pyi, sage-stubs/modular/modform_hecketriangle/graded_ring.pyi, sage-stubs/modular/modform_hecketriangle/graded_ring_element.pyi, sage-stubs/modular/modform_hecketriangle/hecke_triangle_group_element.pyi

- [ ] T408 id = "T408"
    order = 282
    prerequisites = ["T407"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/modform_hecketriangle stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R409: T409
Paths: sage-stubs/modular/modform_hecketriangle/hecke_triangle_groups.pyi, sage-stubs/modular/modform_hecketriangle/readme.pyi, sage-stubs/modular/modform_hecketriangle/series_constructor.pyi, sage-stubs/modular/modform_hecketriangle/space.pyi, sage-stubs/modular/modform_hecketriangle/subspace.pyi

- [ ] T409 id = "T409"
    order = 283
    prerequisites = ["T408"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/modform_hecketriangle stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R410: T410
Paths: sage-stubs/modular/modsym/ambient.pyi, sage-stubs/modular/modsym/apply.pyi, sage-stubs/modular/modsym/element.pyi, sage-stubs/modular/modsym/g1list.pyi, sage-stubs/modular/modsym/ghlist.pyi, sage-stubs/modular/modsym/hecke_operator.pyi, sage-stubs/modular/modsym/heilbronn.pyi, sage-stubs/modular/modsym/manin_symbol.pyi

- [ ] T410 id = "T410"
    order = 284
    prerequisites = ["T409"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/modsym stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R411: T411
Paths: sage-stubs/modular/modsym/manin_symbol_list.pyi, sage-stubs/modular/modsym/modular_symbols.pyi, sage-stubs/modular/modsym/p1list.pyi, sage-stubs/modular/modsym/p1list_nf.pyi, sage-stubs/modular/modsym/relation_matrix.pyi, sage-stubs/modular/modsym/relation_matrix_pyx.pyi, sage-stubs/modular/modsym/space.pyi

- [ ] T411 id = "T411"
    order = 285
    prerequisites = ["T410"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/modsym stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R412: T412
Paths: sage-stubs/modular/overconvergent/genus0.pyi, sage-stubs/modular/overconvergent/hecke_series.pyi, sage-stubs/modular/overconvergent/weightspace.pyi

- [ ] T412 id = "T412"
    order = 286
    prerequisites = ["T411"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/overconvergent stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R413: T413
Paths: sage-stubs/modular/pollack_stevens/dist.pyi, sage-stubs/modular/pollack_stevens/distributions.pyi, sage-stubs/modular/pollack_stevens/fund_domain.pyi, sage-stubs/modular/pollack_stevens/manin_map.pyi, sage-stubs/modular/pollack_stevens/modsym.pyi, sage-stubs/modular/pollack_stevens/padic_lseries.pyi, sage-stubs/modular/pollack_stevens/sigma0.pyi, sage-stubs/modular/pollack_stevens/space.pyi

- [ ] T413 id = "T413"
    order = 287
    prerequisites = ["T412"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/pollack_stevens stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R414: T414
Paths: sage-stubs/modular/quasimodform/element.pyi, sage-stubs/modular/quasimodform/ring.pyi

- [ ] T414 id = "T414"
    order = 288
    prerequisites = ["T413"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/quasimodform stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R415: T415
Paths: sage-stubs/modular/quatalg/brandt.pyi

- [ ] T415 id = "T415"
    order = 289
    prerequisites = ["T414"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/quatalg stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R416: T416
Paths: sage-stubs/modular/ssmod/ssmod.pyi

- [ ] T416 id = "T416"
    order = 290
    prerequisites = ["T415"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/modular/ssmod stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R417: T417
Paths: sage-stubs/monoids/automatic_semigroup.pyi, sage-stubs/monoids/free_abelian_monoid.pyi, sage-stubs/monoids/free_abelian_monoid_element.pyi, sage-stubs/monoids/free_monoid.pyi, sage-stubs/monoids/free_monoid_element.pyi, sage-stubs/monoids/hecke_monoid.pyi, sage-stubs/monoids/indexed_free_monoid.pyi, sage-stubs/monoids/string_monoid.pyi

- [ ] T417 id = "T417"
    order = 291
    prerequisites = ["T416"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/monoids stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R418: T418
Paths: sage-stubs/monoids/string_monoid_element.pyi, sage-stubs/monoids/string_ops.pyi, sage-stubs/monoids/trace_monoid.pyi

- [ ] T418 id = "T418"
    order = 292
    prerequisites = ["T417"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/monoids stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R419: T419
Paths: sage-stubs/numerical/gauss_legendre.pyi, sage-stubs/numerical/interactive_simplex_method.pyi, sage-stubs/numerical/knapsack.pyi, sage-stubs/numerical/linear_functions.pyi, sage-stubs/numerical/linear_tensor.pyi, sage-stubs/numerical/linear_tensor_constraints.pyi, sage-stubs/numerical/linear_tensor_element.pyi

- [ ] T419 id = "T419"
    order = 293
    prerequisites = ["T418"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/numerical stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R420: T420
Paths: sage-stubs/numerical/optimize.pyi, sage-stubs/numerical/sdp.pyi

- [ ] T420 id = "T420"
    order = 294
    prerequisites = ["T419"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/numerical stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R421: T421
Paths: sage-stubs/numerical/backends/cvxopt_backend.pyi, sage-stubs/numerical/backends/cvxopt_sdp_backend.pyi, sage-stubs/numerical/backends/cvxpy_backend.pyi, sage-stubs/numerical/backends/generic_backend.pyi, sage-stubs/numerical/backends/generic_sdp_backend.pyi, sage-stubs/numerical/backends/glpk_backend.pyi, sage-stubs/numerical/backends/glpk_exact_backend.pyi, sage-stubs/numerical/backends/glpk_graph_backend.pyi

- [ ] T421 id = "T421"
    order = 295
    prerequisites = ["T420"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/numerical/backends stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R422: T422
Paths: sage-stubs/numerical/backends/highs_backend.pyi, sage-stubs/numerical/backends/interactivelp_backend.pyi, sage-stubs/numerical/backends/logging_backend.pyi, sage-stubs/numerical/backends/matrix_sdp_backend.pyi, sage-stubs/numerical/backends/ppl_backend.pyi, sage-stubs/numerical/backends/scip_backend.pyi

- [ ] T422 id = "T422"
    order = 296
    prerequisites = ["T421"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/numerical/backends stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R423: T423
Paths: sage-stubs/parallel/decorate.pyi, sage-stubs/parallel/map_reduce.pyi, sage-stubs/parallel/multiprocessing_sage.pyi, sage-stubs/parallel/ncpus.pyi, sage-stubs/parallel/parallelism.pyi, sage-stubs/parallel/reference.pyi, sage-stubs/parallel/use_fork.pyi

- [ ] T423 id = "T423"
    order = 297
    prerequisites = ["T422"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/parallel stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R431: T431
Paths: sage-stubs/probability/probability_distribution.pyi, sage-stubs/probability/random_variable.pyi

- [ ] T431 id = "T431"
    order = 298
    prerequisites = ["T423"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/probability stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R432: T432
Paths: sage-stubs/quadratic_forms/binary_qf.pyi, sage-stubs/quadratic_forms/bqf_class_group.pyi, sage-stubs/quadratic_forms/constructions.pyi, sage-stubs/quadratic_forms/count_local_2.pyi, sage-stubs/quadratic_forms/extras.pyi, sage-stubs/quadratic_forms/qfsolve.pyi, sage-stubs/quadratic_forms/quadratic_form__automorphisms.pyi, sage-stubs/quadratic_forms/quadratic_form__count_local_2.pyi

- [ ] T432 id = "T432"
    order = 299
    prerequisites = ["T431"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/quadratic_forms stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R433: T433
Paths: sage-stubs/quadratic_forms/quadratic_form__equivalence_testing.pyi, sage-stubs/quadratic_forms/quadratic_form__evaluate.pyi, sage-stubs/quadratic_forms/quadratic_form__genus.pyi, sage-stubs/quadratic_forms/quadratic_form__local_density_congruence.pyi, sage-stubs/quadratic_forms/quadratic_form__local_density_interfaces.pyi, sage-stubs/quadratic_forms/quadratic_form__local_field_invariants.pyi, sage-stubs/quadratic_forms/quadratic_form__local_normal_form.pyi, sage-stubs/quadratic_forms/quadratic_form__local_representation_conditions.pyi

- [ ] T433 id = "T433"
    order = 300
    prerequisites = ["T432"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/quadratic_forms stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R434: T434
Paths: sage-stubs/quadratic_forms/quadratic_form__mass.pyi, sage-stubs/quadratic_forms/quadratic_form__mass__Conway_Sloane_masses.pyi, sage-stubs/quadratic_forms/quadratic_form__mass__Siegel_densities.pyi, sage-stubs/quadratic_forms/quadratic_form__reduction_theory.pyi, sage-stubs/quadratic_forms/quadratic_form__siegel_product.pyi, sage-stubs/quadratic_forms/quadratic_form__split_local_covering.pyi, sage-stubs/quadratic_forms/quadratic_form__ternary_Tornaria.pyi, sage-stubs/quadratic_forms/quadratic_form__theta.pyi

- [ ] T434 id = "T434"
    order = 301
    prerequisites = ["T433"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/quadratic_forms stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R435: T435
Paths: sage-stubs/quadratic_forms/quadratic_form__variable_substitutions.pyi, sage-stubs/quadratic_forms/random_quadraticform.pyi, sage-stubs/quadratic_forms/special_values.pyi, sage-stubs/quadratic_forms/ternary.pyi, sage-stubs/quadratic_forms/ternary_qf.pyi

- [ ] T435 id = "T435"
    order = 302
    prerequisites = ["T434"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/quadratic_forms stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R436: T436
Paths: sage-stubs/quadratic_forms/genera/normal_form.pyi, sage-stubs/quadratic_forms/genera/spinor_genus.pyi

- [ ] T436 id = "T436"
    order = 303
    prerequisites = ["T435"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/quadratic_forms/genera stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R437: T437
Paths: sage-stubs/quivers/algebra.pyi, sage-stubs/quivers/algebra_elements.pyi, sage-stubs/quivers/ar_quiver.pyi, sage-stubs/quivers/homspace.pyi, sage-stubs/quivers/morphism.pyi, sage-stubs/quivers/paths.pyi, sage-stubs/quivers/representation.pyi

- [ ] T437 id = "T437"
    order = 304
    prerequisites = ["T436"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/quivers stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R438: T438
Paths: sage-stubs/repl/attach.pyi, sage-stubs/repl/configuration.pyi, sage-stubs/repl/image.pyi, sage-stubs/repl/inputhook.pyi, sage-stubs/repl/interface_magic.pyi, sage-stubs/repl/interpreter.pyi, sage-stubs/repl/ipython_extension.pyi, sage-stubs/repl/ipython_tests.pyi

- [ ] T438 id = "T438"
    order = 305
    prerequisites = ["T437"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/repl stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R439: T439
Paths: sage-stubs/repl/load.pyi, sage-stubs/repl/preparse.pyi, sage-stubs/repl/prompts.pyi, sage-stubs/repl/user_globals.pyi

- [ ] T439 id = "T439"
    order = 306
    prerequisites = ["T438"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/repl stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R440: T440
Paths: sage-stubs/repl/display/fancy_repr.pyi, sage-stubs/repl/display/formatter.pyi, sage-stubs/repl/display/jsmol_iframe.pyi, sage-stubs/repl/display/pretty_print.pyi, sage-stubs/repl/display/util.pyi

- [ ] T440 id = "T440"
    order = 307
    prerequisites = ["T439"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/repl/display stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R441: T441
Paths: sage-stubs/repl/ipython_kernel/__main__.pyi, sage-stubs/repl/ipython_kernel/all_jupyter.pyi, sage-stubs/repl/ipython_kernel/install.pyi, sage-stubs/repl/ipython_kernel/interact.pyi, sage-stubs/repl/ipython_kernel/kernel.pyi, sage-stubs/repl/ipython_kernel/widgets.pyi, sage-stubs/repl/ipython_kernel/widgets_sagenb.pyi

- [ ] T441 id = "T441"
    order = 308
    prerequisites = ["T440"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/repl/ipython_kernel stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R442: T442
Paths: sage-stubs/repl/rich_output/backend_base.pyi, sage-stubs/repl/rich_output/backend_doctest.pyi, sage-stubs/repl/rich_output/backend_emacs.pyi, sage-stubs/repl/rich_output/backend_ipython.pyi, sage-stubs/repl/rich_output/buffer.pyi, sage-stubs/repl/rich_output/display_manager.pyi, sage-stubs/repl/rich_output/output_basic.pyi, sage-stubs/repl/rich_output/output_browser.pyi

- [ ] T442 id = "T442"
    order = 309
    prerequisites = ["T441"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/repl/rich_output stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R443: T443
Paths: sage-stubs/repl/rich_output/output_catalog.pyi, sage-stubs/repl/rich_output/output_graphics.pyi, sage-stubs/repl/rich_output/output_graphics3d.pyi, sage-stubs/repl/rich_output/output_video.pyi, sage-stubs/repl/rich_output/preferences.pyi, sage-stubs/repl/rich_output/pretty_print.pyi

- [ ] T443 id = "T443"
    order = 310
    prerequisites = ["T442"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/repl/rich_output stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R445: T445
Paths: sage-stubs/sat/boolean_polynomials.pyi

- [ ] T445 id = "T445"
    order = 311
    prerequisites = ["T443"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/sat stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R446: T446
Paths: sage-stubs/sat/converters/anf2cnf.pyi, sage-stubs/sat/converters/polybori.pyi

- [ ] T446 id = "T446"
    order = 312
    prerequisites = ["T445"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/sat/converters stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R447: T447
Paths: sage-stubs/sat/solvers/cryptominisat.pyi, sage-stubs/sat/solvers/dimacs.pyi, sage-stubs/sat/solvers/picosat.pyi, sage-stubs/sat/solvers/sat_lp.pyi, sage-stubs/sat/solvers/satsolver.pyi

- [ ] T447 id = "T447"
    order = 313
    prerequisites = ["T446"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/sat/solvers stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R448: T448
Paths: sage-stubs/schemes/overview.pyi

- [ ] T448 id = "T448"
    order = 314
    prerequisites = ["T447"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R449: T449
Paths: sage-stubs/schemes/affine/affine_homset.pyi, sage-stubs/schemes/affine/affine_point.pyi, sage-stubs/schemes/affine/affine_rational_point.pyi, sage-stubs/schemes/affine/affine_subscheme.pyi

- [ ] T449 id = "T449"
    order = 315
    prerequisites = ["T448"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/affine stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R450: T450
Paths: sage-stubs/schemes/berkovich/berkovich_cp_element.pyi, sage-stubs/schemes/berkovich/berkovich_space.pyi

- [ ] T450 id = "T450"
    order = 316
    prerequisites = ["T449"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/berkovich stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R451: T451
Paths: sage-stubs/schemes/curves/affine_curve.pyi, sage-stubs/schemes/curves/closed_point.pyi, sage-stubs/schemes/curves/constructor.pyi, sage-stubs/schemes/curves/plane_curve_arrangement.pyi, sage-stubs/schemes/curves/point.pyi, sage-stubs/schemes/curves/weighted_projective_curve.pyi, sage-stubs/schemes/curves/zariski_vankampen.pyi

- [ ] T451 id = "T451"
    order = 317
    prerequisites = ["T450"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/curves stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R452: T452
Paths: sage-stubs/schemes/cyclic_covers/charpoly_frobenius.pyi, sage-stubs/schemes/cyclic_covers/constructor.pyi, sage-stubs/schemes/cyclic_covers/cycliccover_finite_field.pyi, sage-stubs/schemes/cyclic_covers/cycliccover_generic.pyi

- [ ] T452 id = "T452"
    order = 318
    prerequisites = ["T451"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/cyclic_covers stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R453: T453
Paths: sage-stubs/schemes/elliptic_curves/BSD.pyi, sage-stubs/schemes/elliptic_curves/Qcurves.pyi, sage-stubs/schemes/elliptic_curves/addition_formulas_ring.pyi, sage-stubs/schemes/elliptic_curves/cardinality.pyi, sage-stubs/schemes/elliptic_curves/cm.pyi, sage-stubs/schemes/elliptic_curves/constructor.pyi, sage-stubs/schemes/elliptic_curves/descent_two_isogeny.pyi, sage-stubs/schemes/elliptic_curves/ec_database.pyi

- [ ] T453 id = "T453"
    order = 319
    prerequisites = ["T452"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/elliptic_curves stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R454: T454
Paths: sage-stubs/schemes/elliptic_curves/ell_egros.pyi, sage-stubs/schemes/elliptic_curves/ell_field.pyi, sage-stubs/schemes/elliptic_curves/ell_finite_field.pyi, sage-stubs/schemes/elliptic_curves/ell_generic.pyi, sage-stubs/schemes/elliptic_curves/ell_modular_symbols.pyi, sage-stubs/schemes/elliptic_curves/ell_number_field.pyi

- [ ] T454 id = "T454"
    order = 320
    prerequisites = ["T453"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/elliptic_curves stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R455: T455
Paths: sage-stubs/schemes/elliptic_curves/ell_padic_field.pyi, sage-stubs/schemes/elliptic_curves/ell_point.pyi, sage-stubs/schemes/elliptic_curves/ell_rational_field.pyi, sage-stubs/schemes/elliptic_curves/ell_tate_curve.pyi, sage-stubs/schemes/elliptic_curves/ell_torsion.pyi, sage-stubs/schemes/elliptic_curves/ell_wp.pyi, sage-stubs/schemes/elliptic_curves/gal_reps.pyi

- [ ] T455 id = "T455"
    order = 321
    prerequisites = ["T454"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/elliptic_curves stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R456: T456
Paths: sage-stubs/schemes/elliptic_curves/gal_reps_number_field.pyi, sage-stubs/schemes/elliptic_curves/gp_simon.pyi, sage-stubs/schemes/elliptic_curves/height.pyi, sage-stubs/schemes/elliptic_curves/hom_composite.pyi, sage-stubs/schemes/elliptic_curves/hom_fractional.pyi, sage-stubs/schemes/elliptic_curves/hom_frobenius.pyi

- [ ] T456 id = "T456"
    order = 322
    prerequisites = ["T455"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/elliptic_curves stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R457: T457
Paths: sage-stubs/schemes/elliptic_curves/hom_scalar.pyi, sage-stubs/schemes/elliptic_curves/hom_sum.pyi, sage-stubs/schemes/elliptic_curves/hom_velusqrt.pyi, sage-stubs/schemes/elliptic_curves/homset.pyi, sage-stubs/schemes/elliptic_curves/isogeny_class.pyi, sage-stubs/schemes/elliptic_curves/isogeny_small_degree.pyi, sage-stubs/schemes/elliptic_curves/jacobian.pyi, sage-stubs/schemes/elliptic_curves/kodaira_symbol.pyi

- [ ] T457 id = "T457"
    order = 323
    prerequisites = ["T456"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/elliptic_curves stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R458: T458
Paths: sage-stubs/schemes/elliptic_curves/kraus.pyi, sage-stubs/schemes/elliptic_curves/mod5family.pyi, sage-stubs/schemes/elliptic_curves/mod_poly.pyi, sage-stubs/schemes/elliptic_curves/mod_sym_num.pyi, sage-stubs/schemes/elliptic_curves/modular_parametrization.pyi, sage-stubs/schemes/elliptic_curves/padic_lseries.pyi, sage-stubs/schemes/elliptic_curves/padics.pyi

- [ ] T458 id = "T458"
    order = 324
    prerequisites = ["T457"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/elliptic_curves stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R459: T459
Paths: sage-stubs/schemes/elliptic_curves/period_lattice_region.pyi, sage-stubs/schemes/elliptic_curves/saturation.pyi, sage-stubs/schemes/elliptic_curves/sha_tate.pyi, sage-stubs/schemes/elliptic_curves/weierstrass_transform.pyi

- [ ] T459 id = "T459"
    order = 325
    prerequisites = ["T458"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/elliptic_curves stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R460: T460
Paths: sage-stubs/schemes/generic/ambient_space.pyi, sage-stubs/schemes/generic/divisor.pyi, sage-stubs/schemes/generic/divisor_group.pyi, sage-stubs/schemes/generic/glue.pyi, sage-stubs/schemes/generic/homset.pyi, sage-stubs/schemes/generic/hypersurface.pyi

- [ ] T460 id = "T460"
    order = 326
    prerequisites = ["T459"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/generic stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R461: T461
Paths: sage-stubs/schemes/generic/point.pyi, sage-stubs/schemes/generic/spec.pyi

- [ ] T461 id = "T461"
    order = 327
    prerequisites = ["T460"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/generic stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R462: T462
Paths: sage-stubs/schemes/hyperelliptic_curves/constructor.pyi, sage-stubs/schemes/hyperelliptic_curves/hypellfrob.pyi, sage-stubs/schemes/hyperelliptic_curves/hyperelliptic_finite_field.pyi, sage-stubs/schemes/hyperelliptic_curves/hyperelliptic_g2.pyi, sage-stubs/schemes/hyperelliptic_curves/hyperelliptic_generic.pyi, sage-stubs/schemes/hyperelliptic_curves/hyperelliptic_padic_field.pyi, sage-stubs/schemes/hyperelliptic_curves/hyperelliptic_rational_field.pyi, sage-stubs/schemes/hyperelliptic_curves/invariants.pyi

- [ ] T462 id = "T462"
    order = 328
    prerequisites = ["T461"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/hyperelliptic_curves stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R463: T463
Paths: sage-stubs/schemes/hyperelliptic_curves/jacobian_endomorphism_utils.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_g2_generic.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_g2_homset_inert.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_g2_homset_ramified.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_g2_homset_split.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_generic.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_homset_generic.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_homset_inert.pyi

- [ ] T463 id = "T463"
    order = 329
    prerequisites = ["T462"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/hyperelliptic_curves stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R464: T464
Paths: sage-stubs/schemes/hyperelliptic_curves/jacobian_homset_ramified.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_homset_split.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_morphism.pyi, sage-stubs/schemes/hyperelliptic_curves/kummer_surface.pyi, sage-stubs/schemes/hyperelliptic_curves/mestre.pyi, sage-stubs/schemes/hyperelliptic_curves/monsky_washnitzer.pyi

- [ ] T464 id = "T464"
    order = 330
    prerequisites = ["T463"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/hyperelliptic_curves stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R465: T465
Paths: sage-stubs/schemes/jacobians/abstract_jacobian.pyi

- [ ] T465 id = "T465"
    order = 331
    prerequisites = ["T464"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/jacobians stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R466: T466
Paths: sage-stubs/schemes/plane_conics/con_field.pyi, sage-stubs/schemes/plane_conics/con_finite_field.pyi, sage-stubs/schemes/plane_conics/con_number_field.pyi, sage-stubs/schemes/plane_conics/con_rational_field.pyi, sage-stubs/schemes/plane_conics/con_rational_function_field.pyi, sage-stubs/schemes/plane_conics/constructor.pyi

- [ ] T466 id = "T466"
    order = 332
    prerequisites = ["T465"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/plane_conics stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R467: T467
Paths: sage-stubs/schemes/plane_quartics/quartic_constructor.pyi, sage-stubs/schemes/plane_quartics/quartic_generic.pyi

- [ ] T467 id = "T467"
    order = 333
    prerequisites = ["T466"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/plane_quartics stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R468: T468
Paths: sage-stubs/schemes/product_projective/homset.pyi, sage-stubs/schemes/product_projective/morphism.pyi, sage-stubs/schemes/product_projective/point.pyi, sage-stubs/schemes/product_projective/rational_point.pyi, sage-stubs/schemes/product_projective/space.pyi, sage-stubs/schemes/product_projective/subscheme.pyi

- [ ] T468 id = "T468"
    order = 334
    prerequisites = ["T467"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/product_projective stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R469: T469
Paths: sage-stubs/schemes/projective/proj_bdd_height.pyi, sage-stubs/schemes/projective/projective_rational_point.pyi, sage-stubs/schemes/projective/projective_subscheme.pyi

- [ ] T469 id = "T469"
    order = 335
    prerequisites = ["T468"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/projective stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R470: T470
Paths: sage-stubs/schemes/riemann_surfaces/riemann_surface.pyi

- [ ] T470 id = "T470"
    order = 336
    prerequisites = ["T469"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/riemann_surfaces stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R471: T471
Paths: sage-stubs/schemes/toric/chow_group.pyi, sage-stubs/schemes/toric/divisor.pyi, sage-stubs/schemes/toric/divisor_class.pyi, sage-stubs/schemes/toric/fano_variety.pyi, sage-stubs/schemes/toric/homset.pyi, sage-stubs/schemes/toric/ideal.pyi, sage-stubs/schemes/toric/library.pyi, sage-stubs/schemes/toric/morphism.pyi

- [ ] T471 id = "T471"
    order = 337
    prerequisites = ["T470"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/toric stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R472: T472
Paths: sage-stubs/schemes/toric/points.pyi, sage-stubs/schemes/toric/toric_subscheme.pyi, sage-stubs/schemes/toric/variety.pyi, sage-stubs/schemes/toric/weierstrass.pyi, sage-stubs/schemes/toric/weierstrass_covering.pyi, sage-stubs/schemes/toric/weierstrass_higher.pyi

- [ ] T472 id = "T472"
    order = 338
    prerequisites = ["T471"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/toric stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R473: T473
Paths: sage-stubs/schemes/toric/sheaf/constructor.pyi, sage-stubs/schemes/toric/sheaf/klyachko.pyi

- [ ] T473 id = "T473"
    order = 339
    prerequisites = ["T472"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/toric/sheaf stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R474: T474
Paths: sage-stubs/schemes/weighted_projective/weighted_projective_homset.pyi, sage-stubs/schemes/weighted_projective/weighted_projective_point.pyi, sage-stubs/schemes/weighted_projective/weighted_projective_space.pyi

- [ ] T474 id = "T474"
    order = 340
    prerequisites = ["T473"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/schemes/weighted_projective stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R475: T475
Paths: sage-stubs/sets/cartesian_product.pyi, sage-stubs/sets/condition_set.pyi, sage-stubs/sets/disjoint_union_enumerated_sets.pyi, sage-stubs/sets/family.pyi, sage-stubs/sets/finite_enumerated_set.pyi, sage-stubs/sets/finite_set.pyi

- [ ] T475 id = "T475"
    order = 341
    prerequisites = ["T474"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/sets stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R476: T476
Paths: sage-stubs/sets/finite_set_maps.pyi, sage-stubs/sets/image_set.pyi, sage-stubs/sets/integer_range.pyi, sage-stubs/sets/primes.pyi, sage-stubs/sets/pythonclass.pyi, sage-stubs/sets/real_set.pyi, sage-stubs/sets/set.pyi, sage-stubs/sets/set_from_iterator.pyi

- [ ] T476 id = "T476"
    order = 342
    prerequisites = ["T475"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/sets stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R477: T477
Paths: sage-stubs/sets/totally_ordered_finite_set.pyi

- [ ] T477 id = "T477"
    order = 343
    prerequisites = ["T476"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/sets stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R478: T478
Paths: sage-stubs/stats/basic_stats.pyi, sage-stubs/stats/intlist.pyi, sage-stubs/stats/r.pyi, sage-stubs/stats/time_series.pyi

- [ ] T478 id = "T478"
    order = 344
    prerequisites = ["T477"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/stats stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R479: T479
Paths: sage-stubs/stats/distributions/catalog.pyi, sage-stubs/stats/distributions/discrete_gaussian_lattice.pyi

- [ ] T479 id = "T479"
    order = 345
    prerequisites = ["T478"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/stats/distributions stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R480: T480
Paths: sage-stubs/stats/hmm/chmm.pyi, sage-stubs/stats/hmm/distributions.pyi, sage-stubs/stats/hmm/hmm.pyi, sage-stubs/stats/hmm/util.pyi

- [ ] T480 id = "T480"
    order = 346
    prerequisites = ["T479"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/stats/hmm stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R481: T481
Paths: sage-stubs/symbolic/assumptions.pyi, sage-stubs/symbolic/callable.pyi, sage-stubs/symbolic/comparison_impl.pyi, sage-stubs/symbolic/expression.pyi

- [ ] T481 id = "T481"
    order = 347
    prerequisites = ["T480"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/symbolic stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R482: T482
Paths: sage-stubs/symbolic/expression_conversion_sympy.pyi, sage-stubs/symbolic/expression_conversions.pyi, sage-stubs/symbolic/function.pyi, sage-stubs/symbolic/maxima_wrapper.pyi, sage-stubs/symbolic/operators.pyi

- [ ] T482 id = "T482"
    order = 348
    prerequisites = ["T481"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/symbolic stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R483: T483
Paths: sage-stubs/symbolic/random_tests.pyi, sage-stubs/symbolic/ring.pyi, sage-stubs/symbolic/subring.pyi, sage-stubs/symbolic/symengine.pyi

- [ ] T483 id = "T483"
    order = 349
    prerequisites = ["T482"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/symbolic stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R485: T485
Paths: sage-stubs/symbolic/integration/integral.pyi

- [ ] T485 id = "T485"
    order = 350
    prerequisites = ["T483"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/symbolic/integration stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R486: T486
Paths: sage-stubs/tensor/modules/alternating_contr_tensor.pyi, sage-stubs/tensor/modules/comp.pyi, sage-stubs/tensor/modules/ext_pow_free_module.pyi, sage-stubs/tensor/modules/finite_rank_free_module.pyi, sage-stubs/tensor/modules/free_module_alt_form.pyi, sage-stubs/tensor/modules/free_module_automorphism.pyi, sage-stubs/tensor/modules/free_module_basis.pyi

- [ ] T486 id = "T486"
    order = 351
    prerequisites = ["T485"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/tensor/modules stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R487: T487
Paths: sage-stubs/tensor/modules/free_module_homset.pyi, sage-stubs/tensor/modules/free_module_morphism.pyi, sage-stubs/tensor/modules/free_module_tensor.pyi, sage-stubs/tensor/modules/reflexive_module.pyi, sage-stubs/tensor/modules/tensor_free_submodule.pyi, sage-stubs/tensor/modules/tensor_with_indices.pyi

- [ ] T487 id = "T487"
    order = 352
    prerequisites = ["T486"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/tensor/modules stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R488: T488
Paths: sage-stubs/tests/article_heuberger_krenn_kropf_fsm-in-sage.pyi, sage-stubs/tests/arxiv_0812_2725.pyi, sage-stubs/tests/benchmark.pyi, sage-stubs/tests/book_schilling_zabrocki_kschur_primer.pyi, sage-stubs/tests/book_stein_ent.pyi, sage-stubs/tests/book_stein_modform.pyi, sage-stubs/tests/combinatorial_hopf_algebras.pyi, sage-stubs/tests/cython.pyi

- [ ] T488 id = "T488"
    order = 353
    prerequisites = ["T487"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/tests stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R489: T489
Paths: sage-stubs/tests/finite_poset.pyi, sage-stubs/tests/functools_partial_src.pyi, sage-stubs/tests/gosper-sum.pyi, sage-stubs/tests/lazy_imports.pyi, sage-stubs/tests/modular_group_cohomology.pyi, sage-stubs/tests/numpy.pyi, sage-stubs/tests/parigp.pyi, sage-stubs/tests/startup.pyi

- [ ] T489 id = "T489"
    order = 354
    prerequisites = ["T488"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/tests stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R490: T490
Paths: sage-stubs/tests/stl_vector.pyi, sage-stubs/tests/symbolic-series.pyi, sage-stubs/tests/sympy.pyi

- [ ] T490 id = "T490"
    order = 355
    prerequisites = ["T489"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/tests stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R491: T491
Paths: sage-stubs/tests/books/computational_mathematics_with_sagemath/calculus_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/combinat_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/domaines_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/float_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/graphique_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/graphtheory_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/integration_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/linalg_doctest.pyi

- [ ] T491 id = "T491"
    order = 356
    prerequisites = ["T490"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/computational_mathematics_with_sagemath stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R492: T492
Paths: sage-stubs/tests/books/computational_mathematics_with_sagemath/linsolve_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/lp_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/mpoly_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/nonlinear_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/numbertheory_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/polynomes_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/premierspas_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/programmation_doctest.pyi

- [ ] T492 id = "T492"
    order = 357
    prerequisites = ["T491"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/computational_mathematics_with_sagemath stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R493: T493
Paths: sage-stubs/tests/books/computational_mathematics_with_sagemath/recequadiff_doctest.pyi

- [ ] T493 id = "T493"
    order = 358
    prerequisites = ["T492"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/computational_mathematics_with_sagemath stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R494: T494
Paths: sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/calculus_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/combinat_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/domaines_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/float_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/graphique_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/graphtheory_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/integration_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/linalg_doctest.pyi

- [ ] T494 id = "T494"
    order = 359
    prerequisites = ["T493"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/computational_mathematics_with_sagemath/sol stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R495: T495
Paths: sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/linsolve_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/lp_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/mpoly_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/nonlinear_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/numbertheory_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/polynomes_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/recequadiff_doctest.pyi

- [ ] T495 id = "T495"
    order = 360
    prerequisites = ["T494"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/computational_mathematics_with_sagemath/sol stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R496: T496
Paths: sage-stubs/tests/books/judson_abstract_algebra/actions-sage-exercises.pyi, sage-stubs/tests/books/judson_abstract_algebra/actions-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/algcodes-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/boolean-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/cosets-sage-exercises.pyi, sage-stubs/tests/books/judson_abstract_algebra/cosets-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/crypt-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/cyclic-sage.pyi

- [ ] T496 id = "T496"
    order = 361
    prerequisites = ["T495"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/judson_abstract_algebra stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R497: T497
Paths: sage-stubs/tests/books/judson_abstract_algebra/domains-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/fields-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/finite-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/galois-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/groups-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/homomorph-sage-exercises.pyi, sage-stubs/tests/books/judson_abstract_algebra/homomorph-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/integers-sage.pyi

- [ ] T497 id = "T497"
    order = 362
    prerequisites = ["T496"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/judson_abstract_algebra stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R498: T498
Paths: sage-stubs/tests/books/judson_abstract_algebra/isomorph-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/normal-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/permute-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/poly-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/rings-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/sets-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/struct-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/sylow-sage.pyi

- [ ] T498 id = "T498"
    order = 363
    prerequisites = ["T497"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/judson_abstract_algebra stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R499: T499
Paths: sage-stubs/tests/books/judson_abstract_algebra/vect-sage-exercises.pyi, sage-stubs/tests/books/judson_abstract_algebra/vect-sage.pyi

- [ ] T499 id = "T499"
    order = 364
    prerequisites = ["T498"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/judson_abstract_algebra stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R500: T500
Paths: sage-stubs/tests/memcheck/run_tests.pyi, sage-stubs/tests/memcheck/run_tests_in_valgrind.pyi, sage-stubs/tests/memcheck/symbolic_expression.pyi, sage-stubs/tests/memcheck/verify_no_leak.pyi

- [ ] T500 id = "T500"
    order = 365
    prerequisites = ["T499"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/tests/memcheck stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R501: T501
Paths: sage-stubs/topology/cell_complex.pyi, sage-stubs/topology/delta_complex.pyi, sage-stubs/topology/filtered_simplicial_complex.pyi, sage-stubs/topology/moment_angle_complex.pyi, sage-stubs/topology/simplicial_complex_catalog.pyi, sage-stubs/topology/simplicial_complex_examples.pyi, sage-stubs/topology/simplicial_complex_homset.pyi

- [ ] T501 id = "T501"
    order = 366
    prerequisites = ["T500"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/topology stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R502: T502
Paths: sage-stubs/topology/simplicial_complex_morphism.pyi, sage-stubs/topology/simplicial_set_catalog.pyi, sage-stubs/topology/simplicial_set_constructions.pyi, sage-stubs/topology/simplicial_set_examples.pyi, sage-stubs/topology/simplicial_set_morphism.pyi

- [ ] T502 id = "T502"
    order = 367
    prerequisites = ["T501"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/topology stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R503: T503
Paths: sage-stubs/typeset/character_art_factory.pyi, sage-stubs/typeset/symbols.pyi, sage-stubs/typeset/unicode_characters.pyi

- [ ] T503 id = "T503"
    order = 368
    prerequisites = ["T502"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Clear existing type and lint diagnostics in the listed sage-stubs/typeset stubs."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit 42: T036
Paths: sage-stubs/cpython/atexit.pyi

- [ ] T036 id = "T036"
    order = 369
    prerequisites = ["T503"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] Remove `sage-stubs/cpython/atexit.pyi`: the pinned source has no `cpython/atexit.pyx` (removed between 10.10.beta8 and 11.0.beta5) and no stub imports it."
    acceptance = "Repair tasks: fix type errors and lint findings from pinned source. Preserve public re-exports. Use object only for an input that genuinely accepts every Python value. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic."

### Unit R900: T900
Paths: .agents/specs/001-categorical-kernel/tasks.md

- [ ] T900 id = "T900"
    order = 370
    prerequisites = ["T036"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Verify zero errors in both stub trees and all static consumer contracts. Require clean lint, guardrail and stub checks. Resolve residual failures as repair tasks before T001."
    acceptance = "Verify zero errors in both stub trees and all static consumer contracts. Require clean lint, guardrail and stub checks. Resolve residual failures as repair tasks before T001."

## Group: Object and owner graph

Group contracts: `typing_tests/category_kernel/parent_element.py`.

### Unit 8: T001
Paths: sage-stubs/structure/category_object.pyi

- [ ] T001 id = "T001"
    order = 371
    prerequisites = ["T900"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/category_object.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 9: T002, T003
Paths: sage-stubs/structure/element.pyi, sage-stubs/structure/parent.pyi

- [ ] T002 id = "T002"
    order = 372
    prerequisites = ["T001"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/element.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
- [ ] T003 id = "T003"
    order = 373
    prerequisites = ["T002"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/parent.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 10: T004
Paths: sage-stubs/structure/element_wrapper.pyi

- [ ] T004 id = "T004"
    order = 374
    prerequisites = ["T003"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/element_wrapper.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 11: T005
Paths: sage-stubs/structure/parent_gens.pyi

- [ ] T005 id = "T005"
    order = 375
    prerequisites = ["T004"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/parent_gens.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 12: T006
Paths: sage-stubs/structure/sage_object.pyi

- [ ] T006 id = "T006"
    order = 376
    prerequisites = ["T005"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/sage_object.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 13: T007
Paths: typing_tests/category_kernel/parent_element.py

- [ ] T007 id = "T007"
    order = 377
    prerequisites = ["T006"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] Group acceptance for Object and owner graph: add the cases of spec.md for `isinstance(x, Element)`, the element arithmetic rows, `ZZ(3).no_such_method`, `ZZ.no_such_method`, `x.parent().zero()`, `x + 0.5`, `P(x)`, the construction from an unsupported input type, `e.parent()` and `B.coerce_map_from(A)` to `typing_tests/category_kernel/parent_element.py`; it passes, and the full tree is clean under FR-008."
    acceptance = "1. The group's static contract file passes `just test-file` (mypy and basedpyright). It holds the cases of spec.md's relationship table and negative list that the task names, the positive cases with `assert_type`, and the negative cases as lines that must fail, marked `# type: ignore[CODE]  # pyright: ignore[RULE]`; both analyzers report an unused ignore when such a line stops failing (the convention of typeshed's `test_cases`).\n2. The complete tree and all static consumer contracts still pass under FR-008."

## Group: Category and dynamic method providers

Group contracts: `typing_tests/category_kernel/categories.py`.

### Unit 14: T008
Paths: sage-stubs/categories/basic.pyi, .agents/phases/phase-01-exempt.md

- [ ] T008 id = "T008"
    order = 378
    prerequisites = ["T007"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `sage-stubs/categories/basic.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`categories/basic.py`)"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 15: T009
Paths: sage-stubs/categories/category.pyi

- [ ] T009 id = "T009"
    order = 379
    prerequisites = ["T008"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `categories/category.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 16: T010
Paths: sage-stubs/categories/category_cy_helper.pyi, .agents/phases/phase-01-exempt.md

- [ ] T010 id = "T010"
    order = 380
    prerequisites = ["T009"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `sage-stubs/categories/category_cy_helper.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`categories/category_cy_helper.pyx`)"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 17: T011
Paths: sage-stubs/categories/category_singleton.pyi

- [ ] T011 id = "T011"
    order = 381
    prerequisites = ["T010"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `categories/category_singleton.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 18: T012
Paths: sage-stubs/categories/category_types.pyi

- [ ] T012 id = "T012"
    order = 382
    prerequisites = ["T011"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `categories/category_types.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 19: T013
Paths: sage-stubs/categories/category_with_axiom.pyi

- [ ] T013 id = "T013"
    order = 383
    prerequisites = ["T012"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `categories/category_with_axiom.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 20: T014
Paths: sage-stubs/categories/objects.pyi

- [ ] T014 id = "T014"
    order = 384
    prerequisites = ["T013"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `categories/objects.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 21: T015
Paths: sage-stubs/categories/primer.pyi, .agents/phases/phase-01-exempt.md

- [ ] T015 id = "T015"
    order = 385
    prerequisites = ["T014"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `sage-stubs/categories/primer.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`categories/primer.py`)"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 22: T016
Paths: sage-stubs/structure/dynamic_class.pyi

- [ ] T016 id = "T016"
    order = 386
    prerequisites = ["T015"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/dynamic_class.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 23: T017
Paths: sage-stubs/structure/factory.pyi

- [ ] T017 id = "T017"
    order = 387
    prerequisites = ["T016"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/factory.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 24: T018
Paths: sage-stubs/structure/unique_representation.pyi

- [ ] T018 id = "T018"
    order = 388
    prerequisites = ["T017"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/unique_representation.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 25: T019
Paths: typing_tests/category_kernel/categories.py

- [ ] T019 id = "T019"
    order = 389
    prerequisites = ["T018"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] Group acceptance for Category and dynamic method providers: add the cases of spec.md for `C.parent_class`, `C.element_class` and `dynamic_class` to `typing_tests/category_kernel/categories.py`; it passes, and the full tree is clean under FR-008."
    acceptance = "1. The group's static contract file passes `just test-file` (mypy and basedpyright). It holds the cases of spec.md's relationship table and negative list that the task names, the positive cases with `assert_type`, and the negative cases as lines that must fail, marked `# type: ignore[CODE]  # pyright: ignore[RULE]`; both analyzers report an unused ignore when such a line stops failing (the convention of typeshed's `test_cases`).\n2. The complete tree and all static consumer contracts still pass under FR-008."

## Group: Maps, homsets, functors and coercion

Group contracts: `typing_tests/category_kernel/homset.py`.

### Unit 26: T020
Paths: sage-stubs/categories/action.pyi

- [ ] T020 id = "T020"
    order = 390
    prerequisites = ["T019"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `categories/action.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 27: T021
Paths: sage-stubs/categories/coercion_methods.pyi, .agents/phases/phase-01-exempt.md

- [ ] T021 id = "T021"
    order = 391
    prerequisites = ["T020"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `sage-stubs/categories/coercion_methods.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`categories/coercion_methods.pyx`)"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 28: T022
Paths: sage-stubs/categories/covariant_functorial_construction.pyi

- [ ] T022 id = "T022"
    order = 392
    prerequisites = ["T021"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `categories/covariant_functorial_construction.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 29: T023
Paths: sage-stubs/categories/functor.pyi

- [ ] T023 id = "T023"
    order = 393
    prerequisites = ["T022"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `categories/functor.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 30: T024
Paths: sage-stubs/categories/homset.pyi

- [ ] T024 id = "T024"
    order = 394
    prerequisites = ["T023"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `categories/homset.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 31: T025
Paths: sage-stubs/categories/homsets.pyi

- [ ] T025 id = "T025"
    order = 395
    prerequisites = ["T024"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `categories/homsets.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 32: T026
Paths: sage-stubs/categories/map.pyi

- [ ] T026 id = "T026"
    order = 396
    prerequisites = ["T025"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `categories/map.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 33: T027
Paths: sage-stubs/categories/morphism.pyi

- [ ] T027 id = "T027"
    order = 397
    prerequisites = ["T026"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `categories/morphism.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 34: T028
Paths: sage-stubs/categories/poor_man_map.pyi

- [ ] T028 id = "T028"
    order = 398
    prerequisites = ["T027"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `categories/poor_man_map.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 35: T029
Paths: sage-stubs/categories/pushout.pyi

- [ ] T029 id = "T029"
    order = 399
    prerequisites = ["T028"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `categories/pushout.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 36: T030
Paths: sage-stubs/structure/coerce.pyi

- [ ] T030 id = "T030"
    order = 400
    prerequisites = ["T029"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/coerce.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 37: T031
Paths: sage-stubs/structure/coerce_actions.pyi

- [ ] T031 id = "T031"
    order = 401
    prerequisites = ["T030"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/coerce_actions.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 38: T032
Paths: sage-stubs/structure/coerce_dict.pyi

- [ ] T032 id = "T032"
    order = 402
    prerequisites = ["T031"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/coerce_dict.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 39: T033
Paths: sage-stubs/structure/coerce_exceptions.pyi

- [ ] T033 id = "T033"
    order = 403
    prerequisites = ["T032"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/coerce_exceptions.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 40: T034
Paths: sage-stubs/structure/coerce_maps.pyi

- [ ] T034 id = "T034"
    order = 404
    prerequisites = ["T033"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/coerce_maps.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 41: T035
Paths: typing_tests/category_kernel/homset.py

- [ ] T035 id = "T035"
    order = 405
    prerequisites = ["T034"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] Group acceptance for Maps, homsets, functors and coercion: add the cases of spec.md for `Hom(ZZ, ZZ)`, `f(y)`, `g * f`, `n * m`, `m * m`, `f.post_compose(g)` and the unchecked `coerce_map_from` result to `typing_tests/category_kernel/homset.py`; it passes, and the full tree is clean under FR-008."
    acceptance = "1. The group's static contract file passes `just test-file` (mypy and basedpyright). It holds the cases of spec.md's relationship table and negative list that the task names, the positive cases with `assert_type`, and the negative cases as lines that must fail, marked `# type: ignore[CODE]  # pyright: ignore[RULE]`; both analyzers report an unused ignore when such a line stops failing (the convention of typeshed's `test_cases`).\n2. The complete tree and all static consumer contracts still pass under FR-008."

## Group: Kernel decorators and Cython support

Group contracts: `typing_tests/category_kernel/decorators.py`.

### Unit 43: T037
Paths: sage-stubs/cpython/builtin_types.pyi, .agents/phases/phase-01-exempt.md

- [ ] T037 id = "T037"
    order = 406
    prerequisites = ["T035"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `sage-stubs/cpython/builtin_types.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`cpython/builtin_types.pyx`)"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 44: T038
Paths: sage-stubs/cpython/cython_metaclass.pyi, .agents/phases/phase-01-exempt.md

- [ ] T038 id = "T038"
    order = 407
    prerequisites = ["T037"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `sage-stubs/cpython/cython_metaclass.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`cpython/cython_metaclass.pyx`)"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 45: T039
Paths: sage-stubs/cpython/debug.pyi

- [ ] T039 id = "T039"
    order = 408
    prerequisites = ["T038"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `cpython/debug.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 46: T040
Paths: sage-stubs/cpython/dict_del_by_value.pyi, .agents/phases/phase-01-exempt.md

- [ ] T040 id = "T040"
    order = 409
    prerequisites = ["T039"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `sage-stubs/cpython/dict_del_by_value.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`cpython/dict_del_by_value.pyx`)"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 47: T041
Paths: sage-stubs/cpython/getattr.pyi

- [ ] T041 id = "T041"
    order = 410
    prerequisites = ["T040"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `cpython/getattr.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 48: T042
Paths: sage-stubs/cpython/string.pyi, .agents/phases/phase-01-exempt.md

- [ ] T042 id = "T042"
    order = 411
    prerequisites = ["T041"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `sage-stubs/cpython/string.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`cpython/string.pyx`)"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 49: T043
Paths: sage-stubs/cpython/type.pyi

- [ ] T043 id = "T043"
    order = 412
    prerequisites = ["T042"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `cpython/type.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 50: T044
Paths: sage-stubs/misc/abstract_method.pyi

- [ ] T044 id = "T044"
    order = 413
    prerequisites = ["T043"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `misc/abstract_method.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 51: T045
Paths: sage-stubs/misc/bindable_class.pyi

- [ ] T045 id = "T045"
    order = 414
    prerequisites = ["T044"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `misc/bindable_class.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 52: T046
Paths: sage-stubs/misc/c3.pyi

- [ ] T046 id = "T046"
    order = 415
    prerequisites = ["T045"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `misc/c3.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 53: T047
Paths: sage-stubs/misc/c3_controlled.pyi

- [ ] T047 id = "T047"
    order = 416
    prerequisites = ["T046"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `misc/c3_controlled.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 54: T048
Paths: sage-stubs/misc/cachefunc.pyi

- [ ] T048 id = "T048"
    order = 417
    prerequisites = ["T047"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `misc/cachefunc.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 55: T049
Paths: sage-stubs/misc/classcall_metaclass.pyi

- [ ] T049 id = "T049"
    order = 418
    prerequisites = ["T048"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `misc/classcall_metaclass.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 56: T050
Paths: sage-stubs/misc/decorators.pyi

- [ ] T050 id = "T050"
    order = 419
    prerequisites = ["T049"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `misc/decorators.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 57: T051
Paths: sage-stubs/misc/fast_methods.pyi

- [ ] T051 id = "T051"
    order = 420
    prerequisites = ["T050"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `misc/fast_methods.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 58: T052
Paths: sage-stubs/misc/lazy_attribute.pyi

- [ ] T052 id = "T052"
    order = 421
    prerequisites = ["T051"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `misc/lazy_attribute.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 59: T053
Paths: sage-stubs/misc/lazy_import.pyi

- [ ] T053 id = "T053"
    order = 422
    prerequisites = ["T052"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `misc/lazy_import.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 60: T054
Paths: sage-stubs/misc/lazy_import_cache.pyi, .agents/phases/phase-01-exempt.md

- [ ] T054 id = "T054"
    order = 423
    prerequisites = ["T053"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `sage-stubs/misc/lazy_import_cache.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`misc/lazy_import_cache.py`)"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 61: T055
Paths: sage-stubs/misc/method_decorator.pyi, .agents/phases/phase-01-exempt.md

- [ ] T055 id = "T055"
    order = 424
    prerequisites = ["T054"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `sage-stubs/misc/method_decorator.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`misc/method_decorator.py`)"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 62: T056
Paths: typing_tests/category_kernel/decorators.py

- [ ] T056 id = "T056"
    order = 425
    prerequisites = ["T055"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] Group acceptance for Kernel decorators and Cython support: add the cases of spec.md for `@cached_method` (`C().m()` is `int` under strict mode) to `typing_tests/category_kernel/decorators.py`; it passes, and the full tree is clean under FR-008."
    acceptance = "1. The group's static contract file passes `just test-file` (mypy and basedpyright). It holds the cases of spec.md's relationship table and negative list that the task names, the positive cases with `assert_type`, and the negative cases as lines that must fail, marked `# type: ignore[CODE]  # pyright: ignore[RULE]`; both analyzers report an unused ignore when such a line stops failing (the convention of typeshed's `test_cases`).\n2. The complete tree and all static consumer contracts still pass under FR-008."

## Group: Other structure primitives

Group contracts: `typing_tests/category_kernel/structure_primitives.py`.

### Unit 63: T057
Paths: sage-stubs/structure/debug_options.pyi, .agents/phases/phase-01-exempt.md

- [ ] T057 id = "T057"
    order = 426
    prerequisites = ["T056"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `sage-stubs/structure/debug_options.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/debug_options.pyx`)"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 64: T058
Paths: sage-stubs/structure/factorization.pyi

- [ ] T058 id = "T058"
    order = 427
    prerequisites = ["T057"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/factorization.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 65: T059
Paths: sage-stubs/structure/factorization_integer.pyi

- [ ] T059 id = "T059"
    order = 428
    prerequisites = ["T058"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/factorization_integer.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 66: T060
Paths: sage-stubs/structure/formal_sum.pyi

- [ ] T060 id = "T060"
    order = 429
    prerequisites = ["T059"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/formal_sum.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 67: T061
Paths: sage-stubs/structure/gens_py.pyi

- [ ] T061 id = "T061"
    order = 430
    prerequisites = ["T060"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/gens_py.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 68: T062
Paths: sage-stubs/structure/global_options.pyi

- [ ] T062 id = "T062"
    order = 431
    prerequisites = ["T061"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/global_options.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 69: T063
Paths: sage-stubs/structure/list_clone.pyi

- [ ] T063 id = "T063"
    order = 432
    prerequisites = ["T062"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/list_clone.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 70: T064
Paths: sage-stubs/structure/list_clone_demo.pyi, .agents/phases/phase-01-exempt.md

- [ ] T064 id = "T064"
    order = 433
    prerequisites = ["T063"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `sage-stubs/structure/list_clone_demo.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/list_clone_demo.pyx`)"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 71: T065
Paths: sage-stubs/structure/list_clone_timings.pyi, .agents/phases/phase-01-exempt.md

- [ ] T065 id = "T065"
    order = 434
    prerequisites = ["T064"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `sage-stubs/structure/list_clone_timings.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/list_clone_timings.py`)"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 72: T066
Paths: sage-stubs/structure/list_clone_timings_cy.pyi, .agents/phases/phase-01-exempt.md

- [ ] T066 id = "T066"
    order = 435
    prerequisites = ["T065"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `sage-stubs/structure/list_clone_timings_cy.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/list_clone_timings_cy.pyx`)"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 73: T067
Paths: sage-stubs/structure/mutability.pyi

- [ ] T067 id = "T067"
    order = 436
    prerequisites = ["T066"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/mutability.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 74: T068
Paths: sage-stubs/structure/nonexact.pyi

- [ ] T068 id = "T068"
    order = 437
    prerequisites = ["T067"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/nonexact.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 75: T071
Paths: sage-stubs/structure/proof/proof.pyi, .agents/phases/phase-01-exempt.md

- [ ] T071 id = "T071"
    order = 438
    prerequisites = ["T068"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `sage-stubs/structure/proof/proof.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/proof/proof.py`)"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 76: T072
Paths: sage-stubs/structure/richcmp.pyi

- [ ] T072 id = "T072"
    order = 439
    prerequisites = ["T071"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/richcmp.pyx`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 77: T073
Paths: sage-stubs/structure/sequence.pyi

- [ ] T073 id = "T073"
    order = 440
    prerequisites = ["T072"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/sequence.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 78: T074
Paths: sage-stubs/structure/set_factories.pyi

- [ ] T074 id = "T074"
    order = 441
    prerequisites = ["T073"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/set_factories.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 79: T075
Paths: sage-stubs/structure/set_factories_example.pyi, .agents/phases/phase-01-exempt.md

- [ ] T075 id = "T075"
    order = 442
    prerequisites = ["T074"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `sage-stubs/structure/set_factories_example.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/set_factories_example.py`)"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 80: T076
Paths: sage-stubs/structure/support_view.pyi

- [ ] T076 id = "T076"
    order = 443
    prerequisites = ["T075"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] `structure/support_view.py`"
    acceptance = "1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.\n2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.\n3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing."
### Unit 81: T077
Paths: typing_tests/category_kernel/structure_primitives.py

- [ ] T077 id = "T077"
    order = 444
    prerequisites = ["T076"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "[US1] Group acceptance for Other structure primitives: add the cases of spec.md for `UniqueFactory` (`F(*args)`) to `typing_tests/category_kernel/structure_primitives.py`; it passes, and the full tree is clean under FR-008."
    acceptance = "1. The group's static contract file passes `just test-file` (mypy and basedpyright). It holds the cases of spec.md's relationship table and negative list that the task names, the positive cases with `assert_type`, and the negative cases as lines that must fail, marked `# type: ignore[CODE]  # pyright: ignore[RULE]`; both analyzers report an unused ignore when such a line stops failing (the convention of typeshed's `test_cases`).\n2. The complete tree and all static consumer contracts still pass under FR-008."

## Feature acceptance

### Unit 82: T078
Paths: typing_tests/category_kernel/**, scripts/check_category_kernel.py

- [ ] T078 id = "T078"
    order = 445
    prerequisites = ["T077"]
    requirements = []
    evidence = {"pending": "Native Spec Kit delivery under the existing task acceptance."}
    goals = []
    description = "Verify the complete feature: the scenarios of spec.md pass in both analyzers; `scripts/check_category_kernel.py` passes; the full tree is clean under FR-008; the coverage report lists every in-scope module of this feature as covered and each remaining exemption of this feature (FR-006) as exempt."
    acceptance = "Verify the complete feature: the scenarios of spec.md pass in both analyzers; `scripts/check_category_kernel.py` passes; the full tree is clean under FR-008; the coverage report lists every in-scope module of this feature as covered and each remaining exemption of this feature (FR-006) as exempt."

<!-- itree-task-document:v1:end -->
