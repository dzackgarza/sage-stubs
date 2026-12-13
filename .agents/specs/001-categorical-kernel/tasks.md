# Tasks: Categorical kernel: parents, elements, maps and coercion

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: — complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is one commit. A module task is complete when its stub meets the Acceptance section below for that module; a group acceptance task is complete when the group's contracts pass and the full-tree comparison shows no new error. The scaffolding tasks T000b, T000c, T000e, T000d and T000f land before implementation. The planner owns [runtime reconciliation](reconciliation/tasks.md) independently under constitution IV. Tasks are ordered as listed. `structure/element.pyx` and `structure/parent.pyx` are mutually recursive: their two tasks land in one commit.

## Acceptance

Every module task:

1. The stub declares every class, function, method, alias and constant that the pinned source defines directly and that Python code can reach (not `cdef` members, doctest bodies or local functions), and nothing else, except `__getattr__` on `Element` and `CategoryObject`, which decision 3 of design.md removes. The commit message lists the enumerated names and the source lines of any non-obvious signature.
2. Every type comes from the source's behaviour. A parameter is `object` only where the source accepts any Python object. No member is removed or widened because a checker reports a conflict; a conflict is resolved at its owner.
3. Spec Kit runs the private commit checks on submission. The complete tree must stay clean under FR-008. Correct the diagnostics before continuing.

Repair tasks: fix the existing diagnostics in the assigned files using pinned source. Preserve each public API and its consumer contracts. Do not suppress errors, broaden types to silence an analyzer or add new APIs. The submitted files must be clean and no other file may acquire a new diagnostic.

Every group acceptance task:

1. The group's static contract file passes `just test-file` (mypy and basedpyright). It holds the cases of spec.md's relationship table and negative list that the task names, the positive cases with `assert_type`, and the negative cases as lines that must fail, marked `# type: ignore[CODE]  # pyright: ignore[RULE]`; both analyzers report an unused ignore when such a line stops failing (the convention of typeshed's `test_cases`).
2. The complete tree and all static consumer contracts still pass under FR-008.

## Scaffolding (planner, before implementation)

### Unit 1: T000b
Paths: .agents/specs/001-categorical-kernel/design/contracts-passing-8e19151.txt, .agents/specs/001-categorical-kernel/design/mypy-baseline-8e19151.json, .agents/specs/001-categorical-kernel/design/basedpyright-baseline-8e19151.json

- [x] T000b Write `design/contracts-passing-8e19151.txt` (the static contract files, `.py` in `typing_tests/` and `typing-tests/`, that pass `just test-file`'s mypy and basedpyright at 8e19151) and `design/mypy-baseline-8e19151.json` (per-file strict mypy error counts of the tree at 8e19151, by `just test-ci mypy`'s command) and `design/basedpyright-baseline-8e19151.json` (basedpyright `--writebaseline` on that tree, by `just test-ci basedpyright`'s command). Acceptance: the mypy file's counts sum to 2046, and basedpyright with `--baselinefile design/basedpyright-baseline-8e19151.json` reports no error on the 8e19151 tree (the baseline file holds 8075 entries against the 8059 errors of `--outputjson`, measured 2026-12-10 with basedpyright 1.40.2).
### Unit 2: T000c
Paths: justfile, scripts/check_guardrails.py

- [x] T000c Permit tooling changes only for native planner units that declare them in the committed plan. Keep the guard against tooling changes in stub units. `just test-file` checks a static contract file with basedpyright as well as mypy, and a private recipe `_group-acceptance` runs the comparison of group item 2 against the two baselines; `test-commit` runs every file of `design/contracts-passing-8e19151.txt` in one mypy and one basedpyright run on each commit, and runs `_group-acceptance` when the staged `.agents/specs/001-categorical-kernel/tasks.md` change checks a group acceptance task (T007, T019, T035, T056, T077, T078). Acceptance: `just test-file typing_tests/category_kernel/homset.py` reports both analyzers; `_group-acceptance` passes on the tree at 8e19151, and on the tree at this task (whose `.pyi` files equal 9c13b13's) it fails and lists, for mypy, exactly the files above their baseline count (design.md, "Starting state of the delivery": 58 at 9c13b13) and, for basedpyright, exactly the files with an error that `design/basedpyright-baseline-8e19151.json` does not match. The planner writes repair tasks for those files into the first group before T007.
### Unit 3: T000e
Paths: justfile

- [x] T000e The push hook `_outgoing-contracts` rejects a touched stub only when the hook's strict mypy command reports more errors for it than the same command reports for that file in the tree at 8e19151 (a file absent there: zero) (owner decision 2026-12-10). Acceptance: a commit touching a stub at its baseline count pushes; one that adds an error is rejected.
### Unit 4: T000d
Paths: .github/workflows/sage-reconciliation.yml

- [x] T000d A CI workflow `sage-reconciliation.yml` runs, in `ghcr.io/dzackgarza/sage:develop`, `mypy.stubtest` over the 001 modules with `design/stubtest-allowlist-001.txt` and every `typing-tests/*_runtime.sage` witness, on each push to main and on each published image. It never gates a task. Acceptance: triggered on push to main, daily by schedule (which also picks up a newly published image), and by `workflow_dispatch`.
### Unit 5: T000f
Paths: .agents/specs/**/tasks.md

- [x] T000f The planner adds to each owning feature's tasks.md the note that 573ead7 changed the module's stub and that its widened signatures are re-derived from source, for each path of `design/573ead7-outside-001.txt`. Acceptance: each of the 52 paths is named in its owning feature's task.

## Tooling

### Unit 7: T000
Paths: scripts/stub_coverage.py

- [x] T000 [US1] `scripts/stub_coverage.py`: `load_exempt` reads only the exemption sections of `.agents/phases/phase-01-exempt.md`, not the bullets under "In-scope missing (not exempt)"; `just coverage` then counts `categories/poor_man_map` as an in-scope module with a stub (covered), not as exempt.

## Repair existing interfaces before extending coverage

The [CI reports for 6d1c881](https://github.com/dzackgarza/sage-stubs/actions/runs/49141611343) identify 2,433 affected files. Each repair uses the source for the listed stubs. Fix existing signatures and lint findings only. The planner assigns any remaining diagnostics at their source owner before T900.

### Unit 7a: T099
Paths: justfile

- [x] T099 Wire full-tree static feedback into `test-commit` for each Spec Kit submission under FR-008. Reject regressions during repair and require a clean tree at T900 and thereafter.

### Unit R100: T100
Paths: sage-stubs/structure/element_wrapper.pyi

- [x] T100 Repair the incompatible `__richcmp__` override in `ElementWrapperCheckWrappedClass` from `structure/element_wrapper.pyx`.

### Unit 7b: T100a
Paths: justfile

- [ ] T100a Planner. Shorten full-tree feedback in `test-commit` under FR-008. Compare the uncached check of T100's staged interfaces and consumers with the previous recipe on those inputs. Require the same ordered diagnostics and faster feedback under SC-004.

### Unit 7c: T100b
Paths: .agents/specs/001-categorical-kernel/tasks.md

- [ ] T100b Planner. Confirm that this submission reuses T100a's complete report without rerunning either analyzer and still applies FR-008.

### Unit R101: T101
Paths: sage-stubs/structure/element.pyi, sage-stubs/structure/gens_py.pyi, sage-stubs/structure/indexed_generators.pyi, sage-stubs/structure/list_clone_demo.pyi, sage-stubs/structure/list_clone_timings.pyi, sage-stubs/structure/list_clone_timings_cy.pyi, sage-stubs/structure/mutability.pyi, sage-stubs/structure/richcmp.pyi

- [ ] T101 Clear existing type and lint diagnostics in the listed sage-stubs/structure stubs.

### Unit R102: T102
Paths: sage-stubs/categories/additive_groups.pyi, sage-stubs/categories/additive_magmas.pyi, sage-stubs/categories/additive_monoids.pyi, sage-stubs/categories/additive_semigroups.pyi, sage-stubs/categories/affine_weyl_groups.pyi, sage-stubs/categories/algebra_functor.pyi, sage-stubs/categories/algebra_ideals.pyi, sage-stubs/categories/algebra_modules.pyi

- [ ] T102 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R103: T103
Paths: sage-stubs/categories/algebras.pyi, sage-stubs/categories/algebras_with_basis.pyi, sage-stubs/categories/algebras_with_several_realizations.pyi, sage-stubs/categories/aperiodic_semigroups.pyi, sage-stubs/categories/associative_algebras.pyi, sage-stubs/categories/bialgebras_with_basis.pyi, sage-stubs/categories/bimodules.pyi, sage-stubs/categories/cartesian_product.pyi

- [ ] T103 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R104: T104
Paths: sage-stubs/categories/category.pyi, sage-stubs/categories/chain_complexes.pyi, sage-stubs/categories/classical_crystals.pyi, sage-stubs/categories/coalgebras_with_basis.pyi, sage-stubs/categories/commutative_additive_groups.pyi, sage-stubs/categories/commutative_additive_monoids.pyi, sage-stubs/categories/commutative_additive_semigroups.pyi, sage-stubs/categories/commutative_algebra_ideals.pyi

- [ ] T104 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R105: T105
Paths: sage-stubs/categories/commutative_algebras.pyi, sage-stubs/categories/commutative_ring_ideals.pyi, sage-stubs/categories/commutative_rings.pyi, sage-stubs/categories/complex_reflection_groups.pyi, sage-stubs/categories/complex_reflection_or_generalized_coxeter_groups.pyi, sage-stubs/categories/coxeter_group_algebras.pyi, sage-stubs/categories/coxeter_groups.pyi, sage-stubs/categories/crystals.pyi

- [ ] T105 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R106: T106
Paths: sage-stubs/categories/cw_complexes.pyi, sage-stubs/categories/dedekind_domains.pyi, sage-stubs/categories/discrete_valuation.pyi, sage-stubs/categories/distributive_magmas_and_additive_magmas.pyi, sage-stubs/categories/division_rings.pyi, sage-stubs/categories/domains.pyi, sage-stubs/categories/drinfeld_modules.pyi, sage-stubs/categories/enumerated_sets.pyi

- [ ] T106 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R107: T107
Paths: sage-stubs/categories/euclidean_domains.pyi, sage-stubs/categories/fields.pyi, sage-stubs/categories/filtered_algebras_with_basis.pyi, sage-stubs/categories/filtered_hopf_algebras_with_basis.pyi, sage-stubs/categories/filtered_modules.pyi, sage-stubs/categories/filtered_modules_with_basis.pyi, sage-stubs/categories/finite_complex_reflection_groups.pyi, sage-stubs/categories/finite_coxeter_groups.pyi

- [ ] T107 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R108: T108
Paths: sage-stubs/categories/finite_dimensional_algebras_with_basis.pyi, sage-stubs/categories/finite_dimensional_bialgebras_with_basis.pyi, sage-stubs/categories/finite_dimensional_coalgebras_with_basis.pyi, sage-stubs/categories/finite_dimensional_graded_lie_algebras_with_basis.pyi, sage-stubs/categories/finite_dimensional_hopf_algebras_with_basis.pyi, sage-stubs/categories/finite_dimensional_lie_algebras_with_basis.pyi, sage-stubs/categories/finite_dimensional_modules_with_basis.pyi, sage-stubs/categories/finite_dimensional_nilpotent_lie_algebras_with_basis.pyi

- [ ] T108 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R109: T109
Paths: sage-stubs/categories/finite_dimensional_semisimple_algebras_with_basis.pyi, sage-stubs/categories/finite_fields.pyi, sage-stubs/categories/finite_groups.pyi, sage-stubs/categories/finite_lattice_posets.pyi, sage-stubs/categories/finite_monoids.pyi, sage-stubs/categories/finite_permutation_groups.pyi, sage-stubs/categories/finite_posets.pyi, sage-stubs/categories/finite_semigroups.pyi

- [ ] T109 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R110: T110
Paths: sage-stubs/categories/finite_sets.pyi, sage-stubs/categories/finite_weyl_groups.pyi, sage-stubs/categories/finitely_generated_lambda_bracket_algebras.pyi, sage-stubs/categories/finitely_generated_lie_conformal_algebras.pyi, sage-stubs/categories/finitely_generated_semigroups.pyi, sage-stubs/categories/function_fields.pyi, sage-stubs/categories/g_sets.pyi, sage-stubs/categories/gcd_domains.pyi

- [ ] T110 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R111: T111
Paths: sage-stubs/categories/generalized_coxeter_groups.pyi, sage-stubs/categories/graded_algebras.pyi, sage-stubs/categories/graded_algebras_with_basis.pyi, sage-stubs/categories/graded_bialgebras.pyi, sage-stubs/categories/graded_bialgebras_with_basis.pyi, sage-stubs/categories/graded_coalgebras.pyi, sage-stubs/categories/graded_hopf_algebras.pyi, sage-stubs/categories/graded_hopf_algebras_with_basis.pyi

- [ ] T111 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R112: T112
Paths: sage-stubs/categories/graded_lie_algebras.pyi, sage-stubs/categories/graded_lie_algebras_with_basis.pyi, sage-stubs/categories/graded_lie_conformal_algebras.pyi, sage-stubs/categories/graded_modules.pyi, sage-stubs/categories/graded_modules_with_basis.pyi, sage-stubs/categories/graphs.pyi, sage-stubs/categories/group_algebras.pyi, sage-stubs/categories/groupoid.pyi

- [ ] T112 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R113: T113
Paths: sage-stubs/categories/groups.pyi, sage-stubs/categories/h_trivial_semigroups.pyi, sage-stubs/categories/hecke_modules.pyi, sage-stubs/categories/highest_weight_crystals.pyi, sage-stubs/categories/homset.pyi, sage-stubs/categories/hopf_algebras.pyi, sage-stubs/categories/hopf_algebras_with_basis.pyi, sage-stubs/categories/integral_domains.pyi

- [ ] T113 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R114: T114
Paths: sage-stubs/categories/isomorphic_objects.pyi, sage-stubs/categories/j_trivial_semigroups.pyi, sage-stubs/categories/kac_moody_algebras.pyi, sage-stubs/categories/kahler_algebras.pyi, sage-stubs/categories/l_trivial_semigroups.pyi, sage-stubs/categories/lambda_bracket_algebras.pyi, sage-stubs/categories/lattice_posets.pyi, sage-stubs/categories/left_modules.pyi

- [ ] T114 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R115: T115
Paths: sage-stubs/categories/lie_algebras.pyi, sage-stubs/categories/lie_algebras_with_basis.pyi, sage-stubs/categories/lie_conformal_algebras.pyi, sage-stubs/categories/lie_conformal_algebras_with_basis.pyi, sage-stubs/categories/lie_groups.pyi, sage-stubs/categories/loop_crystals.pyi, sage-stubs/categories/magmas.pyi, sage-stubs/categories/magmas_and_additive_magmas.pyi

- [ ] T115 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R116: T116
Paths: sage-stubs/categories/magmatic_algebras.pyi, sage-stubs/categories/manifolds.pyi, sage-stubs/categories/map.pyi, sage-stubs/categories/matrix_algebras.pyi, sage-stubs/categories/metric_spaces.pyi, sage-stubs/categories/modular_abelian_varieties.pyi, sage-stubs/categories/modules.pyi, sage-stubs/categories/modules_with_basis.pyi

- [ ] T116 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R117: T117
Paths: sage-stubs/categories/modules_with_several_realizations.pyi, sage-stubs/categories/monoid_algebras.pyi, sage-stubs/categories/monoids.pyi, sage-stubs/categories/morphism.pyi, sage-stubs/categories/noetherian_rings.pyi, sage-stubs/categories/number_fields.pyi, sage-stubs/categories/ore_modules.pyi, sage-stubs/categories/partially_ordered_monoids.pyi

- [ ] T117 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R118: T118
Paths: sage-stubs/categories/permutation_groups.pyi, sage-stubs/categories/pointed_sets.pyi, sage-stubs/categories/polyhedra.pyi, sage-stubs/categories/posets.pyi, sage-stubs/categories/principal_ideal_domains.pyi, sage-stubs/categories/quantum_group_representations.pyi, sage-stubs/categories/quotient_fields.pyi, sage-stubs/categories/quotients.pyi

- [ ] T118 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R119: T119
Paths: sage-stubs/categories/r_trivial_semigroups.pyi, sage-stubs/categories/realizations.pyi, sage-stubs/categories/regular_crystals.pyi, sage-stubs/categories/regular_supercrystals.pyi, sage-stubs/categories/right_modules.pyi, sage-stubs/categories/ring_ideals.pyi, sage-stubs/categories/rings.pyi, sage-stubs/categories/rngs.pyi

- [ ] T119 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R120: T120
Paths: sage-stubs/categories/schemes.pyi, sage-stubs/categories/semigroups.pyi, sage-stubs/categories/semirings.pyi, sage-stubs/categories/semisimple_algebras.pyi, sage-stubs/categories/sets_cat.pyi, sage-stubs/categories/sets_with_grading.pyi, sage-stubs/categories/sets_with_partial_maps.pyi, sage-stubs/categories/shephard_groups.pyi

- [ ] T120 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R121: T121
Paths: sage-stubs/categories/signed_tensor.pyi, sage-stubs/categories/simplicial_complexes.pyi, sage-stubs/categories/simplicial_sets.pyi, sage-stubs/categories/subobjects.pyi, sage-stubs/categories/subquotients.pyi, sage-stubs/categories/super_algebras.pyi, sage-stubs/categories/super_algebras_with_basis.pyi, sage-stubs/categories/super_hopf_algebras_with_basis.pyi

- [ ] T121 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R122: T122
Paths: sage-stubs/categories/super_modules.pyi, sage-stubs/categories/supercrystals.pyi, sage-stubs/categories/tensor.pyi, sage-stubs/categories/triangular_kac_moody_algebras.pyi, sage-stubs/categories/tutorial.pyi, sage-stubs/categories/unique_factorization_domains.pyi, sage-stubs/categories/unital_algebras.pyi, sage-stubs/categories/vector_bundles.pyi

- [ ] T122 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R123: T123
Paths: sage-stubs/categories/vector_spaces.pyi, sage-stubs/categories/weyl_groups.pyi, sage-stubs/categories/with_realizations.pyi

- [ ] T123 Clear existing type and lint diagnostics in the listed sage-stubs/categories stubs.

### Unit R124: T124
Paths: sage-stubs/categories/examples/algebras_with_basis.pyi, sage-stubs/categories/examples/commutative_additive_monoids.pyi, sage-stubs/categories/examples/commutative_additive_semigroups.pyi, sage-stubs/categories/examples/coxeter_groups.pyi, sage-stubs/categories/examples/crystals.pyi, sage-stubs/categories/examples/cw_complexes.pyi, sage-stubs/categories/examples/facade_sets.pyi, sage-stubs/categories/examples/filtered_algebras_with_basis.pyi

- [ ] T124 Clear existing type and lint diagnostics in the listed sage-stubs/categories/examples stubs.

### Unit R125: T125
Paths: sage-stubs/categories/examples/filtered_modules_with_basis.pyi, sage-stubs/categories/examples/finite_coxeter_groups.pyi, sage-stubs/categories/examples/finite_dimensional_algebras_with_basis.pyi, sage-stubs/categories/examples/finite_dimensional_lie_algebras_with_basis.pyi, sage-stubs/categories/examples/finite_enumerated_sets.pyi, sage-stubs/categories/examples/finite_monoids.pyi, sage-stubs/categories/examples/finite_semigroups.pyi, sage-stubs/categories/examples/finite_weyl_groups.pyi

- [ ] T125 Clear existing type and lint diagnostics in the listed sage-stubs/categories/examples stubs.

### Unit R126: T126
Paths: sage-stubs/categories/examples/graded_connected_hopf_algebras_with_basis.pyi, sage-stubs/categories/examples/graded_modules_with_basis.pyi, sage-stubs/categories/examples/graphs.pyi, sage-stubs/categories/examples/hopf_algebras_with_basis.pyi, sage-stubs/categories/examples/infinite_enumerated_sets.pyi, sage-stubs/categories/examples/lie_algebras.pyi, sage-stubs/categories/examples/lie_algebras_with_basis.pyi, sage-stubs/categories/examples/magmas.pyi

- [ ] T126 Clear existing type and lint diagnostics in the listed sage-stubs/categories/examples stubs.

### Unit R127: T127
Paths: sage-stubs/categories/examples/manifolds.pyi, sage-stubs/categories/examples/monoids.pyi, sage-stubs/categories/examples/posets.pyi, sage-stubs/categories/examples/semigroups.pyi, sage-stubs/categories/examples/semigroups_cython.pyi, sage-stubs/categories/examples/semirings.pyi, sage-stubs/categories/examples/sets_cat.pyi, sage-stubs/categories/examples/sets_with_grading.pyi

- [ ] T127 Clear existing type and lint diagnostics in the listed sage-stubs/categories/examples stubs.

### Unit R128: T128
Paths: sage-stubs/categories/examples/with_realizations.pyi

- [ ] T128 Clear existing type and lint diagnostics in the listed sage-stubs/categories/examples stubs.

### Unit R129: T129
Paths: sage-stubs/rings/algebraic_closure_finite_field.pyi, sage-stubs/rings/all.pyi, sage-stubs/rings/big_oh.pyi, sage-stubs/rings/commutative_algebra.pyi, sage-stubs/rings/commutative_ring_element.pyi, sage-stubs/rings/complex_arb.pyi, sage-stubs/rings/complex_double.pyi, sage-stubs/rings/complex_interval.pyi

- [ ] T129 Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs.

### Unit R130: T130
Paths: sage-stubs/rings/complex_interval_field.pyi, sage-stubs/rings/complex_mpc.pyi, sage-stubs/rings/complex_mpfr.pyi, sage-stubs/rings/continued_fraction.pyi, sage-stubs/rings/continued_fraction_gosper.pyi, sage-stubs/rings/derivation.pyi, sage-stubs/rings/factorint.pyi, sage-stubs/rings/factorint_pari.pyi

- [ ] T130 Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs.

### Unit R131: T131
Paths: sage-stubs/rings/fast_arith.pyi, sage-stubs/rings/fraction_field.pyi, sage-stubs/rings/fraction_field_FpT.pyi, sage-stubs/rings/fraction_field_element.pyi, sage-stubs/rings/generic.pyi, sage-stubs/rings/homset.pyi, sage-stubs/rings/ideal.pyi, sage-stubs/rings/imaginary_unit.pyi

- [ ] T131 Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs.

### Unit R132: T132
Paths: sage-stubs/rings/infinity.pyi, sage-stubs/rings/integer.pyi, sage-stubs/rings/integer_ring.pyi, sage-stubs/rings/khuri_makdisi.pyi, sage-stubs/rings/laurent_series_ring_element.pyi, sage-stubs/rings/lazy_series.pyi, sage-stubs/rings/lazy_series_ring.pyi, sage-stubs/rings/lazy_species.pyi

- [ ] T132 Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs.

### Unit R133: T133
Paths: sage-stubs/rings/localization.pyi, sage-stubs/rings/monomials.pyi, sage-stubs/rings/morphism.pyi, sage-stubs/rings/multi_power_series_ring.pyi, sage-stubs/rings/multi_power_series_ring_element.pyi, sage-stubs/rings/noncommutative_ideals.pyi, sage-stubs/rings/pari_ring.pyi, sage-stubs/rings/power_series_mpoly.pyi

- [ ] T133 Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs.

### Unit R134: T134
Paths: sage-stubs/rings/power_series_pari.pyi, sage-stubs/rings/power_series_poly.pyi, sage-stubs/rings/power_series_ring.pyi, sage-stubs/rings/power_series_ring_element.pyi, sage-stubs/rings/puiseux_series_ring.pyi, sage-stubs/rings/puiseux_series_ring_element.pyi, sage-stubs/rings/qqbar.pyi, sage-stubs/rings/qqbar_decorators.pyi

- [ ] T134 Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs.

### Unit R135: T135
Paths: sage-stubs/rings/quotient_ring.pyi, sage-stubs/rings/quotient_ring_element.pyi, sage-stubs/rings/rational.pyi, sage-stubs/rings/rational_field.pyi, sage-stubs/rings/real_arb.pyi, sage-stubs/rings/real_double_element_gsl.pyi, sage-stubs/rings/real_interval_absolute.pyi, sage-stubs/rings/real_lazy.pyi

- [ ] T135 Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs.

### Unit R136: T136
Paths: sage-stubs/rings/real_mpfi.pyi, sage-stubs/rings/real_mpfr.pyi, sage-stubs/rings/ring.pyi, sage-stubs/rings/ring_element.pyi, sage-stubs/rings/ring_extension.pyi, sage-stubs/rings/ring_extension_conversion.pyi, sage-stubs/rings/ring_extension_element.pyi, sage-stubs/rings/ring_extension_homset.pyi

- [ ] T136 Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs.

### Unit R137: T137
Paths: sage-stubs/rings/ring_extension_morphism.pyi, sage-stubs/rings/species.pyi, sage-stubs/rings/tate_algebra.pyi, sage-stubs/rings/tate_algebra_element.pyi, sage-stubs/rings/tate_algebra_ideal.pyi, sage-stubs/rings/universal_cyclotomic_field.pyi

- [ ] T137 Clear existing type and lint diagnostics in the listed sage-stubs/rings stubs.

### Unit R138: T138
Paths: sage-stubs/rings/asymptotic/asymptotic_ring.pyi, sage-stubs/rings/asymptotic/growth_group.pyi, sage-stubs/rings/asymptotic/growth_group_cartesian.pyi, sage-stubs/rings/asymptotic/misc.pyi, sage-stubs/rings/asymptotic/term_monoid.pyi

- [ ] T138 Clear existing type and lint diagnostics in the listed sage-stubs/rings/asymptotic stubs.

### Unit R139: T139
Paths: sage-stubs/rings/convert/all.pyi

- [ ] T139 Clear existing type and lint diagnostics in the listed sage-stubs/rings/convert stubs.

### Unit R140: T140
Paths: sage-stubs/rings/finite_rings/element_base.pyi, sage-stubs/rings/finite_rings/element_givaro.pyi, sage-stubs/rings/finite_rings/element_ntl_gf2e.pyi, sage-stubs/rings/finite_rings/element_pari_ffelt.pyi, sage-stubs/rings/finite_rings/finite_field_base.pyi, sage-stubs/rings/finite_rings/finite_field_constructor.pyi, sage-stubs/rings/finite_rings/finite_field_givaro.pyi, sage-stubs/rings/finite_rings/finite_field_ntl_gf2e.pyi

- [ ] T140 Clear existing type and lint diagnostics in the listed sage-stubs/rings/finite_rings stubs.

### Unit R141: T141
Paths: sage-stubs/rings/finite_rings/finite_field_prime_modn.pyi, sage-stubs/rings/finite_rings/hom_finite_field.pyi, sage-stubs/rings/finite_rings/hom_prime_finite_field.pyi, sage-stubs/rings/finite_rings/homset.pyi, sage-stubs/rings/finite_rings/integer_mod.pyi, sage-stubs/rings/finite_rings/integer_mod_ring.pyi, sage-stubs/rings/finite_rings/maps_finite_field.pyi, sage-stubs/rings/finite_rings/residue_field.pyi

- [ ] T141 Clear existing type and lint diagnostics in the listed sage-stubs/rings/finite_rings stubs.

### Unit R142: T142
Paths: sage-stubs/rings/finite_rings/residue_field_givaro.pyi, sage-stubs/rings/finite_rings/residue_field_ntl_gf2e.pyi, sage-stubs/rings/finite_rings/residue_field_pari_ffelt.pyi

- [ ] T142 Clear existing type and lint diagnostics in the listed sage-stubs/rings/finite_rings stubs.

### Unit R143: T143
Paths: sage-stubs/rings/function_field/constructor.pyi, sage-stubs/rings/function_field/differential.pyi, sage-stubs/rings/function_field/divisor.pyi, sage-stubs/rings/function_field/element.pyi, sage-stubs/rings/function_field/extensions.pyi, sage-stubs/rings/function_field/function_field.pyi, sage-stubs/rings/function_field/function_field_polymod.pyi, sage-stubs/rings/function_field/function_field_rational.pyi

- [ ] T143 Clear existing type and lint diagnostics in the listed sage-stubs/rings/function_field stubs.

### Unit R144: T144
Paths: sage-stubs/rings/function_field/ideal.pyi, sage-stubs/rings/function_field/jacobian_base.pyi, sage-stubs/rings/function_field/jacobian_unique_hess.pyi, sage-stubs/rings/function_field/maps.pyi, sage-stubs/rings/function_field/order_basis.pyi, sage-stubs/rings/function_field/order_polymod.pyi, sage-stubs/rings/function_field/order_rational.pyi, sage-stubs/rings/function_field/valuation.pyi

- [ ] T144 Clear existing type and lint diagnostics in the listed sage-stubs/rings/function_field stubs.

### Unit R145: T145
Paths: sage-stubs/rings/function_field/drinfeld_modules/action.pyi, sage-stubs/rings/function_field/drinfeld_modules/carlitz_module.pyi, sage-stubs/rings/function_field/drinfeld_modules/drinfeld_module.pyi, sage-stubs/rings/function_field/drinfeld_modules/homset.pyi, sage-stubs/rings/function_field/drinfeld_modules/morphism.pyi

- [ ] T145 Clear existing type and lint diagnostics in the listed sage-stubs/rings/function_field/drinfeld_modules stubs.

### Unit R146: T146
Paths: sage-stubs/rings/invariants/all.pyi, sage-stubs/rings/invariants/invariant_theory.pyi, sage-stubs/rings/invariants/reconstruction.pyi

- [ ] T146 Clear existing type and lint diagnostics in the listed sage-stubs/rings/invariants stubs.

### Unit R147: T147
Paths: sage-stubs/rings/number_field/class_group.pyi, sage-stubs/rings/number_field/galois_group.pyi, sage-stubs/rings/number_field/homset.pyi, sage-stubs/rings/number_field/maps.pyi, sage-stubs/rings/number_field/morphism.pyi, sage-stubs/rings/number_field/number_field.pyi, sage-stubs/rings/number_field/number_field_element.pyi, sage-stubs/rings/number_field/number_field_element_quadratic.pyi

- [ ] T147 Clear existing type and lint diagnostics in the listed sage-stubs/rings/number_field stubs.

### Unit R148: T148
Paths: sage-stubs/rings/number_field/number_field_ideal.pyi, sage-stubs/rings/number_field/number_field_ideal_rel.pyi, sage-stubs/rings/number_field/number_field_rel.pyi, sage-stubs/rings/number_field/order.pyi, sage-stubs/rings/number_field/order_ideal.pyi, sage-stubs/rings/number_field/structure.pyi

- [ ] T148 Clear existing type and lint diagnostics in the listed sage-stubs/rings/number_field stubs.

### Unit R149: T149
Paths: sage-stubs/rings/padics/eisenstein_extension_generic.pyi, sage-stubs/rings/padics/factory.pyi, sage-stubs/rings/padics/generic_nodes.pyi, sage-stubs/rings/padics/lattice_precision.pyi, sage-stubs/rings/padics/morphism.pyi, sage-stubs/rings/padics/padic_ZZ_pX_CA_element.pyi, sage-stubs/rings/padics/padic_ZZ_pX_CR_element.pyi, sage-stubs/rings/padics/padic_ZZ_pX_FM_element.pyi

- [ ] T149 Clear existing type and lint diagnostics in the listed sage-stubs/rings/padics stubs.

### Unit R150: T150
Paths: sage-stubs/rings/padics/padic_ZZ_pX_element.pyi, sage-stubs/rings/padics/padic_base_generic.pyi, sage-stubs/rings/padics/padic_base_leaves.pyi, sage-stubs/rings/padics/padic_capped_absolute_element.pyi, sage-stubs/rings/padics/padic_capped_relative_element.pyi, sage-stubs/rings/padics/padic_extension_generic.pyi, sage-stubs/rings/padics/padic_extension_leaves.pyi, sage-stubs/rings/padics/padic_fixed_mod_element.pyi

- [ ] T150 Clear existing type and lint diagnostics in the listed sage-stubs/rings/padics stubs.

### Unit R151: T151
Paths: sage-stubs/rings/padics/padic_floating_point_element.pyi, sage-stubs/rings/padics/padic_generic.pyi, sage-stubs/rings/padics/padic_generic_element.pyi, sage-stubs/rings/padics/padic_lattice_element.pyi, sage-stubs/rings/padics/padic_relaxed_element.pyi, sage-stubs/rings/padics/padic_valuation.pyi, sage-stubs/rings/padics/pow_computer_flint.pyi, sage-stubs/rings/padics/qadic_flint_CA.pyi

- [ ] T151 Clear existing type and lint diagnostics in the listed sage-stubs/rings/padics stubs.

### Unit R152: T152
Paths: sage-stubs/rings/padics/qadic_flint_CR.pyi, sage-stubs/rings/padics/qadic_flint_FM.pyi, sage-stubs/rings/padics/qadic_flint_FP.pyi, sage-stubs/rings/padics/relative_extension_leaves.pyi, sage-stubs/rings/padics/relative_ramified_CA.pyi, sage-stubs/rings/padics/relative_ramified_CR.pyi, sage-stubs/rings/padics/relative_ramified_FM.pyi, sage-stubs/rings/padics/relative_ramified_FP.pyi

- [ ] T152 Clear existing type and lint diagnostics in the listed sage-stubs/rings/padics stubs.

### Unit R153: T153
Paths: sage-stubs/rings/padics/unramified_extension_generic.pyi, sage-stubs/rings/padics/witt_vector.pyi

- [ ] T153 Clear existing type and lint diagnostics in the listed sage-stubs/rings/padics stubs.

### Unit R154: T154
Paths: sage-stubs/rings/polynomial/binary_form_reduce.pyi, sage-stubs/rings/polynomial/complex_roots.pyi, sage-stubs/rings/polynomial/convolution.pyi, sage-stubs/rings/polynomial/flatten.pyi, sage-stubs/rings/polynomial/groebner_fan.pyi, sage-stubs/rings/polynomial/hilbert.pyi, sage-stubs/rings/polynomial/infinite_polynomial_element.pyi, sage-stubs/rings/polynomial/infinite_polynomial_ring.pyi

- [ ] T154 Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial stubs.

### Unit R155: T155
Paths: sage-stubs/rings/polynomial/laurent_polynomial.pyi, sage-stubs/rings/polynomial/laurent_polynomial_ideal.pyi, sage-stubs/rings/polynomial/laurent_polynomial_mpair.pyi, sage-stubs/rings/polynomial/laurent_polynomial_ring.pyi, sage-stubs/rings/polynomial/laurent_polynomial_ring_base.pyi, sage-stubs/rings/polynomial/msolve.pyi, sage-stubs/rings/polynomial/multi_polynomial.pyi, sage-stubs/rings/polynomial/multi_polynomial_element.pyi

- [ ] T155 Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial stubs.

### Unit R156: T156
Paths: sage-stubs/rings/polynomial/multi_polynomial_ideal.pyi, sage-stubs/rings/polynomial/multi_polynomial_ideal_libsingular.pyi, sage-stubs/rings/polynomial/multi_polynomial_libsingular.pyi, sage-stubs/rings/polynomial/multi_polynomial_ring_base.pyi, sage-stubs/rings/polynomial/multi_polynomial_sequence.pyi, sage-stubs/rings/polynomial/omega.pyi, sage-stubs/rings/polynomial/ore_function_element.pyi, sage-stubs/rings/polynomial/ore_function_field.pyi

- [ ] T156 Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial stubs.

### Unit R157: T157
Paths: sage-stubs/rings/polynomial/ore_polynomial_element.pyi, sage-stubs/rings/polynomial/ore_polynomial_ring.pyi, sage-stubs/rings/polynomial/plural.pyi, sage-stubs/rings/polynomial/polydict.pyi, sage-stubs/rings/polynomial/polynomial_compiled.pyi, sage-stubs/rings/polynomial/polynomial_complex_arb.pyi, sage-stubs/rings/polynomial/polynomial_element.pyi, sage-stubs/rings/polynomial/polynomial_element_generic.pyi

- [ ] T157 Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial stubs.

### Unit R158: T158
Paths: sage-stubs/rings/polynomial/polynomial_gf2x.pyi, sage-stubs/rings/polynomial/polynomial_integer_dense_flint.pyi, sage-stubs/rings/polynomial/polynomial_integer_dense_ntl.pyi, sage-stubs/rings/polynomial/polynomial_modn_dense_ntl.pyi, sage-stubs/rings/polynomial/polynomial_number_field.pyi, sage-stubs/rings/polynomial/polynomial_quotient_ring.pyi, sage-stubs/rings/polynomial/polynomial_quotient_ring_element.pyi, sage-stubs/rings/polynomial/polynomial_rational_flint.pyi

- [ ] T158 Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial stubs.

### Unit R159: T159
Paths: sage-stubs/rings/polynomial/polynomial_real_arb.pyi, sage-stubs/rings/polynomial/polynomial_real_mpfr_dense.pyi, sage-stubs/rings/polynomial/polynomial_ring.pyi, sage-stubs/rings/polynomial/polynomial_ring_constructor.pyi, sage-stubs/rings/polynomial/polynomial_singular_interface.pyi, sage-stubs/rings/polynomial/polynomial_zmod_flint.pyi, sage-stubs/rings/polynomial/polynomial_zz_pex.pyi, sage-stubs/rings/polynomial/q_integer_valued_polynomials.pyi

- [ ] T159 Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial stubs.

### Unit R160: T160
Paths: sage-stubs/rings/polynomial/real_roots.pyi, sage-stubs/rings/polynomial/refine_root.pyi, sage-stubs/rings/polynomial/skew_polynomial_element.pyi, sage-stubs/rings/polynomial/skew_polynomial_finite_field.pyi, sage-stubs/rings/polynomial/skew_polynomial_finite_order.pyi, sage-stubs/rings/polynomial/skew_polynomial_ring.pyi, sage-stubs/rings/polynomial/symmetric_ideal.pyi, sage-stubs/rings/polynomial/symmetric_reduction.pyi

- [ ] T160 Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial stubs.

### Unit R161: T161
Paths: sage-stubs/rings/polynomial/term_order.pyi, sage-stubs/rings/polynomial/toy_buchberger.pyi, sage-stubs/rings/polynomial/toy_d_basis.pyi, sage-stubs/rings/polynomial/toy_variety.pyi

- [ ] T161 Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial stubs.

### Unit R162: T162
Paths: sage-stubs/rings/polynomial/padics/polynomial_padic.pyi, sage-stubs/rings/polynomial/padics/polynomial_padic_capped_relative_dense.pyi, sage-stubs/rings/polynomial/padics/polynomial_padic_flat.pyi

- [ ] T162 Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial/padics stubs.

### Unit R163: T163
Paths: sage-stubs/rings/polynomial/pbori/PyPolyBoRi.pyi, sage-stubs/rings/polynomial/pbori/blocks.pyi, sage-stubs/rings/polynomial/pbori/easy_polynomials.pyi, sage-stubs/rings/polynomial/pbori/fglm.pyi, sage-stubs/rings/polynomial/pbori/gbcore.pyi, sage-stubs/rings/polynomial/pbori/gbrefs.pyi, sage-stubs/rings/polynomial/pbori/interpolate.pyi, sage-stubs/rings/polynomial/pbori/ll.pyi

- [ ] T163 Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial/pbori stubs.

### Unit R164: T164
Paths: sage-stubs/rings/polynomial/pbori/nf.pyi, sage-stubs/rings/polynomial/pbori/pbori.pyi, sage-stubs/rings/polynomial/pbori/randompoly.pyi, sage-stubs/rings/polynomial/pbori/specialsets.pyi

- [ ] T164 Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial/pbori stubs.

### Unit R165: T165
Paths: sage-stubs/rings/polynomial/weil/weil_polynomials.pyi

- [ ] T165 Clear existing type and lint diagnostics in the listed sage-stubs/rings/polynomial/weil stubs.

### Unit R166: T166
Paths: sage-stubs/rings/semirings/all.pyi, sage-stubs/rings/semirings/non_negative_integer_semiring.pyi, sage-stubs/rings/semirings/tropical_mpolynomial.pyi, sage-stubs/rings/semirings/tropical_polynomial.pyi, sage-stubs/rings/semirings/tropical_semiring.pyi

- [ ] T166 Clear existing type and lint diagnostics in the listed sage-stubs/rings/semirings stubs.

### Unit R167: T167
Paths: sage-stubs/rings/valuation/augmented_valuation.pyi, sage-stubs/rings/valuation/developing_valuation.pyi, sage-stubs/rings/valuation/gauss_valuation.pyi, sage-stubs/rings/valuation/inductive_valuation.pyi, sage-stubs/rings/valuation/limit_valuation.pyi, sage-stubs/rings/valuation/mapped_valuation.pyi, sage-stubs/rings/valuation/scaled_valuation.pyi, sage-stubs/rings/valuation/trivial_valuation.pyi

- [ ] T167 Clear existing type and lint diagnostics in the listed sage-stubs/rings/valuation stubs.

### Unit R168: T168
Paths: sage-stubs/rings/valuation/valuation.pyi, sage-stubs/rings/valuation/valuation_space.pyi, sage-stubs/rings/valuation/value_group.pyi

- [ ] T168 Clear existing type and lint diagnostics in the listed sage-stubs/rings/valuation stubs.

### Unit R169: T169
Paths: sage-stubs/modules/diamond_cutting.pyi, sage-stubs/modules/filtered_vector_space.pyi, sage-stubs/modules/free_module.pyi, sage-stubs/modules/free_module_element.pyi, sage-stubs/modules/free_module_homspace.pyi, sage-stubs/modules/free_module_integer.pyi, sage-stubs/modules/free_module_morphism.pyi, sage-stubs/modules/free_module_pseudohomspace.pyi

- [ ] T169 Clear existing type and lint diagnostics in the listed sage-stubs/modules stubs.

### Unit R170: T170
Paths: sage-stubs/modules/free_module_pseudomorphism.pyi, sage-stubs/modules/free_quadratic_module.pyi, sage-stubs/modules/free_quadratic_module_integer_symmetric.pyi, sage-stubs/modules/matrix_morphism.pyi, sage-stubs/modules/misc.pyi, sage-stubs/modules/module.pyi, sage-stubs/modules/module_functors.pyi, sage-stubs/modules/multi_filtered_vector_space.pyi

- [ ] T170 Clear existing type and lint diagnostics in the listed sage-stubs/modules stubs.

### Unit R171: T171
Paths: sage-stubs/modules/numpy_util.pyi, sage-stubs/modules/ore_module.pyi, sage-stubs/modules/ore_module_element.pyi, sage-stubs/modules/ore_module_homspace.pyi, sage-stubs/modules/ore_module_morphism.pyi, sage-stubs/modules/quotient_module.pyi, sage-stubs/modules/submodule.pyi, sage-stubs/modules/tensor_operations.pyi

- [ ] T171 Clear existing type and lint diagnostics in the listed sage-stubs/modules stubs.

### Unit R172: T172
Paths: sage-stubs/modules/torsion_quadratic_module.pyi, sage-stubs/modules/vector_callable_symbolic_dense.pyi, sage-stubs/modules/vector_complex_double_dense.pyi, sage-stubs/modules/vector_double_dense.pyi, sage-stubs/modules/vector_integer_dense.pyi, sage-stubs/modules/vector_mod2_dense.pyi, sage-stubs/modules/vector_modn_dense.pyi, sage-stubs/modules/vector_numpy_dense.pyi

- [ ] T172 Clear existing type and lint diagnostics in the listed sage-stubs/modules stubs.

### Unit R173: T173
Paths: sage-stubs/modules/vector_numpy_integer_dense.pyi, sage-stubs/modules/vector_rational_dense.pyi, sage-stubs/modules/vector_real_double_dense.pyi, sage-stubs/modules/vector_space_homspace.pyi, sage-stubs/modules/vector_space_morphism.pyi, sage-stubs/modules/vector_symbolic_dense.pyi, sage-stubs/modules/vector_symbolic_sparse.pyi

- [ ] T173 Clear existing type and lint diagnostics in the listed sage-stubs/modules stubs.

### Unit R174: T174
Paths: sage-stubs/modules/fg_pid/fgp_element.pyi, sage-stubs/modules/fg_pid/fgp_module.pyi, sage-stubs/modules/fg_pid/fgp_morphism.pyi

- [ ] T174 Clear existing type and lint diagnostics in the listed sage-stubs/modules/fg_pid stubs.

### Unit R175: T175
Paths: sage-stubs/modules/fp_graded/element.pyi, sage-stubs/modules/fp_graded/free_element.pyi, sage-stubs/modules/fp_graded/free_homspace.pyi, sage-stubs/modules/fp_graded/free_module.pyi, sage-stubs/modules/fp_graded/free_morphism.pyi, sage-stubs/modules/fp_graded/homspace.pyi, sage-stubs/modules/fp_graded/module.pyi, sage-stubs/modules/fp_graded/morphism.pyi

- [ ] T175 Clear existing type and lint diagnostics in the listed sage-stubs/modules/fp_graded stubs.

### Unit R176: T176
Paths: sage-stubs/modules/fp_graded/steenrod/homspace.pyi, sage-stubs/modules/fp_graded/steenrod/module.pyi, sage-stubs/modules/fp_graded/steenrod/morphism.pyi, sage-stubs/modules/fp_graded/steenrod/profile.pyi

- [ ] T176 Clear existing type and lint diagnostics in the listed sage-stubs/modules/fp_graded/steenrod stubs.

### Unit R177: T177
Paths: sage-stubs/modules/with_basis/cell_module.pyi, sage-stubs/modules/with_basis/indexed_element.pyi, sage-stubs/modules/with_basis/invariant.pyi, sage-stubs/modules/with_basis/morphism.pyi, sage-stubs/modules/with_basis/representation.pyi, sage-stubs/modules/with_basis/subquotient.pyi

- [ ] T177 Clear existing type and lint diagnostics in the listed sage-stubs/modules/with_basis stubs.

### Unit R178: T178
Paths: sage-stubs/matrix/action.pyi, sage-stubs/matrix/args.pyi, sage-stubs/matrix/benchmark.pyi, sage-stubs/matrix/berlekamp_massey.pyi, sage-stubs/matrix/change_ring.pyi, sage-stubs/matrix/compute_J_ideal.pyi, sage-stubs/matrix/constructor.pyi, sage-stubs/matrix/echelon_matrix.pyi

- [ ] T178 Clear existing type and lint diagnostics in the listed sage-stubs/matrix stubs.

### Unit R179: T179
Paths: sage-stubs/matrix/matrix.pyi, sage-stubs/matrix/matrix0.pyi, sage-stubs/matrix/matrix1.pyi, sage-stubs/matrix/matrix2.pyi, sage-stubs/matrix/matrix_complex_ball_dense.pyi, sage-stubs/matrix/matrix_complex_double_dense.pyi, sage-stubs/matrix/matrix_cyclo_dense.pyi, sage-stubs/matrix/matrix_double_dense.pyi

- [ ] T179 Clear existing type and lint diagnostics in the listed sage-stubs/matrix stubs.

### Unit R180: T180
Paths: sage-stubs/matrix/matrix_double_sparse.pyi, sage-stubs/matrix/matrix_gap.pyi, sage-stubs/matrix/matrix_generic_dense.pyi, sage-stubs/matrix/matrix_generic_sparse.pyi, sage-stubs/matrix/matrix_gf2e_dense.pyi, sage-stubs/matrix/matrix_gfpn_dense.pyi, sage-stubs/matrix/matrix_integer_dense.pyi, sage-stubs/matrix/matrix_integer_dense_hnf.pyi

- [ ] T180 Clear existing type and lint diagnostics in the listed sage-stubs/matrix stubs.

### Unit R181: T181
Paths: sage-stubs/matrix/matrix_integer_dense_saturation.pyi, sage-stubs/matrix/matrix_integer_sparse.pyi, sage-stubs/matrix/matrix_laurent_mpolynomial_dense.pyi, sage-stubs/matrix/matrix_misc.pyi, sage-stubs/matrix/matrix_mod2_dense.pyi, sage-stubs/matrix/matrix_modn_dense_double.pyi, sage-stubs/matrix/matrix_modn_dense_float.pyi, sage-stubs/matrix/matrix_modn_sparse.pyi

- [ ] T181 Clear existing type and lint diagnostics in the listed sage-stubs/matrix stubs.

### Unit R182: T182
Paths: sage-stubs/matrix/matrix_mpolynomial_dense.pyi, sage-stubs/matrix/matrix_numpy_dense.pyi, sage-stubs/matrix/matrix_numpy_integer_dense.pyi, sage-stubs/matrix/matrix_polynomial_dense.pyi, sage-stubs/matrix/matrix_rational_dense.pyi, sage-stubs/matrix/matrix_rational_sparse.pyi, sage-stubs/matrix/matrix_real_double_dense.pyi, sage-stubs/matrix/matrix_space.pyi

- [ ] T182 Clear existing type and lint diagnostics in the listed sage-stubs/matrix stubs.

### Unit R183: T183
Paths: sage-stubs/matrix/matrix_sparse.pyi, sage-stubs/matrix/matrix_symbolic_dense.pyi, sage-stubs/matrix/matrix_symbolic_sparse.pyi, sage-stubs/matrix/matrix_window.pyi, sage-stubs/matrix/operation_table.pyi, sage-stubs/matrix/special.pyi, sage-stubs/matrix/symplectic_basis.pyi

- [ ] T183 Clear existing type and lint diagnostics in the listed sage-stubs/matrix stubs.

### Unit R184: T184
Paths: cypari2-stubs/gen.pyi, cypari2-stubs/pari_instance.pyi

- [ ] T184 Clear existing type and lint diagnostics in the listed cypari2-stubs stubs.

### Unit R185: T185
Paths: sage-stubs/all_cmdline.pyi, sage-stubs/version.pyi

- [ ] T185 Clear existing type and lint diagnostics in the listed sage-stubs stubs.

### Unit R186: T186
Paths: sage-stubs/algebras/affine_nil_temperley_lieb.pyi, sage-stubs/algebras/askey_wilson.pyi, sage-stubs/algebras/associated_graded.pyi, sage-stubs/algebras/cellular_basis.pyi, sage-stubs/algebras/clifford_algebra.pyi, sage-stubs/algebras/clifford_algebra_element.pyi, sage-stubs/algebras/commutative_dga.pyi, sage-stubs/algebras/down_up_algebra.pyi

- [ ] T186 Clear existing type and lint diagnostics in the listed sage-stubs/algebras stubs.

### Unit R187: T187
Paths: sage-stubs/algebras/finite_gca.pyi, sage-stubs/algebras/free_algebra.pyi, sage-stubs/algebras/free_algebra_element.pyi, sage-stubs/algebras/free_algebra_quotient.pyi, sage-stubs/algebras/free_zinbiel_algebra.pyi, sage-stubs/algebras/hall_algebra.pyi, sage-stubs/algebras/iwahori_hecke_algebra.pyi, sage-stubs/algebras/jordan_algebra.pyi

- [ ] T187 Clear existing type and lint diagnostics in the listed sage-stubs/algebras stubs.

### Unit R188: T188
Paths: sage-stubs/algebras/nil_coxeter_algebra.pyi, sage-stubs/algebras/octonion_algebra.pyi, sage-stubs/algebras/orlik_solomon.pyi, sage-stubs/algebras/orlik_terao.pyi, sage-stubs/algebras/q_system.pyi, sage-stubs/algebras/quantum_clifford.pyi, sage-stubs/algebras/quantum_matrix_coordinate_algebra.pyi, sage-stubs/algebras/quantum_oscillator.pyi

- [ ] T188 Clear existing type and lint diagnostics in the listed sage-stubs/algebras stubs.

### Unit R189: T189
Paths: sage-stubs/algebras/rational_cherednik_algebra.pyi, sage-stubs/algebras/schur_algebra.pyi, sage-stubs/algebras/shuffle_algebra.pyi, sage-stubs/algebras/splitting_algebra.pyi, sage-stubs/algebras/tensor_algebra.pyi, sage-stubs/algebras/weyl_algebra.pyi, sage-stubs/algebras/yangian.pyi, sage-stubs/algebras/yokonuma_hecke_algebra.pyi

- [ ] T189 Clear existing type and lint diagnostics in the listed sage-stubs/algebras stubs.

### Unit R190: T190
Paths: sage-stubs/algebras/finite_dimensional_algebras/finite_dimensional_algebra.pyi, sage-stubs/algebras/finite_dimensional_algebras/finite_dimensional_algebra_morphism.pyi

- [ ] T190 Clear existing type and lint diagnostics in the listed sage-stubs/algebras/finite_dimensional_algebras stubs.

### Unit R191: T191
Paths: sage-stubs/algebras/fusion_rings/f_matrix.pyi, sage-stubs/algebras/fusion_rings/fusion_double.pyi, sage-stubs/algebras/fusion_rings/fusion_ring.pyi, sage-stubs/algebras/fusion_rings/poly_tup_engine.pyi, sage-stubs/algebras/fusion_rings/shm_managers.pyi

- [ ] T191 Clear existing type and lint diagnostics in the listed sage-stubs/algebras/fusion_rings stubs.

### Unit R192: T192
Paths: sage-stubs/algebras/hecke_algebras/ariki_koike_algebra.pyi, sage-stubs/algebras/hecke_algebras/cubic_hecke_algebra.pyi, sage-stubs/algebras/hecke_algebras/cubic_hecke_base_ring.pyi, sage-stubs/algebras/hecke_algebras/cubic_hecke_matrix_rep.pyi

- [ ] T192 Clear existing type and lint diagnostics in the listed sage-stubs/algebras/hecke_algebras stubs.

### Unit R193: T193
Paths: sage-stubs/algebras/lie_algebras/abelian.pyi, sage-stubs/algebras/lie_algebras/affine_lie_algebra.pyi, sage-stubs/algebras/lie_algebras/bch.pyi, sage-stubs/algebras/lie_algebras/bgg_dual_module.pyi, sage-stubs/algebras/lie_algebras/bgg_resolution.pyi, sage-stubs/algebras/lie_algebras/center_uea.pyi, sage-stubs/algebras/lie_algebras/classical_lie_algebra.pyi, sage-stubs/algebras/lie_algebras/examples.pyi

- [ ] T193 Clear existing type and lint diagnostics in the listed sage-stubs/algebras/lie_algebras stubs.

### Unit R194: T194
Paths: sage-stubs/algebras/lie_algebras/free_lie_algebra.pyi, sage-stubs/algebras/lie_algebras/heisenberg.pyi, sage-stubs/algebras/lie_algebras/morphism.pyi, sage-stubs/algebras/lie_algebras/nilpotent_lie_algebra.pyi, sage-stubs/algebras/lie_algebras/onsager.pyi, sage-stubs/algebras/lie_algebras/poincare_birkhoff_witt.pyi, sage-stubs/algebras/lie_algebras/quotient.pyi, sage-stubs/algebras/lie_algebras/rank_two_heisenberg_virasoro.pyi

- [ ] T194 Clear existing type and lint diagnostics in the listed sage-stubs/algebras/lie_algebras stubs.

### Unit R195: T195
Paths: sage-stubs/algebras/lie_algebras/representation.pyi, sage-stubs/algebras/lie_algebras/structure_coefficients.pyi, sage-stubs/algebras/lie_algebras/symplectic_derivation.pyi, sage-stubs/algebras/lie_algebras/verma_module.pyi, sage-stubs/algebras/lie_algebras/virasoro.pyi

- [ ] T195 Clear existing type and lint diagnostics in the listed sage-stubs/algebras/lie_algebras stubs.

### Unit R196: T196
Paths: sage-stubs/algebras/lie_conformal_algebras/abelian_lie_conformal_algebra.pyi, sage-stubs/algebras/lie_conformal_algebras/bosonic_ghosts_lie_conformal_algebra.pyi, sage-stubs/algebras/lie_conformal_algebras/fermionic_ghosts_lie_conformal_algebra.pyi, sage-stubs/algebras/lie_conformal_algebras/freely_generated_lie_conformal_algebra.pyi, sage-stubs/algebras/lie_conformal_algebras/graded_lie_conformal_algebra.pyi, sage-stubs/algebras/lie_conformal_algebras/lie_conformal_algebra.pyi, sage-stubs/algebras/lie_conformal_algebras/lie_conformal_algebra_with_basis.pyi, sage-stubs/algebras/lie_conformal_algebras/lie_conformal_algebra_with_structure_coefs.pyi

- [ ] T196 Clear existing type and lint diagnostics in the listed sage-stubs/algebras/lie_conformal_algebras stubs.

### Unit R197: T197
Paths: sage-stubs/algebras/lie_conformal_algebras/n2_lie_conformal_algebra.pyi, sage-stubs/algebras/lie_conformal_algebras/neveu_schwarz_lie_conformal_algebra.pyi

- [ ] T197 Clear existing type and lint diagnostics in the listed sage-stubs/algebras/lie_conformal_algebras stubs.

### Unit R198: T198
Paths: sage-stubs/algebras/quantum_groups/ace_quantum_onsager.pyi, sage-stubs/algebras/quantum_groups/fock_space.pyi, sage-stubs/algebras/quantum_groups/quantum_group_gap.pyi, sage-stubs/algebras/quantum_groups/representations.pyi

- [ ] T198 Clear existing type and lint diagnostics in the listed sage-stubs/algebras/quantum_groups stubs.

### Unit R199: T199
Paths: sage-stubs/algebras/quatalg/quaternion_algebra.pyi, sage-stubs/algebras/quatalg/quaternion_algebra_cython.pyi, sage-stubs/algebras/quatalg/quaternion_algebra_element.pyi

- [ ] T199 Clear existing type and lint diagnostics in the listed sage-stubs/algebras/quatalg stubs.

### Unit R200: T200
Paths: sage-stubs/algebras/steenrod/steenrod_algebra.pyi, sage-stubs/algebras/steenrod/steenrod_algebra_bases.pyi, sage-stubs/algebras/steenrod/steenrod_algebra_misc.pyi

- [ ] T200 Clear existing type and lint diagnostics in the listed sage-stubs/algebras/steenrod stubs.

### Unit R201: T201
Paths: sage-stubs/arith/all.pyi, sage-stubs/arith/functions.pyi, sage-stubs/arith/misc.pyi, sage-stubs/arith/multi_modular.pyi, sage-stubs/arith/power.pyi, sage-stubs/arith/srange.pyi

- [ ] T201 Clear existing type and lint diagnostics in the listed sage-stubs/arith stubs.

### Unit R202: T202
Paths: sage-stubs/calculus/calculus.pyi, sage-stubs/calculus/desolvers.pyi, sage-stubs/calculus/expr.pyi, sage-stubs/calculus/functional.pyi, sage-stubs/calculus/functions.pyi, sage-stubs/calculus/integration.pyi, sage-stubs/calculus/interpolation.pyi, sage-stubs/calculus/interpolators.pyi

- [ ] T202 Clear existing type and lint diagnostics in the listed sage-stubs/calculus stubs.

### Unit R203: T203
Paths: sage-stubs/calculus/ode.pyi, sage-stubs/calculus/predefined.pyi, sage-stubs/calculus/riemann.pyi, sage-stubs/calculus/var.pyi

- [ ] T203 Clear existing type and lint diagnostics in the listed sage-stubs/calculus stubs.

### Unit R204: T204
Paths: sage-stubs/calculus/transforms/dft.pyi, sage-stubs/calculus/transforms/dwt.pyi, sage-stubs/calculus/transforms/fft.pyi

- [ ] T204 Clear existing type and lint diagnostics in the listed sage-stubs/calculus/transforms stubs.

### Unit R205: T205
Paths: sage-stubs/cli/__main__.pyi, sage-stubs/cli/eval_cmd.pyi, sage-stubs/cli/interactive_shell_cmd.pyi, sage-stubs/cli/notebook_cmd.pyi, sage-stubs/cli/options.pyi, sage-stubs/cli/run_file_cmd.pyi, sage-stubs/cli/version_cmd.pyi

- [ ] T205 Clear existing type and lint diagnostics in the listed sage-stubs/cli stubs.

### Unit R206: T206
Paths: sage-stubs/coding/abstract_code.pyi, sage-stubs/coding/ag_code.pyi, sage-stubs/coding/ag_code_decoders.pyi, sage-stubs/coding/bch_code.pyi, sage-stubs/coding/binary_code.pyi, sage-stubs/coding/bounds_catalog.pyi, sage-stubs/coding/channel.pyi, sage-stubs/coding/channels_catalog.pyi

- [ ] T206 Clear existing type and lint diagnostics in the listed sage-stubs/coding stubs.

### Unit R207: T207
Paths: sage-stubs/coding/code_bounds.pyi, sage-stubs/coding/code_constructions.pyi, sage-stubs/coding/codes_catalog.pyi, sage-stubs/coding/cyclic_code.pyi, sage-stubs/coding/databases.pyi, sage-stubs/coding/decoder.pyi, sage-stubs/coding/decoders_catalog.pyi, sage-stubs/coding/delsarte_bounds.pyi

- [ ] T207 Clear existing type and lint diagnostics in the listed sage-stubs/coding stubs.

### Unit R208: T208
Paths: sage-stubs/coding/encoder.pyi, sage-stubs/coding/encoders_catalog.pyi, sage-stubs/coding/extended_code.pyi, sage-stubs/coding/gabidulin_code.pyi, sage-stubs/coding/golay_code.pyi, sage-stubs/coding/goppa_code.pyi, sage-stubs/coding/grs_code.pyi, sage-stubs/coding/guava.pyi

- [ ] T208 Clear existing type and lint diagnostics in the listed sage-stubs/coding stubs.

### Unit R209: T209
Paths: sage-stubs/coding/hamming_code.pyi, sage-stubs/coding/information_set_decoder.pyi, sage-stubs/coding/kasami_codes.pyi, sage-stubs/coding/linear_code.pyi, sage-stubs/coding/linear_code_no_metric.pyi, sage-stubs/coding/linear_rank_metric.pyi, sage-stubs/coding/parity_check_code.pyi, sage-stubs/coding/punctured_code.pyi

- [ ] T209 Clear existing type and lint diagnostics in the listed sage-stubs/coding stubs.

### Unit R210: T210
Paths: sage-stubs/coding/reed_muller_code.pyi, sage-stubs/coding/self_dual_codes.pyi, sage-stubs/coding/subfield_subcode.pyi, sage-stubs/coding/two_weight_db.pyi

- [ ] T210 Clear existing type and lint diagnostics in the listed sage-stubs/coding stubs.

### Unit R211: T211
Paths: sage-stubs/coding/codecan/autgroup_can_label.pyi, sage-stubs/coding/codecan/codecan.pyi

- [ ] T211 Clear existing type and lint diagnostics in the listed sage-stubs/coding/codecan stubs.

### Unit R212: T212
Paths: sage-stubs/coding/guruswami_sudan/gs_decoder.pyi, sage-stubs/coding/guruswami_sudan/interpolation.pyi, sage-stubs/coding/guruswami_sudan/utils.pyi

- [ ] T212 Clear existing type and lint diagnostics in the listed sage-stubs/coding/guruswami_sudan stubs.

### Unit R213: T213
Paths: sage-stubs/coding/source_coding/huffman.pyi

- [ ] T213 Clear existing type and lint diagnostics in the listed sage-stubs/coding/source_coding stubs.

### Unit R214: T214
Paths: sage-stubs/combinat/SJT.pyi, sage-stubs/combinat/abstract_tree.pyi, sage-stubs/combinat/affine_permutation.pyi, sage-stubs/combinat/algebraic_combinatorics.pyi, sage-stubs/combinat/alternating_sign_matrix.pyi, sage-stubs/combinat/backtrack.pyi, sage-stubs/combinat/baxter_permutations.pyi, sage-stubs/combinat/bijectionist.pyi

- [ ] T214 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R215: T215
Paths: sage-stubs/combinat/binary_recurrence_sequences.pyi, sage-stubs/combinat/binary_tree.pyi, sage-stubs/combinat/blob_algebra.pyi, sage-stubs/combinat/cartesian_product.pyi, sage-stubs/combinat/catalog_partitions.pyi, sage-stubs/combinat/cluster_complex.pyi, sage-stubs/combinat/combinat.pyi, sage-stubs/combinat/combinat_cython.pyi

- [ ] T215 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R216: T216
Paths: sage-stubs/combinat/combination.pyi, sage-stubs/combinat/combinatorial_map.pyi, sage-stubs/combinat/composition.pyi, sage-stubs/combinat/composition_signed.pyi, sage-stubs/combinat/composition_tableau.pyi, sage-stubs/combinat/constellation.pyi, sage-stubs/combinat/core.pyi, sage-stubs/combinat/counting.pyi

- [ ] T216 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R217: T217
Paths: sage-stubs/combinat/cyclic_sieving_phenomenon.pyi, sage-stubs/combinat/debruijn_sequence.pyi, sage-stubs/combinat/decorated_permutation.pyi, sage-stubs/combinat/degree_sequences.pyi, sage-stubs/combinat/derangements.pyi, sage-stubs/combinat/descent_algebra.pyi, sage-stubs/combinat/diagram.pyi, sage-stubs/combinat/diagram_algebras.pyi

- [ ] T217 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R218: T218
Paths: sage-stubs/combinat/dlx.pyi, sage-stubs/combinat/dyck_word.pyi, sage-stubs/combinat/e_one_star.pyi, sage-stubs/combinat/enumerated_sets.pyi, sage-stubs/combinat/enumeration_mod_permgroup.pyi, sage-stubs/combinat/expnums.pyi, sage-stubs/combinat/family.pyi, sage-stubs/combinat/fast_vector_partitions.pyi

- [ ] T218 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R219: T219
Paths: sage-stubs/combinat/finite_state_machine.pyi, sage-stubs/combinat/finite_state_machine_generators.pyi, sage-stubs/combinat/fqsym.pyi, sage-stubs/combinat/free_dendriform_algebra.pyi, sage-stubs/combinat/free_module.pyi, sage-stubs/combinat/free_prelie_algebra.pyi, sage-stubs/combinat/fully_commutative_elements.pyi, sage-stubs/combinat/fully_packed_loop.pyi

- [ ] T219 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R220: T220
Paths: sage-stubs/combinat/gelfand_tsetlin_patterns.pyi, sage-stubs/combinat/graph_path.pyi, sage-stubs/combinat/gray_codes.pyi, sage-stubs/combinat/grossman_larson_algebras.pyi, sage-stubs/combinat/growth.pyi, sage-stubs/combinat/hall_polynomial.pyi, sage-stubs/combinat/hillman_grassl.pyi, sage-stubs/combinat/integer_matrices.pyi

- [ ] T220 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R221: T221
Paths: sage-stubs/combinat/integer_vector.pyi, sage-stubs/combinat/integer_vector_weighted.pyi, sage-stubs/combinat/integer_vectors_mod_permgroup.pyi, sage-stubs/combinat/interval_posets.pyi, sage-stubs/combinat/k_tableau.pyi, sage-stubs/combinat/kazhdan_lusztig.pyi, sage-stubs/combinat/key_polynomial.pyi, sage-stubs/combinat/knutson_tao_puzzles.pyi

- [ ] T221 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R222: T222
Paths: sage-stubs/combinat/lr_tableau.pyi, sage-stubs/combinat/misc.pyi, sage-stubs/combinat/multiset_partition_into_sets_ordered.pyi, sage-stubs/combinat/necklace.pyi, sage-stubs/combinat/non_decreasing_parking_function.pyi, sage-stubs/combinat/nu_dyck_word.pyi, sage-stubs/combinat/nu_tamari_lattice.pyi, sage-stubs/combinat/ordered_tree.pyi

- [ ] T222 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R223: T223
Paths: sage-stubs/combinat/output.pyi, sage-stubs/combinat/parallelogram_polyomino.pyi, sage-stubs/combinat/parking_functions.pyi, sage-stubs/combinat/partition.pyi, sage-stubs/combinat/partition_algebra.pyi, sage-stubs/combinat/partition_kleshchev.pyi, sage-stubs/combinat/partition_shifting_algebras.pyi, sage-stubs/combinat/partition_tuple.pyi

- [ ] T223 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R224: T224
Paths: sage-stubs/combinat/partitions.pyi, sage-stubs/combinat/perfect_matching.pyi, sage-stubs/combinat/permutation.pyi, sage-stubs/combinat/permutation_cython.pyi, sage-stubs/combinat/plane_partition.pyi, sage-stubs/combinat/q_analogues.pyi, sage-stubs/combinat/q_bernoulli.pyi, sage-stubs/combinat/quickref.pyi

- [ ] T224 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R225: T225
Paths: sage-stubs/combinat/ranker.pyi, sage-stubs/combinat/recognizable_series.pyi, sage-stubs/combinat/regular_sequence.pyi, sage-stubs/combinat/regular_sequence_bounded.pyi, sage-stubs/combinat/restricted_growth.pyi, sage-stubs/combinat/ribbon.pyi, sage-stubs/combinat/ribbon_shaped_tableau.pyi, sage-stubs/combinat/ribbon_tableau.pyi

- [ ] T225 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R226: T226
Paths: sage-stubs/combinat/rooted_tree.pyi, sage-stubs/combinat/rsk.pyi, sage-stubs/combinat/schubert_polynomial.pyi, sage-stubs/combinat/set_partition.pyi, sage-stubs/combinat/set_partition_iterator.pyi, sage-stubs/combinat/set_partition_ordered.pyi, sage-stubs/combinat/shard_order.pyi, sage-stubs/combinat/shifted_primed_tableau.pyi

- [ ] T226 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R227: T227
Paths: sage-stubs/combinat/shuffle.pyi, sage-stubs/combinat/sidon_sets.pyi, sage-stubs/combinat/similarity_class_type.pyi, sage-stubs/combinat/sine_gordon.pyi, sage-stubs/combinat/six_vertex_model.pyi, sage-stubs/combinat/skew_partition.pyi, sage-stubs/combinat/skew_tableau.pyi, sage-stubs/combinat/sloane_functions.pyi

- [ ] T227 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R228: T228
Paths: sage-stubs/combinat/specht_module.pyi, sage-stubs/combinat/subset.pyi, sage-stubs/combinat/subsets_hereditary.pyi, sage-stubs/combinat/subsets_pairwise.pyi, sage-stubs/combinat/subword.pyi, sage-stubs/combinat/subword_complex.pyi, sage-stubs/combinat/subword_complex_c.pyi, sage-stubs/combinat/super_tableau.pyi

- [ ] T228 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R229: T229
Paths: sage-stubs/combinat/superpartition.pyi, sage-stubs/combinat/symmetric_group_algebra.pyi, sage-stubs/combinat/symmetric_group_representations.pyi, sage-stubs/combinat/t_sequences.pyi, sage-stubs/combinat/tableau.pyi, sage-stubs/combinat/tableau_residues.pyi, sage-stubs/combinat/tableau_tuple.pyi, sage-stubs/combinat/tamari_blossoming_tree.pyi

- [ ] T229 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R230: T230
Paths: sage-stubs/combinat/tamari_lattices.pyi, sage-stubs/combinat/tiling.pyi, sage-stubs/combinat/tools.pyi, sage-stubs/combinat/triangles_FHM.pyi, sage-stubs/combinat/tuple.pyi, sage-stubs/combinat/tutorial.pyi, sage-stubs/combinat/vector_partition.pyi, sage-stubs/combinat/yang_baxter_graph.pyi

- [ ] T230 Clear existing type and lint diagnostics in the listed sage-stubs/combinat stubs.

### Unit R231: T231
Paths: sage-stubs/combinat/chas/fsym.pyi, sage-stubs/combinat/chas/wqsym.pyi

- [ ] T231 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/chas stubs.

### Unit R232: T232
Paths: sage-stubs/combinat/cluster_algebra_quiver/cluster_seed.pyi, sage-stubs/combinat/cluster_algebra_quiver/interact.pyi, sage-stubs/combinat/cluster_algebra_quiver/mutation_class.pyi, sage-stubs/combinat/cluster_algebra_quiver/mutation_type.pyi, sage-stubs/combinat/cluster_algebra_quiver/quiver.pyi, sage-stubs/combinat/cluster_algebra_quiver/quiver_mutation_type.pyi

- [ ] T232 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/cluster_algebra_quiver stubs.

### Unit R233: T233
Paths: sage-stubs/combinat/crystals/affine.pyi, sage-stubs/combinat/crystals/affine_factorization.pyi, sage-stubs/combinat/crystals/affinization.pyi, sage-stubs/combinat/crystals/alcove_path.pyi, sage-stubs/combinat/crystals/bkk_crystals.pyi, sage-stubs/combinat/crystals/catalog.pyi, sage-stubs/combinat/crystals/catalog_elementary_crystals.pyi, sage-stubs/combinat/crystals/catalog_infinity_crystals.pyi

- [ ] T233 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/crystals stubs.

### Unit R234: T234
Paths: sage-stubs/combinat/crystals/catalog_kirillov_reshetikhin.pyi, sage-stubs/combinat/crystals/crystals.pyi, sage-stubs/combinat/crystals/direct_sum.pyi, sage-stubs/combinat/crystals/elementary_crystals.pyi, sage-stubs/combinat/crystals/fast_crystals.pyi, sage-stubs/combinat/crystals/fully_commutative_stable_grothendieck.pyi, sage-stubs/combinat/crystals/generalized_young_walls.pyi, sage-stubs/combinat/crystals/highest_weight_crystals.pyi

- [ ] T234 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/crystals stubs.

### Unit R235: T235
Paths: sage-stubs/combinat/crystals/induced_structure.pyi, sage-stubs/combinat/crystals/infinity_crystals.pyi, sage-stubs/combinat/crystals/kac_modules.pyi, sage-stubs/combinat/crystals/kirillov_reshetikhin.pyi, sage-stubs/combinat/crystals/kyoto_path_model.pyi, sage-stubs/combinat/crystals/letters.pyi, sage-stubs/combinat/crystals/littelmann_path.pyi, sage-stubs/combinat/crystals/monomial_crystals.pyi

- [ ] T235 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/crystals stubs.

### Unit R236: T236
Paths: sage-stubs/combinat/crystals/multisegments.pyi, sage-stubs/combinat/crystals/mv_polytopes.pyi, sage-stubs/combinat/crystals/pbw_crystal.pyi, sage-stubs/combinat/crystals/polyhedral_realization.pyi, sage-stubs/combinat/crystals/spins.pyi, sage-stubs/combinat/crystals/star_crystal.pyi, sage-stubs/combinat/crystals/subcrystal.pyi, sage-stubs/combinat/crystals/tensor_product.pyi

- [ ] T236 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/crystals stubs.

### Unit R237: T237
Paths: sage-stubs/combinat/crystals/tensor_product_element.pyi, sage-stubs/combinat/crystals/virtual_crystal.pyi

- [ ] T237 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/crystals stubs.

### Unit R238: T238
Paths: sage-stubs/combinat/designs/MOLS_handbook_data.pyi, sage-stubs/combinat/designs/bibd.pyi, sage-stubs/combinat/designs/block_design.pyi, sage-stubs/combinat/designs/covering_array.pyi, sage-stubs/combinat/designs/covering_design.pyi, sage-stubs/combinat/designs/database.pyi, sage-stubs/combinat/designs/design_catalog.pyi, sage-stubs/combinat/designs/designs_pyx.pyi

- [ ] T238 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/designs stubs.

### Unit R239: T239
Paths: sage-stubs/combinat/designs/difference_family.pyi, sage-stubs/combinat/designs/difference_matrices.pyi, sage-stubs/combinat/designs/evenly_distributed_sets.pyi, sage-stubs/combinat/designs/ext_rep.pyi, sage-stubs/combinat/designs/gen_quadrangles_with_spread.pyi, sage-stubs/combinat/designs/group_divisible_designs.pyi, sage-stubs/combinat/designs/incidence_structures.pyi, sage-stubs/combinat/designs/latin_squares.pyi

- [ ] T239 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/designs stubs.

### Unit R240: T240
Paths: sage-stubs/combinat/designs/orthogonal_arrays.pyi, sage-stubs/combinat/designs/orthogonal_arrays_build_recursive.pyi, sage-stubs/combinat/designs/orthogonal_arrays_find_recursive.pyi, sage-stubs/combinat/designs/resolvable_bibd.pyi, sage-stubs/combinat/designs/steiner_quadruple_systems.pyi, sage-stubs/combinat/designs/subhypergraph_search.pyi, sage-stubs/combinat/designs/twographs.pyi

- [ ] T240 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/designs stubs.

### Unit R241: T241
Paths: sage-stubs/combinat/integer_lists/__init__.pyi, sage-stubs/combinat/integer_lists/base.pyi, sage-stubs/combinat/integer_lists/invlex.pyi, sage-stubs/combinat/integer_lists/nn.pyi

- [ ] T241 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/integer_lists stubs.

### Unit R242: T242
Paths: sage-stubs/combinat/matrices/dancing_links.pyi, sage-stubs/combinat/matrices/dlxcpp.pyi, sage-stubs/combinat/matrices/hadamard_matrix.pyi, sage-stubs/combinat/matrices/latin.pyi

- [ ] T242 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/matrices stubs.

### Unit R243: T243
Paths: sage-stubs/combinat/ncsf_qsym/combinatorics.pyi, sage-stubs/combinat/ncsf_qsym/generic_basis_code.pyi, sage-stubs/combinat/ncsf_qsym/ncsf.pyi, sage-stubs/combinat/ncsf_qsym/qsym.pyi, sage-stubs/combinat/ncsf_qsym/tutorial.pyi

- [ ] T243 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/ncsf_qsym stubs.

### Unit R244: T244
Paths: sage-stubs/combinat/ncsym/bases.pyi, sage-stubs/combinat/ncsym/dual.pyi, sage-stubs/combinat/ncsym/ncsym.pyi

- [ ] T244 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/ncsym stubs.

### Unit R245: T245
Paths: sage-stubs/combinat/path_tableaux/catalog.pyi, sage-stubs/combinat/path_tableaux/dyck_path.pyi, sage-stubs/combinat/path_tableaux/frieze.pyi, sage-stubs/combinat/path_tableaux/path_tableau.pyi, sage-stubs/combinat/path_tableaux/semistandard.pyi

- [ ] T245 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/path_tableaux stubs.

### Unit R246: T246
Paths: sage-stubs/combinat/posets/bubble_shuffle.pyi, sage-stubs/combinat/posets/cartesian_product.pyi, sage-stubs/combinat/posets/d_complete.pyi, sage-stubs/combinat/posets/elements.pyi, sage-stubs/combinat/posets/forest.pyi, sage-stubs/combinat/posets/hasse_cython.pyi, sage-stubs/combinat/posets/hasse_cython_flint.pyi, sage-stubs/combinat/posets/hasse_diagram.pyi

- [ ] T246 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/posets stubs.

### Unit R247: T247
Paths: sage-stubs/combinat/posets/hochschild_lattice.pyi, sage-stubs/combinat/posets/incidence_algebras.pyi, sage-stubs/combinat/posets/lattices.pyi, sage-stubs/combinat/posets/linear_extension_iterator.pyi, sage-stubs/combinat/posets/linear_extensions.pyi, sage-stubs/combinat/posets/mobile.pyi, sage-stubs/combinat/posets/moebius_algebra.pyi, sage-stubs/combinat/posets/poset_examples.pyi

- [ ] T247 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/posets stubs.

### Unit R248: T248
Paths: sage-stubs/combinat/posets/posets.pyi, sage-stubs/combinat/posets/sashes.pyi

- [ ] T248 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/posets stubs.

### Unit R249: T249
Paths: sage-stubs/combinat/rigged_configurations/bij_abstract_class.pyi, sage-stubs/combinat/rigged_configurations/bij_infinity.pyi, sage-stubs/combinat/rigged_configurations/bij_type_A.pyi, sage-stubs/combinat/rigged_configurations/bij_type_A2_dual.pyi, sage-stubs/combinat/rigged_configurations/bij_type_A2_even.pyi, sage-stubs/combinat/rigged_configurations/bij_type_A2_odd.pyi, sage-stubs/combinat/rigged_configurations/bij_type_B.pyi, sage-stubs/combinat/rigged_configurations/bij_type_C.pyi

- [ ] T249 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/rigged_configurations stubs.

### Unit R250: T250
Paths: sage-stubs/combinat/rigged_configurations/bij_type_D.pyi, sage-stubs/combinat/rigged_configurations/bij_type_D_tri.pyi, sage-stubs/combinat/rigged_configurations/bij_type_D_twisted.pyi, sage-stubs/combinat/rigged_configurations/bij_type_E67.pyi, sage-stubs/combinat/rigged_configurations/bijection.pyi, sage-stubs/combinat/rigged_configurations/kleber_tree.pyi, sage-stubs/combinat/rigged_configurations/kr_tableaux.pyi, sage-stubs/combinat/rigged_configurations/rc_crystal.pyi

- [ ] T250 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/rigged_configurations stubs.

### Unit R251: T251
Paths: sage-stubs/combinat/rigged_configurations/rc_infinity.pyi, sage-stubs/combinat/rigged_configurations/rigged_configuration_element.pyi, sage-stubs/combinat/rigged_configurations/rigged_configurations.pyi, sage-stubs/combinat/rigged_configurations/rigged_partition.pyi, sage-stubs/combinat/rigged_configurations/tensor_product_kr_tableaux.pyi, sage-stubs/combinat/rigged_configurations/tensor_product_kr_tableaux_element.pyi

- [ ] T251 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/rigged_configurations stubs.

### Unit R252: T252
Paths: sage-stubs/combinat/root_system/ambient_space.pyi, sage-stubs/combinat/root_system/associahedron.pyi, sage-stubs/combinat/root_system/braid_move_calculator.pyi, sage-stubs/combinat/root_system/braid_orbit.pyi, sage-stubs/combinat/root_system/branching_rules.pyi, sage-stubs/combinat/root_system/cartan_matrix.pyi, sage-stubs/combinat/root_system/cartan_type.pyi, sage-stubs/combinat/root_system/coxeter_group.pyi

- [ ] T252 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/root_system stubs.

### Unit R253: T253
Paths: sage-stubs/combinat/root_system/coxeter_type.pyi, sage-stubs/combinat/root_system/dynkin_diagram.pyi, sage-stubs/combinat/root_system/extended_affine_weyl_group.pyi, sage-stubs/combinat/root_system/fundamental_group.pyi, sage-stubs/combinat/root_system/hecke_algebra_representation.pyi, sage-stubs/combinat/root_system/integrable_representations.pyi, sage-stubs/combinat/root_system/non_symmetric_macdonald_polynomials.pyi, sage-stubs/combinat/root_system/pieri_factors.pyi

- [ ] T253 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/root_system stubs.

### Unit R254: T254
Paths: sage-stubs/combinat/root_system/plot.pyi, sage-stubs/combinat/root_system/reflection_group_c.pyi, sage-stubs/combinat/root_system/reflection_group_complex.pyi, sage-stubs/combinat/root_system/reflection_group_element.pyi, sage-stubs/combinat/root_system/reflection_group_real.pyi, sage-stubs/combinat/root_system/root_lattice_realization_algebras.pyi, sage-stubs/combinat/root_system/root_lattice_realizations.pyi, sage-stubs/combinat/root_system/root_space.pyi

- [ ] T254 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/root_system stubs.

### Unit R255: T255
Paths: sage-stubs/combinat/root_system/root_system.pyi, sage-stubs/combinat/root_system/type_A.pyi, sage-stubs/combinat/root_system/type_A_affine.pyi, sage-stubs/combinat/root_system/type_A_infinity.pyi, sage-stubs/combinat/root_system/type_B.pyi, sage-stubs/combinat/root_system/type_BC_affine.pyi, sage-stubs/combinat/root_system/type_B_affine.pyi, sage-stubs/combinat/root_system/type_C.pyi

- [ ] T255 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/root_system stubs.

### Unit R256: T256
Paths: sage-stubs/combinat/root_system/type_C_affine.pyi, sage-stubs/combinat/root_system/type_D.pyi, sage-stubs/combinat/root_system/type_D_affine.pyi, sage-stubs/combinat/root_system/type_E.pyi, sage-stubs/combinat/root_system/type_E_affine.pyi, sage-stubs/combinat/root_system/type_F.pyi, sage-stubs/combinat/root_system/type_F_affine.pyi, sage-stubs/combinat/root_system/type_G.pyi

- [ ] T256 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/root_system stubs.

### Unit R257: T257
Paths: sage-stubs/combinat/root_system/type_G_affine.pyi, sage-stubs/combinat/root_system/type_H.pyi, sage-stubs/combinat/root_system/type_I.pyi, sage-stubs/combinat/root_system/type_Q.pyi, sage-stubs/combinat/root_system/type_affine.pyi, sage-stubs/combinat/root_system/type_dual.pyi, sage-stubs/combinat/root_system/type_folded.pyi, sage-stubs/combinat/root_system/type_marked.pyi

- [ ] T257 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/root_system stubs.

### Unit R258: T258
Paths: sage-stubs/combinat/root_system/type_reducible.pyi, sage-stubs/combinat/root_system/type_relabel.pyi, sage-stubs/combinat/root_system/type_super_A.pyi, sage-stubs/combinat/root_system/weight_lattice_realizations.pyi, sage-stubs/combinat/root_system/weight_space.pyi, sage-stubs/combinat/root_system/weyl_group.pyi

- [ ] T258 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/root_system stubs.

### Unit R259: T259
Paths: sage-stubs/combinat/sf/abreu_nigro.pyi, sage-stubs/combinat/sf/character.pyi, sage-stubs/combinat/sf/classical.pyi, sage-stubs/combinat/sf/dual.pyi, sage-stubs/combinat/sf/elementary.pyi, sage-stubs/combinat/sf/hall_littlewood.pyi, sage-stubs/combinat/sf/hecke.pyi, sage-stubs/combinat/sf/homogeneous.pyi

- [ ] T259 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/sf stubs.

### Unit R260: T260
Paths: sage-stubs/combinat/sf/jack.pyi, sage-stubs/combinat/sf/k_dual.pyi, sage-stubs/combinat/sf/kfpoly.pyi, sage-stubs/combinat/sf/llt.pyi, sage-stubs/combinat/sf/macdonald.pyi, sage-stubs/combinat/sf/monomial.pyi, sage-stubs/combinat/sf/multiplicative.pyi, sage-stubs/combinat/sf/new_kschur.pyi

- [ ] T260 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/sf stubs.

### Unit R261: T261
Paths: sage-stubs/combinat/sf/ns_macdonald.pyi, sage-stubs/combinat/sf/orthogonal.pyi, sage-stubs/combinat/sf/orthotriang.pyi, sage-stubs/combinat/sf/powersum.pyi, sage-stubs/combinat/sf/schur.pyi, sage-stubs/combinat/sf/sf.pyi, sage-stubs/combinat/sf/sfa.pyi, sage-stubs/combinat/sf/symplectic.pyi

- [ ] T261 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/sf stubs.

### Unit R262: T262
Paths: sage-stubs/combinat/sf/witt.pyi

- [ ] T262 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/sf stubs.

### Unit R263: T263
Paths: sage-stubs/combinat/species/characteristic_species.pyi, sage-stubs/combinat/species/composition_species.pyi, sage-stubs/combinat/species/cycle_species.pyi, sage-stubs/combinat/species/empty_species.pyi, sage-stubs/combinat/species/functorial_composition_species.pyi, sage-stubs/combinat/species/generating_series.pyi, sage-stubs/combinat/species/library.pyi, sage-stubs/combinat/species/linear_order_species.pyi

- [ ] T263 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/species stubs.

### Unit R264: T264
Paths: sage-stubs/combinat/species/misc.pyi, sage-stubs/combinat/species/partition_species.pyi, sage-stubs/combinat/species/permutation_species.pyi, sage-stubs/combinat/species/product_species.pyi, sage-stubs/combinat/species/recursive_species.pyi, sage-stubs/combinat/species/set_species.pyi, sage-stubs/combinat/species/species.pyi, sage-stubs/combinat/species/structure.pyi

- [ ] T264 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/species stubs.

### Unit R265: T265
Paths: sage-stubs/combinat/species/subset_species.pyi, sage-stubs/combinat/species/sum_species.pyi

- [ ] T265 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/species stubs.

### Unit R266: T266
Paths: sage-stubs/combinat/words/alphabet.pyi, sage-stubs/combinat/words/finite_word.pyi, sage-stubs/combinat/words/infinite_word.pyi, sage-stubs/combinat/words/lyndon_word.pyi, sage-stubs/combinat/words/morphic.pyi, sage-stubs/combinat/words/morphism.pyi, sage-stubs/combinat/words/paths.pyi, sage-stubs/combinat/words/shuffle_product.pyi

- [ ] T266 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/words stubs.

### Unit R267: T267
Paths: sage-stubs/combinat/words/suffix_trees.pyi, sage-stubs/combinat/words/word.pyi, sage-stubs/combinat/words/word_char.pyi, sage-stubs/combinat/words/word_datatypes.pyi, sage-stubs/combinat/words/word_generators.pyi, sage-stubs/combinat/words/word_infinite_datatypes.pyi, sage-stubs/combinat/words/word_options.pyi, sage-stubs/combinat/words/words.pyi

- [ ] T267 Clear existing type and lint diagnostics in the listed sage-stubs/combinat/words stubs.

### Unit R268: T268
Paths: sage-stubs/cpython/atexit.pyi, sage-stubs/cpython/debug.pyi

- [ ] T268 Clear existing type and lint diagnostics in the listed sage-stubs/cpython stubs.

### Unit R269: T269
Paths: sage-stubs/crypto/boolean_function.pyi, sage-stubs/crypto/cipher.pyi, sage-stubs/crypto/classical.pyi, sage-stubs/crypto/classical_cipher.pyi, sage-stubs/crypto/cryptosystem.pyi, sage-stubs/crypto/lattice.pyi, sage-stubs/crypto/lfsr.pyi, sage-stubs/crypto/lwe.pyi

- [ ] T269 Clear existing type and lint diagnostics in the listed sage-stubs/crypto stubs.

### Unit R270: T270
Paths: sage-stubs/crypto/sbox.pyi, sage-stubs/crypto/sboxes.pyi, sage-stubs/crypto/stream.pyi, sage-stubs/crypto/stream_cipher.pyi, sage-stubs/crypto/util.pyi

- [ ] T270 Clear existing type and lint diagnostics in the listed sage-stubs/crypto stubs.

### Unit R271: T271
Paths: sage-stubs/crypto/block_cipher/des.pyi, sage-stubs/crypto/block_cipher/miniaes.pyi, sage-stubs/crypto/block_cipher/present.pyi, sage-stubs/crypto/block_cipher/sdes.pyi

- [ ] T271 Clear existing type and lint diagnostics in the listed sage-stubs/crypto/block_cipher stubs.

### Unit R272: T272
Paths: sage-stubs/crypto/mq/mpolynomialsystemgenerator.pyi, sage-stubs/crypto/mq/rijndael_gf.pyi, sage-stubs/crypto/mq/sbox.pyi, sage-stubs/crypto/mq/sr.pyi

- [ ] T272 Clear existing type and lint diagnostics in the listed sage-stubs/crypto/mq stubs.

### Unit R273: T273
Paths: sage-stubs/crypto/public_key/blum_goldwasser.pyi

- [ ] T273 Clear existing type and lint diagnostics in the listed sage-stubs/crypto/public_key stubs.

### Unit R274: T274
Paths: sage-stubs/crypto/public_key/key_exchange/finite_field_diffie_hellman.pyi, sage-stubs/crypto/public_key/key_exchange/key_exchange_base.pyi, sage-stubs/crypto/public_key/key_exchange/sidh.pyi

- [ ] T274 Clear existing type and lint diagnostics in the listed sage-stubs/crypto/public_key/key_exchange stubs.

### Unit R275: T275
Paths: sage-stubs/data_structures/binary_search.pyi, sage-stubs/data_structures/bitset.pyi, sage-stubs/data_structures/bitset_base.pyi, sage-stubs/data_structures/blas_dict.pyi, sage-stubs/data_structures/bounded_integer_sequences.pyi, sage-stubs/data_structures/mutable_poset.pyi, sage-stubs/data_structures/pairing_heap.pyi, sage-stubs/data_structures/stream.pyi

- [ ] T275 Clear existing type and lint diagnostics in the listed sage-stubs/data_structures stubs.

### Unit R276: T276
Paths: sage-stubs/databases/conway.pyi, sage-stubs/databases/cremona.pyi, sage-stubs/databases/cubic_hecke_db.pyi, sage-stubs/databases/cunningham_tables.pyi, sage-stubs/databases/db_class_polynomials.pyi, sage-stubs/databases/db_modular_polynomials.pyi, sage-stubs/databases/findstat.pyi, sage-stubs/databases/jones.pyi

- [ ] T276 Clear existing type and lint diagnostics in the listed sage-stubs/databases stubs.

### Unit R277: T277
Paths: sage-stubs/databases/knotinfo_db.pyi, sage-stubs/databases/odlyzko.pyi, sage-stubs/databases/oeis.pyi, sage-stubs/databases/sloane.pyi, sage-stubs/databases/sql_db.pyi, sage-stubs/databases/stein_watkins.pyi, sage-stubs/databases/symbolic_data.pyi

- [ ] T277 Clear existing type and lint diagnostics in the listed sage-stubs/databases stubs.

### Unit R278: T278
Paths: sage-stubs/doctest/__main__.pyi, sage-stubs/doctest/check_tolerance.pyi, sage-stubs/doctest/control.pyi, sage-stubs/doctest/external.pyi, sage-stubs/doctest/fixtures.pyi, sage-stubs/doctest/forker.pyi, sage-stubs/doctest/marked_output.pyi, sage-stubs/doctest/parsing.pyi

- [ ] T278 Clear existing type and lint diagnostics in the listed sage-stubs/doctest stubs.

### Unit R279: T279
Paths: sage-stubs/doctest/reporting.pyi, sage-stubs/doctest/rif_tol.pyi, sage-stubs/doctest/sources.pyi, sage-stubs/doctest/test.pyi, sage-stubs/doctest/util.pyi

- [ ] T279 Clear existing type and lint diagnostics in the listed sage-stubs/doctest stubs.

### Unit R280: T280
Paths: sage-stubs/dynamics/finite_dynamical_system.pyi, sage-stubs/dynamics/finite_dynamical_system_catalog.pyi

- [ ] T280 Clear existing type and lint diagnostics in the listed sage-stubs/dynamics stubs.

### Unit R281: T281
Paths: sage-stubs/dynamics/arithmetic_dynamics/affine_ds.pyi, sage-stubs/dynamics/arithmetic_dynamics/berkovich_ds.pyi, sage-stubs/dynamics/arithmetic_dynamics/dynamical_semigroup.pyi, sage-stubs/dynamics/arithmetic_dynamics/endPN_automorphism_group.pyi, sage-stubs/dynamics/arithmetic_dynamics/endPN_minimal_model.pyi, sage-stubs/dynamics/arithmetic_dynamics/generic_ds.pyi, sage-stubs/dynamics/arithmetic_dynamics/product_projective_ds.pyi, sage-stubs/dynamics/arithmetic_dynamics/projective_ds.pyi

- [ ] T281 Clear existing type and lint diagnostics in the listed sage-stubs/dynamics/arithmetic_dynamics stubs.

### Unit R282: T282
Paths: sage-stubs/dynamics/arithmetic_dynamics/projective_ds_helper.pyi, sage-stubs/dynamics/arithmetic_dynamics/wehlerK3.pyi

- [ ] T282 Clear existing type and lint diagnostics in the listed sage-stubs/dynamics/arithmetic_dynamics stubs.

### Unit R283: T283
Paths: sage-stubs/dynamics/cellular_automata/catalog.pyi, sage-stubs/dynamics/cellular_automata/elementary.pyi, sage-stubs/dynamics/cellular_automata/glca.pyi, sage-stubs/dynamics/cellular_automata/solitons.pyi

- [ ] T283 Clear existing type and lint diagnostics in the listed sage-stubs/dynamics/cellular_automata stubs.

### Unit R284: T284
Paths: sage-stubs/dynamics/complex_dynamics/mandel_julia.pyi, sage-stubs/dynamics/complex_dynamics/mandel_julia_helper.pyi

- [ ] T284 Clear existing type and lint diagnostics in the listed sage-stubs/dynamics/complex_dynamics stubs.

### Unit R285: T285
Paths: sage-stubs/ext/fast_callable.pyi, sage-stubs/ext/fast_eval.pyi, sage-stubs/ext/memory.pyi

- [ ] T285 Clear existing type and lint diagnostics in the listed sage-stubs/ext stubs.

### Unit R286: T286
Paths: sage-stubs/ext_data/nbconvert/postprocess.pyi

- [ ] T286 Clear existing type and lint diagnostics in the listed sage-stubs/ext_data/nbconvert stubs.

### Unit R287: T287
Paths: sage-stubs/features/bitness.pyi, sage-stubs/features/bliss.pyi, sage-stubs/features/brial.pyi, sage-stubs/features/build_feature.pyi, sage-stubs/features/cddlib.pyi, sage-stubs/features/coxeter3.pyi, sage-stubs/features/csdp.pyi, sage-stubs/features/cython.pyi

- [ ] T287 Clear existing type and lint diagnostics in the listed sage-stubs/features stubs.

### Unit R288: T288
Paths: sage-stubs/features/databases.pyi, sage-stubs/features/dot2tex.pyi, sage-stubs/features/dvipng.pyi, sage-stubs/features/ecm.pyi, sage-stubs/features/ffmpeg.pyi, sage-stubs/features/flatter.pyi, sage-stubs/features/four_ti_2.pyi, sage-stubs/features/fricas.pyi

- [ ] T288 Clear existing type and lint diagnostics in the listed sage-stubs/features stubs.

### Unit R289: T289
Paths: sage-stubs/features/gap.pyi, sage-stubs/features/gfan.pyi, sage-stubs/features/giac.pyi, sage-stubs/features/graph_generators.pyi, sage-stubs/features/graphviz.pyi, sage-stubs/features/igraph.pyi, sage-stubs/features/imagemagick.pyi, sage-stubs/features/info.pyi

- [ ] T289 Clear existing type and lint diagnostics in the listed sage-stubs/features stubs.

### Unit R290: T290
Paths: sage-stubs/features/interfaces.pyi, sage-stubs/features/internet.pyi, sage-stubs/features/jmol.pyi, sage-stubs/features/join_feature.pyi, sage-stubs/features/kenzo.pyi, sage-stubs/features/khoca.pyi, sage-stubs/features/latex.pyi, sage-stubs/features/latte.pyi

- [ ] T290 Clear existing type and lint diagnostics in the listed sage-stubs/features stubs.

### Unit R291: T291
Paths: sage-stubs/features/libhomfly.pyi, sage-stubs/features/lrs.pyi, sage-stubs/features/mcqd.pyi, sage-stubs/features/meataxe.pyi, sage-stubs/features/meson_editable.pyi, sage-stubs/features/mip_backends.pyi, sage-stubs/features/msolve.pyi, sage-stubs/features/nauty.pyi

- [ ] T291 Clear existing type and lint diagnostics in the listed sage-stubs/features stubs.

### Unit R292: T292
Paths: sage-stubs/features/normaliz.pyi, sage-stubs/features/palp.pyi, sage-stubs/features/pandoc.pyi, sage-stubs/features/phitigra.pyi, sage-stubs/features/pkg_systems.pyi, sage-stubs/features/polymake.pyi, sage-stubs/features/poppler.pyi, sage-stubs/features/rankwidth.pyi

- [ ] T292 Clear existing type and lint diagnostics in the listed sage-stubs/features stubs.

### Unit R293: T293
Paths: sage-stubs/features/rubiks.pyi, sage-stubs/features/sagemath.pyi, sage-stubs/features/sat.pyi, sage-stubs/features/singular.pyi, sage-stubs/features/sirocco.pyi, sage-stubs/features/sloane_database.pyi, sage-stubs/features/sphinx.pyi, sage-stubs/features/standard.pyi

- [ ] T293 Clear existing type and lint diagnostics in the listed sage-stubs/features stubs.

### Unit R294: T294
Paths: sage-stubs/features/symengine_py.pyi, sage-stubs/features/tdlib.pyi, sage-stubs/features/threejs.pyi, sage-stubs/features/topcom.pyi

- [ ] T294 Clear existing type and lint diagnostics in the listed sage-stubs/features stubs.

### Unit R295: T295
Paths: sage-stubs/functions/airy.pyi, sage-stubs/functions/bessel.pyi, sage-stubs/functions/gamma.pyi, sage-stubs/functions/hypergeometric.pyi, sage-stubs/functions/jacobi.pyi, sage-stubs/functions/log.pyi, sage-stubs/functions/min_max.pyi, sage-stubs/functions/orthogonal_polys.pyi

- [ ] T295 Clear existing type and lint diagnostics in the listed sage-stubs/functions stubs.

### Unit R296: T296
Paths: sage-stubs/functions/other.pyi, sage-stubs/functions/piecewise.pyi, sage-stubs/functions/prime_pi.pyi, sage-stubs/functions/special.pyi, sage-stubs/functions/spike_function.pyi, sage-stubs/functions/transcendental.pyi, sage-stubs/functions/wigner.pyi

- [ ] T296 Clear existing type and lint diagnostics in the listed sage-stubs/functions stubs.

### Unit R297: T297
Paths: sage-stubs/game_theory/catalog.pyi, sage-stubs/game_theory/catalog_normal_form_games.pyi, sage-stubs/game_theory/cooperative_game.pyi, sage-stubs/game_theory/matching_game.pyi, sage-stubs/game_theory/normal_form_game.pyi, sage-stubs/game_theory/parser.pyi

- [ ] T297 Clear existing type and lint diagnostics in the listed sage-stubs/game_theory stubs.

### Unit R298: T298
Paths: sage-stubs/games/hexad.pyi, sage-stubs/games/quantumino.pyi, sage-stubs/games/sudoku.pyi, sage-stubs/games/sudoku_backtrack.pyi

- [ ] T298 Clear existing type and lint diagnostics in the listed sage-stubs/games stubs.

### Unit R299: T299
Paths: sage-stubs/geometry/abc.pyi, sage-stubs/geometry/cone.pyi, sage-stubs/geometry/cone_catalog.pyi, sage-stubs/geometry/cone_critical_angles.pyi, sage-stubs/geometry/convex_set.pyi, sage-stubs/geometry/fan.pyi, sage-stubs/geometry/fan_isomorphism.pyi, sage-stubs/geometry/fan_morphism.pyi

- [ ] T299 Clear existing type and lint diagnostics in the listed sage-stubs/geometry stubs.

### Unit R300: T300
Paths: sage-stubs/geometry/hasse_diagram.pyi, sage-stubs/geometry/lattice_polytope.pyi, sage-stubs/geometry/linear_expression.pyi, sage-stubs/geometry/newton_polygon.pyi, sage-stubs/geometry/point_collection.pyi, sage-stubs/geometry/polyhedral_complex.pyi, sage-stubs/geometry/relative_interior.pyi, sage-stubs/geometry/ribbon_graph.pyi

- [ ] T300 Clear existing type and lint diagnostics in the listed sage-stubs/geometry stubs.

### Unit R301: T301
Paths: sage-stubs/geometry/toric_lattice.pyi, sage-stubs/geometry/toric_lattice_element.pyi, sage-stubs/geometry/toric_plotter.pyi

- [ ] T301 Clear existing type and lint diagnostics in the listed sage-stubs/geometry stubs.

### Unit R302: T302
Paths: sage-stubs/geometry/hyperbolic_space/hyperbolic_coercion.pyi, sage-stubs/geometry/hyperbolic_space/hyperbolic_geodesic.pyi, sage-stubs/geometry/hyperbolic_space/hyperbolic_interface.pyi, sage-stubs/geometry/hyperbolic_space/hyperbolic_isometry.pyi

- [ ] T302 Clear existing type and lint diagnostics in the listed sage-stubs/geometry/hyperbolic_space stubs.

### Unit R303: T303
Paths: sage-stubs/geometry/hyperplane_arrangement/hyperplane.pyi, sage-stubs/geometry/hyperplane_arrangement/library.pyi, sage-stubs/geometry/hyperplane_arrangement/ordered_arrangement.pyi, sage-stubs/geometry/hyperplane_arrangement/plot.pyi

- [ ] T303 Clear existing type and lint diagnostics in the listed sage-stubs/geometry/hyperplane_arrangement stubs.

### Unit R304: T304
Paths: sage-stubs/geometry/polyhedron/backend_cdd.pyi, sage-stubs/geometry/polyhedron/backend_cdd_rdf.pyi, sage-stubs/geometry/polyhedron/backend_field.pyi, sage-stubs/geometry/polyhedron/backend_normaliz.pyi, sage-stubs/geometry/polyhedron/backend_number_field.pyi, sage-stubs/geometry/polyhedron/backend_polymake.pyi, sage-stubs/geometry/polyhedron/backend_ppl.pyi, sage-stubs/geometry/polyhedron/base0.pyi

- [ ] T304 Clear existing type and lint diagnostics in the listed sage-stubs/geometry/polyhedron stubs.

### Unit R305: T305
Paths: sage-stubs/geometry/polyhedron/base1.pyi, sage-stubs/geometry/polyhedron/base2.pyi, sage-stubs/geometry/polyhedron/base3.pyi, sage-stubs/geometry/polyhedron/base4.pyi, sage-stubs/geometry/polyhedron/base5.pyi, sage-stubs/geometry/polyhedron/base6.pyi, sage-stubs/geometry/polyhedron/base7.pyi, sage-stubs/geometry/polyhedron/base_QQ.pyi

- [ ] T305 Clear existing type and lint diagnostics in the listed sage-stubs/geometry/polyhedron stubs.

### Unit R306: T306
Paths: sage-stubs/geometry/polyhedron/base_ZZ.pyi, sage-stubs/geometry/polyhedron/base_number_field.pyi, sage-stubs/geometry/polyhedron/cdd_file_format.pyi, sage-stubs/geometry/polyhedron/constructor.pyi, sage-stubs/geometry/polyhedron/double_description.pyi, sage-stubs/geometry/polyhedron/double_description_inhomogeneous.pyi, sage-stubs/geometry/polyhedron/face.pyi, sage-stubs/geometry/polyhedron/generating_function.pyi

- [ ] T306 Clear existing type and lint diagnostics in the listed sage-stubs/geometry/polyhedron stubs.

### Unit R307: T307
Paths: sage-stubs/geometry/polyhedron/lattice_euclidean_group_element.pyi, sage-stubs/geometry/polyhedron/library.pyi, sage-stubs/geometry/polyhedron/palp_database.pyi, sage-stubs/geometry/polyhedron/parent.pyi, sage-stubs/geometry/polyhedron/plot.pyi, sage-stubs/geometry/polyhedron/ppl_lattice_polygon.pyi, sage-stubs/geometry/polyhedron/ppl_lattice_polytope.pyi, sage-stubs/geometry/polyhedron/representation.pyi

- [ ] T307 Clear existing type and lint diagnostics in the listed sage-stubs/geometry/polyhedron stubs.

### Unit R308: T308
Paths: sage-stubs/geometry/polyhedron/combinatorial_polyhedron/base.pyi, sage-stubs/geometry/polyhedron/combinatorial_polyhedron/combinatorial_face.pyi, sage-stubs/geometry/polyhedron/combinatorial_polyhedron/conversions.pyi, sage-stubs/geometry/polyhedron/combinatorial_polyhedron/face_iterator.pyi, sage-stubs/geometry/polyhedron/combinatorial_polyhedron/polyhedron_face_lattice.pyi

- [ ] T308 Clear existing type and lint diagnostics in the listed sage-stubs/geometry/polyhedron/combinatorial_polyhedron stubs.

### Unit R309: T309
Paths: sage-stubs/geometry/polyhedron/modules/formal_polyhedra_module.pyi

- [ ] T309 Clear existing type and lint diagnostics in the listed sage-stubs/geometry/polyhedron/modules stubs.

### Unit R310: T310
Paths: sage-stubs/geometry/riemannian_manifolds/parametrized_surface3d.pyi, sage-stubs/geometry/riemannian_manifolds/surface3d_generators.pyi

- [ ] T310 Clear existing type and lint diagnostics in the listed sage-stubs/geometry/riemannian_manifolds stubs.

### Unit R311: T311
Paths: sage-stubs/geometry/triangulation/point_configuration.pyi

- [ ] T311 Clear existing type and lint diagnostics in the listed sage-stubs/geometry/triangulation stubs.

### Unit R312: T312
Paths: sage-stubs/graphs/asteroidal_triples.pyi, sage-stubs/graphs/bipartite_graph.pyi, sage-stubs/graphs/centrality.pyi, sage-stubs/graphs/chrompoly.pyi, sage-stubs/graphs/cliquer.pyi, sage-stubs/graphs/cographs.pyi, sage-stubs/graphs/comparability.pyi, sage-stubs/graphs/connectivity.pyi

- [ ] T312 Clear existing type and lint diagnostics in the listed sage-stubs/graphs stubs.

### Unit R313: T313
Paths: sage-stubs/graphs/convexity_properties.pyi, sage-stubs/graphs/cycle_enumeration.pyi, sage-stubs/graphs/digraph_generators.pyi, sage-stubs/graphs/distances_all_pairs.pyi, sage-stubs/graphs/domination.pyi, sage-stubs/graphs/generic_graph_pyx.pyi, sage-stubs/graphs/genus.pyi, sage-stubs/graphs/graph_coloring.pyi

- [ ] T313 Clear existing type and lint diagnostics in the listed sage-stubs/graphs stubs.

### Unit R314: T314
Paths: sage-stubs/graphs/graph_database.pyi, sage-stubs/graphs/graph_input.pyi, sage-stubs/graphs/graph_latex.pyi, sage-stubs/graphs/graph_list.pyi, sage-stubs/graphs/graph_plot.pyi, sage-stubs/graphs/graph_plot_js.pyi, sage-stubs/graphs/hyperbolicity.pyi, sage-stubs/graphs/hypergraph_generators.pyi

- [ ] T314 Clear existing type and lint diagnostics in the listed sage-stubs/graphs stubs.

### Unit R315: T315
Paths: sage-stubs/graphs/isgci.pyi, sage-stubs/graphs/line_graph.pyi, sage-stubs/graphs/matching.pyi, sage-stubs/graphs/matching_covered_graph.pyi, sage-stubs/graphs/matchpoly.pyi, sage-stubs/graphs/morphisms.pyi, sage-stubs/graphs/orientations.pyi, sage-stubs/graphs/partial_cube.pyi

- [ ] T315 Clear existing type and lint diagnostics in the listed sage-stubs/graphs stubs.

### Unit R316: T316
Paths: sage-stubs/graphs/path_enumeration.pyi, sage-stubs/graphs/planarity.pyi, sage-stubs/graphs/pq_trees.pyi, sage-stubs/graphs/print_graphs.pyi, sage-stubs/graphs/schnyder.pyi, sage-stubs/graphs/spanning_tree.pyi, sage-stubs/graphs/strongly_regular_db.pyi, sage-stubs/graphs/traversals.pyi

- [ ] T316 Clear existing type and lint diagnostics in the listed sage-stubs/graphs stubs.

### Unit R317: T317
Paths: sage-stubs/graphs/tutte_polynomial.pyi, sage-stubs/graphs/weakly_chordal.pyi

- [ ] T317 Clear existing type and lint diagnostics in the listed sage-stubs/graphs stubs.

### Unit R318: T318
Paths: sage-stubs/graphs/base/boost_graph.pyi, sage-stubs/graphs/base/c_graph.pyi, sage-stubs/graphs/base/dense_graph.pyi, sage-stubs/graphs/base/graph_backends.pyi, sage-stubs/graphs/base/sparse_graph.pyi, sage-stubs/graphs/base/static_dense_graph.pyi, sage-stubs/graphs/base/static_sparse_backend.pyi, sage-stubs/graphs/base/static_sparse_graph.pyi

- [ ] T318 Clear existing type and lint diagnostics in the listed sage-stubs/graphs/base stubs.

### Unit R319: T319
Paths: sage-stubs/graphs/generators/basic.pyi, sage-stubs/graphs/generators/chessboard.pyi, sage-stubs/graphs/generators/classical_geometries.pyi, sage-stubs/graphs/generators/degree_sequence.pyi, sage-stubs/graphs/generators/distance_regular.pyi, sage-stubs/graphs/generators/families.pyi, sage-stubs/graphs/generators/intersection.pyi, sage-stubs/graphs/generators/luw_graphs.pyi

- [ ] T319 Clear existing type and lint diagnostics in the listed sage-stubs/graphs/generators stubs.

### Unit R320: T320
Paths: sage-stubs/graphs/generators/random.pyi, sage-stubs/graphs/generators/smallgraphs.pyi, sage-stubs/graphs/generators/trees.pyi, sage-stubs/graphs/generators/world_map.pyi

- [ ] T320 Clear existing type and lint diagnostics in the listed sage-stubs/graphs/generators stubs.

### Unit R321: T321
Paths: sage-stubs/graphs/graph_decompositions/clique_separators.pyi, sage-stubs/graphs/graph_decompositions/cutwidth.pyi, sage-stubs/graphs/graph_decompositions/graph_products.pyi, sage-stubs/graphs/graph_decompositions/modular_decomposition.pyi, sage-stubs/graphs/graph_decompositions/rankwidth.pyi, sage-stubs/graphs/graph_decompositions/slice_decomposition.pyi, sage-stubs/graphs/graph_decompositions/tdlib.pyi, sage-stubs/graphs/graph_decompositions/tree_decomposition.pyi

- [ ] T321 Clear existing type and lint diagnostics in the listed sage-stubs/graphs/graph_decompositions stubs.

### Unit R322: T322
Paths: sage-stubs/graphs/graph_decompositions/vertex_separation.pyi

- [ ] T322 Clear existing type and lint diagnostics in the listed sage-stubs/graphs/graph_decompositions stubs.

### Unit R323: T323
Paths: sage-stubs/groups/artin.pyi, sage-stubs/groups/braid.pyi, sage-stubs/groups/cactus_group.pyi, sage-stubs/groups/class_function.pyi, sage-stubs/groups/cubic_braid.pyi, sage-stubs/groups/finitely_presented.pyi, sage-stubs/groups/finitely_presented_catalog.pyi, sage-stubs/groups/finitely_presented_named.pyi

- [ ] T323 Clear existing type and lint diagnostics in the listed sage-stubs/groups stubs.

### Unit R324: T324
Paths: sage-stubs/groups/free_group.pyi, sage-stubs/groups/galois_group.pyi, sage-stubs/groups/galois_group_perm.pyi, sage-stubs/groups/generic.pyi, sage-stubs/groups/group_exp.pyi, sage-stubs/groups/group_semidirect_product.pyi, sage-stubs/groups/groups_catalog.pyi, sage-stubs/groups/indexed_free_group.pyi

- [ ] T324 Clear existing type and lint diagnostics in the listed sage-stubs/groups stubs.

### Unit R325: T325
Paths: sage-stubs/groups/kernel_subgroup.pyi, sage-stubs/groups/libgap_group.pyi, sage-stubs/groups/libgap_morphism.pyi, sage-stubs/groups/raag.pyi, sage-stubs/groups/symmetric_group_algebra.pyi

- [ ] T325 Clear existing type and lint diagnostics in the listed sage-stubs/groups stubs.

### Unit R326: T326
Paths: sage-stubs/groups/abelian_gps/abelian_group.pyi, sage-stubs/groups/abelian_gps/abelian_group_element.pyi, sage-stubs/groups/abelian_gps/abelian_group_gap.pyi, sage-stubs/groups/abelian_gps/abelian_group_morphism.pyi, sage-stubs/groups/abelian_gps/dual_abelian_group.pyi, sage-stubs/groups/abelian_gps/element_base.pyi

- [ ] T326 Clear existing type and lint diagnostics in the listed sage-stubs/groups/abelian_gps stubs.

### Unit R327: T327
Paths: sage-stubs/groups/additive_abelian/additive_abelian_group.pyi, sage-stubs/groups/additive_abelian/additive_abelian_wrapper.pyi, sage-stubs/groups/additive_abelian/qmodnz.pyi

- [ ] T327 Clear existing type and lint diagnostics in the listed sage-stubs/groups/additive_abelian stubs.

### Unit R328: T328
Paths: sage-stubs/groups/affine_gps/affine_group.pyi, sage-stubs/groups/affine_gps/catalog.pyi, sage-stubs/groups/affine_gps/euclidean_group.pyi, sage-stubs/groups/affine_gps/group_element.pyi

- [ ] T328 Clear existing type and lint diagnostics in the listed sage-stubs/groups/affine_gps stubs.

### Unit R329: T329
Paths: sage-stubs/groups/lie_gps/catalog.pyi, sage-stubs/groups/lie_gps/nilpotent_lie_group.pyi

- [ ] T329 Clear existing type and lint diagnostics in the listed sage-stubs/groups/lie_gps stubs.

### Unit R330: T330
Paths: sage-stubs/groups/matrix_gps/binary_dihedral.pyi, sage-stubs/groups/matrix_gps/catalog.pyi, sage-stubs/groups/matrix_gps/coxeter_group.pyi, sage-stubs/groups/matrix_gps/finitely_generated.pyi, sage-stubs/groups/matrix_gps/finitely_generated_gap.pyi, sage-stubs/groups/matrix_gps/group_element.pyi, sage-stubs/groups/matrix_gps/heisenberg.pyi, sage-stubs/groups/matrix_gps/linear.pyi

- [ ] T330 Clear existing type and lint diagnostics in the listed sage-stubs/groups/matrix_gps stubs.

### Unit R331: T331
Paths: sage-stubs/groups/matrix_gps/linear_gap.pyi, sage-stubs/groups/matrix_gps/matrix_group.pyi, sage-stubs/groups/matrix_gps/named_group.pyi, sage-stubs/groups/matrix_gps/named_group_gap.pyi, sage-stubs/groups/matrix_gps/orthogonal.pyi, sage-stubs/groups/matrix_gps/orthogonal_gap.pyi, sage-stubs/groups/matrix_gps/pickling_overrides.pyi, sage-stubs/groups/matrix_gps/symplectic.pyi

- [ ] T331 Clear existing type and lint diagnostics in the listed sage-stubs/groups/matrix_gps stubs.

### Unit R332: T332
Paths: sage-stubs/groups/matrix_gps/symplectic_gap.pyi, sage-stubs/groups/matrix_gps/unitary.pyi, sage-stubs/groups/matrix_gps/unitary_gap.pyi

- [ ] T332 Clear existing type and lint diagnostics in the listed sage-stubs/groups/matrix_gps stubs.

### Unit R333: T333
Paths: sage-stubs/groups/misc_gps/argument_groups.pyi, sage-stubs/groups/misc_gps/imaginary_groups.pyi, sage-stubs/groups/misc_gps/misc_groups.pyi, sage-stubs/groups/misc_gps/misc_groups_catalog.pyi

- [ ] T333 Clear existing type and lint diagnostics in the listed sage-stubs/groups/misc_gps stubs.

### Unit R334: T334
Paths: sage-stubs/groups/perm_gps/constructor.pyi, sage-stubs/groups/perm_gps/cubegroup.pyi, sage-stubs/groups/perm_gps/permgroup.pyi, sage-stubs/groups/perm_gps/permgroup_morphism.pyi, sage-stubs/groups/perm_gps/permgroup_named.pyi, sage-stubs/groups/perm_gps/permutation_groups_catalog.pyi, sage-stubs/groups/perm_gps/symgp_conjugacy_class.pyi

- [ ] T334 Clear existing type and lint diagnostics in the listed sage-stubs/groups/perm_gps stubs.

### Unit R335: T335
Paths: sage-stubs/groups/perm_gps/partn_ref/automorphism_group_canonical_label.pyi, sage-stubs/groups/perm_gps/partn_ref/canonical_augmentation.pyi, sage-stubs/groups/perm_gps/partn_ref/data_structures.pyi, sage-stubs/groups/perm_gps/partn_ref/double_coset.pyi, sage-stubs/groups/perm_gps/partn_ref/refinement_binary.pyi, sage-stubs/groups/perm_gps/partn_ref/refinement_graphs.pyi, sage-stubs/groups/perm_gps/partn_ref/refinement_lists.pyi, sage-stubs/groups/perm_gps/partn_ref/refinement_matrices.pyi

- [ ] T335 Clear existing type and lint diagnostics in the listed sage-stubs/groups/perm_gps/partn_ref stubs.

### Unit R336: T336
Paths: sage-stubs/groups/perm_gps/partn_ref/refinement_python.pyi, sage-stubs/groups/perm_gps/partn_ref/refinement_sets.pyi

- [ ] T336 Clear existing type and lint diagnostics in the listed sage-stubs/groups/perm_gps/partn_ref stubs.

### Unit R337: T337
Paths: sage-stubs/groups/perm_gps/partn_ref2/refinement_generic.pyi

- [ ] T337 Clear existing type and lint diagnostics in the listed sage-stubs/groups/perm_gps/partn_ref2 stubs.

### Unit R338: T338
Paths: sage-stubs/groups/semimonomial_transformations/semimonomial_transformation.pyi, sage-stubs/groups/semimonomial_transformations/semimonomial_transformation_group.pyi

- [ ] T338 Clear existing type and lint diagnostics in the listed sage-stubs/groups/semimonomial_transformations stubs.

### Unit R339: T339
Paths: sage-stubs/homology/algebraic_topological_model.pyi, sage-stubs/homology/chain_complex.pyi, sage-stubs/homology/chain_complex_homspace.pyi, sage-stubs/homology/chain_complex_morphism.pyi, sage-stubs/homology/chain_homotopy.pyi, sage-stubs/homology/chains.pyi, sage-stubs/homology/free_resolution.pyi, sage-stubs/homology/graded_resolution.pyi

- [ ] T339 Clear existing type and lint diagnostics in the listed sage-stubs/homology stubs.

### Unit R340: T340
Paths: sage-stubs/homology/hochschild_complex.pyi, sage-stubs/homology/homology_group.pyi, sage-stubs/homology/homology_morphism.pyi, sage-stubs/homology/homology_vector_space_with_basis.pyi, sage-stubs/homology/koszul_complex.pyi, sage-stubs/homology/matrix_utils.pyi

- [ ] T340 Clear existing type and lint diagnostics in the listed sage-stubs/homology stubs.

### Unit R341: T341
Paths: sage-stubs/interacts/algebra.pyi, sage-stubs/interacts/calculus.pyi, sage-stubs/interacts/fractals.pyi, sage-stubs/interacts/geometry.pyi, sage-stubs/interacts/library.pyi, sage-stubs/interacts/library_cython.pyi, sage-stubs/interacts/statistics.pyi

- [ ] T341 Clear existing type and lint diagnostics in the listed sage-stubs/interacts stubs.

### Unit R342: T342
Paths: sage-stubs/interfaces/axiom.pyi, sage-stubs/interfaces/ecm.pyi, sage-stubs/interfaces/four_ti_2.pyi, sage-stubs/interfaces/fricas.pyi, sage-stubs/interfaces/fricas_translator.pyi, sage-stubs/interfaces/frobby.pyi, sage-stubs/interfaces/gap.pyi, sage-stubs/interfaces/gap3.pyi

- [ ] T342 Clear existing type and lint diagnostics in the listed sage-stubs/interfaces stubs.

### Unit R343: T343
Paths: sage-stubs/interfaces/gap_workspace.pyi, sage-stubs/interfaces/genus2reduction.pyi, sage-stubs/interfaces/gfan.pyi, sage-stubs/interfaces/giac.pyi, sage-stubs/interfaces/gnuplot.pyi, sage-stubs/interfaces/gp.pyi, sage-stubs/interfaces/jmoldata.pyi, sage-stubs/interfaces/kash.pyi

- [ ] T343 Clear existing type and lint diagnostics in the listed sage-stubs/interfaces stubs.

### Unit R344: T344
Paths: sage-stubs/interfaces/kenzo.pyi, sage-stubs/interfaces/khoca.pyi, sage-stubs/interfaces/latte.pyi, sage-stubs/interfaces/lie.pyi, sage-stubs/interfaces/lisp.pyi, sage-stubs/interfaces/macaulay2.pyi, sage-stubs/interfaces/magma.pyi, sage-stubs/interfaces/magma_free.pyi

- [ ] T344 Clear existing type and lint diagnostics in the listed sage-stubs/interfaces stubs.

### Unit R345: T345
Paths: sage-stubs/interfaces/maple.pyi, sage-stubs/interfaces/mathematica.pyi, sage-stubs/interfaces/mathics.pyi, sage-stubs/interfaces/matlab.pyi, sage-stubs/interfaces/maxima.pyi, sage-stubs/interfaces/maxima_abstract.pyi, sage-stubs/interfaces/maxima_lib.pyi, sage-stubs/interfaces/mupad.pyi

- [ ] T345 Clear existing type and lint diagnostics in the listed sage-stubs/interfaces stubs.

### Unit R346: T346
Paths: sage-stubs/interfaces/mwrank.pyi, sage-stubs/interfaces/octave.pyi, sage-stubs/interfaces/phc.pyi, sage-stubs/interfaces/polymake.pyi, sage-stubs/interfaces/povray.pyi, sage-stubs/interfaces/process.pyi, sage-stubs/interfaces/psage.pyi, sage-stubs/interfaces/qepcad.pyi

- [ ] T346 Clear existing type and lint diagnostics in the listed sage-stubs/interfaces stubs.

### Unit R347: T347
Paths: sage-stubs/interfaces/quit.pyi, sage-stubs/interfaces/r.pyi, sage-stubs/interfaces/read_data.pyi, sage-stubs/interfaces/regina.pyi, sage-stubs/interfaces/rubik.pyi, sage-stubs/interfaces/sage0.pyi, sage-stubs/interfaces/sagespawn.pyi, sage-stubs/interfaces/scilab.pyi

- [ ] T347 Clear existing type and lint diagnostics in the listed sage-stubs/interfaces stubs.

### Unit R348: T348
Paths: sage-stubs/interfaces/singular.pyi, sage-stubs/interfaces/sympy.pyi, sage-stubs/interfaces/sympy_wrapper.pyi, sage-stubs/interfaces/tachyon.pyi, sage-stubs/interfaces/tides.pyi

- [ ] T348 Clear existing type and lint diagnostics in the listed sage-stubs/interfaces stubs.

### Unit R349: T349
Paths: sage-stubs/knots/free_knotinfo_monoid.pyi, sage-stubs/knots/gauss_code.pyi, sage-stubs/knots/knot.pyi, sage-stubs/knots/knotinfo.pyi, sage-stubs/knots/link.pyi

- [ ] T349 Clear existing type and lint diagnostics in the listed sage-stubs/knots stubs.

### Unit R350: T350
Paths: sage-stubs/lfunctions/dokchitser.pyi, sage-stubs/lfunctions/lcalc.pyi, sage-stubs/lfunctions/pari.pyi, sage-stubs/lfunctions/sympow.pyi, sage-stubs/lfunctions/zero_sums.pyi

- [ ] T350 Clear existing type and lint diagnostics in the listed sage-stubs/lfunctions stubs.

### Unit R351: T351
Paths: sage-stubs/libs/braiding.pyi, sage-stubs/libs/ecl.pyi, sage-stubs/libs/homfly.pyi, sage-stubs/libs/libecm.pyi, sage-stubs/libs/meataxe.pyi, sage-stubs/libs/sirocco.pyi

- [ ] T351 Clear existing type and lint diagnostics in the listed sage-stubs/libs stubs.

### Unit R352: T352
Paths: sage-stubs/libs/arb/arith.pyi

- [ ] T352 Clear existing type and lint diagnostics in the listed sage-stubs/libs/arb stubs.

### Unit R353: T353
Paths: sage-stubs/libs/coxeter3/coxeter.pyi, sage-stubs/libs/coxeter3/coxeter_group.pyi

- [ ] T353 Clear existing type and lint diagnostics in the listed sage-stubs/libs/coxeter3 stubs.

### Unit R354: T354
Paths: sage-stubs/libs/eclib/constructor.pyi, sage-stubs/libs/eclib/homspace.pyi, sage-stubs/libs/eclib/interface.pyi, sage-stubs/libs/eclib/mat.pyi, sage-stubs/libs/eclib/mwrank.pyi, sage-stubs/libs/eclib/newforms.pyi

- [ ] T354 Clear existing type and lint diagnostics in the listed sage-stubs/libs/eclib stubs.

### Unit R355: T355
Paths: sage-stubs/libs/flint/arith.pyi, sage-stubs/libs/flint/arith_sage.pyi, sage-stubs/libs/flint/flint_sage.pyi, sage-stubs/libs/flint/fmpq_poly_sage.pyi, sage-stubs/libs/flint/fmpz_factor_sage.pyi, sage-stubs/libs/flint/fmpz_poly.pyi, sage-stubs/libs/flint/fmpz_poly_sage.pyi, sage-stubs/libs/flint/qsieve.pyi

- [ ] T355 Clear existing type and lint diagnostics in the listed sage-stubs/libs/flint stubs.

### Unit R356: T356
Paths: sage-stubs/libs/flint/qsieve_sage.pyi, sage-stubs/libs/flint/ulong_extras.pyi, sage-stubs/libs/flint/ulong_extras_sage.pyi

- [ ] T356 Clear existing type and lint diagnostics in the listed sage-stubs/libs/flint stubs.

### Unit R357: T357
Paths: sage-stubs/libs/gap/all_documented_functions.pyi, sage-stubs/libs/gap/assigned_names.pyi, sage-stubs/libs/gap/context_managers.pyi, sage-stubs/libs/gap/gap_functions.pyi, sage-stubs/libs/gap/gap_globals.pyi, sage-stubs/libs/gap/libgap.pyi, sage-stubs/libs/gap/operations.pyi, sage-stubs/libs/gap/saved_workspace.pyi

- [ ] T357 Clear existing type and lint diagnostics in the listed sage-stubs/libs/gap stubs.

### Unit R358: T358
Paths: sage-stubs/libs/gap/util.pyi

- [ ] T358 Clear existing type and lint diagnostics in the listed sage-stubs/libs/gap stubs.

### Unit R359: T359
Paths: sage-stubs/libs/giac/giac.pyi

- [ ] T359 Clear existing type and lint diagnostics in the listed sage-stubs/libs/giac stubs.

### Unit R360: T360
Paths: sage-stubs/libs/gmp/pylong.pyi

- [ ] T360 Clear existing type and lint diagnostics in the listed sage-stubs/libs/gmp stubs.

### Unit R361: T361
Paths: sage-stubs/libs/gsl/array.pyi

- [ ] T361 Clear existing type and lint diagnostics in the listed sage-stubs/libs/gsl stubs.

### Unit R362: T362
Paths: sage-stubs/libs/lcalc/lcalc_Lfunction.pyi

- [ ] T362 Clear existing type and lint diagnostics in the listed sage-stubs/libs/lcalc stubs.

### Unit R363: T363
Paths: sage-stubs/libs/linbox/linbox_flint_interface.pyi

- [ ] T363 Clear existing type and lint diagnostics in the listed sage-stubs/libs/linbox stubs.

### Unit R364: T364
Paths: sage-stubs/libs/lrcalc/lrcalc.pyi

- [ ] T364 Clear existing type and lint diagnostics in the listed sage-stubs/libs/lrcalc stubs.

### Unit R365: T365
Paths: sage-stubs/libs/mpmath/utils.pyi

- [ ] T365 Clear existing type and lint diagnostics in the listed sage-stubs/libs/mpmath stubs.

### Unit R366: T366
Paths: sage-stubs/libs/ntl/convert.pyi, sage-stubs/libs/ntl/error.pyi, sage-stubs/libs/ntl/ntl_GF2.pyi, sage-stubs/libs/ntl/ntl_GF2E.pyi, sage-stubs/libs/ntl/ntl_GF2EContext.pyi, sage-stubs/libs/ntl/ntl_GF2EX.pyi, sage-stubs/libs/ntl/ntl_GF2X.pyi, sage-stubs/libs/ntl/ntl_ZZ.pyi

- [ ] T366 Clear existing type and lint diagnostics in the listed sage-stubs/libs/ntl stubs.

### Unit R367: T367
Paths: sage-stubs/libs/ntl/ntl_ZZX.pyi, sage-stubs/libs/ntl/ntl_ZZ_p.pyi, sage-stubs/libs/ntl/ntl_ZZ_pContext.pyi, sage-stubs/libs/ntl/ntl_ZZ_pE.pyi, sage-stubs/libs/ntl/ntl_ZZ_pEContext.pyi, sage-stubs/libs/ntl/ntl_ZZ_pEX.pyi, sage-stubs/libs/ntl/ntl_ZZ_pX.pyi, sage-stubs/libs/ntl/ntl_lzz_p.pyi

- [ ] T367 Clear existing type and lint diagnostics in the listed sage-stubs/libs/ntl stubs.

### Unit R368: T368
Paths: sage-stubs/libs/ntl/ntl_lzz_pContext.pyi, sage-stubs/libs/ntl/ntl_lzz_pX.pyi, sage-stubs/libs/ntl/ntl_mat_GF2.pyi, sage-stubs/libs/ntl/ntl_mat_GF2E.pyi, sage-stubs/libs/ntl/ntl_mat_ZZ.pyi

- [ ] T368 Clear existing type and lint diagnostics in the listed sage-stubs/libs/ntl stubs.

### Unit R369: T369
Paths: sage-stubs/libs/pari/convert_flint.pyi, sage-stubs/libs/pari/convert_gmp.pyi, sage-stubs/libs/pari/convert_sage.pyi, sage-stubs/libs/pari/convert_sage_complex_double.pyi, sage-stubs/libs/pari/convert_sage_matrix.pyi, sage-stubs/libs/pari/convert_sage_real_double.pyi, sage-stubs/libs/pari/convert_sage_real_mpfr.pyi, sage-stubs/libs/pari/misc.pyi

- [ ] T369 Clear existing type and lint diagnostics in the listed sage-stubs/libs/pari stubs.

### Unit R370: T370
Paths: sage-stubs/libs/singular/function.pyi, sage-stubs/libs/singular/function_factory.pyi, sage-stubs/libs/singular/groebner_strategy.pyi, sage-stubs/libs/singular/option.pyi, sage-stubs/libs/singular/polynomial.pyi, sage-stubs/libs/singular/ring.pyi, sage-stubs/libs/singular/singular.pyi, sage-stubs/libs/singular/standard_options.pyi

- [ ] T370 Clear existing type and lint diagnostics in the listed sage-stubs/libs/singular stubs.

### Unit R371: T371
Paths: sage-stubs/libs/symmetrica/symmetrica.pyi

- [ ] T371 Clear existing type and lint diagnostics in the listed sage-stubs/libs/symmetrica stubs.

### Unit R372: T372
Paths: sage-stubs/logic/booleval.pyi, sage-stubs/logic/boolformula.pyi, sage-stubs/logic/logic.pyi, sage-stubs/logic/logicparser.pyi, sage-stubs/logic/logictable.pyi, sage-stubs/logic/propcalc.pyi

- [ ] T372 Clear existing type and lint diagnostics in the listed sage-stubs/logic stubs.

### Unit R373: T373
Paths: sage-stubs/manifolds/calculus_method.pyi, sage-stubs/manifolds/catalog.pyi, sage-stubs/manifolds/chart.pyi, sage-stubs/manifolds/chart_func.pyi, sage-stubs/manifolds/continuous_map.pyi, sage-stubs/manifolds/continuous_map_image.pyi, sage-stubs/manifolds/family.pyi, sage-stubs/manifolds/local_frame.pyi

- [ ] T373 Clear existing type and lint diagnostics in the listed sage-stubs/manifolds stubs.

### Unit R374: T374
Paths: sage-stubs/manifolds/manifold.pyi, sage-stubs/manifolds/manifold_homset.pyi, sage-stubs/manifolds/operators.pyi, sage-stubs/manifolds/point.pyi, sage-stubs/manifolds/scalarfield.pyi, sage-stubs/manifolds/scalarfield_algebra.pyi, sage-stubs/manifolds/section.pyi, sage-stubs/manifolds/section_module.pyi

- [ ] T374 Clear existing type and lint diagnostics in the listed sage-stubs/manifolds stubs.

### Unit R375: T375
Paths: sage-stubs/manifolds/structure.pyi, sage-stubs/manifolds/subset.pyi, sage-stubs/manifolds/topological_submanifold.pyi, sage-stubs/manifolds/trivialization.pyi, sage-stubs/manifolds/utilities.pyi, sage-stubs/manifolds/vector_bundle_fiber.pyi, sage-stubs/manifolds/vector_bundle_fiber_element.pyi

- [ ] T375 Clear existing type and lint diagnostics in the listed sage-stubs/manifolds stubs.

### Unit R376: T376
Paths: sage-stubs/manifolds/differentiable/affine_connection.pyi, sage-stubs/manifolds/differentiable/automorphismfield.pyi, sage-stubs/manifolds/differentiable/automorphismfield_group.pyi, sage-stubs/manifolds/differentiable/bundle_connection.pyi, sage-stubs/manifolds/differentiable/characteristic_cohomology_class.pyi, sage-stubs/manifolds/differentiable/chart.pyi, sage-stubs/manifolds/differentiable/curve.pyi, sage-stubs/manifolds/differentiable/de_rham_cohomology.pyi

- [ ] T376 Clear existing type and lint diagnostics in the listed sage-stubs/manifolds/differentiable stubs.

### Unit R377: T377
Paths: sage-stubs/manifolds/differentiable/degenerate.pyi, sage-stubs/manifolds/differentiable/degenerate_submanifold.pyi, sage-stubs/manifolds/differentiable/diff_form.pyi, sage-stubs/manifolds/differentiable/diff_form_module.pyi, sage-stubs/manifolds/differentiable/diff_map.pyi, sage-stubs/manifolds/differentiable/differentiable_submanifold.pyi, sage-stubs/manifolds/differentiable/integrated_curve.pyi, sage-stubs/manifolds/differentiable/levi_civita_connection.pyi

- [ ] T377 Clear existing type and lint diagnostics in the listed sage-stubs/manifolds/differentiable stubs.

### Unit R378: T378
Paths: sage-stubs/manifolds/differentiable/manifold.pyi, sage-stubs/manifolds/differentiable/manifold_homset.pyi, sage-stubs/manifolds/differentiable/metric.pyi, sage-stubs/manifolds/differentiable/mixed_form.pyi, sage-stubs/manifolds/differentiable/mixed_form_algebra.pyi, sage-stubs/manifolds/differentiable/multivector_module.pyi, sage-stubs/manifolds/differentiable/multivectorfield.pyi, sage-stubs/manifolds/differentiable/poisson_tensor.pyi

- [ ] T378 Clear existing type and lint diagnostics in the listed sage-stubs/manifolds/differentiable stubs.

### Unit R379: T379
Paths: sage-stubs/manifolds/differentiable/pseudo_riemannian.pyi, sage-stubs/manifolds/differentiable/pseudo_riemannian_submanifold.pyi, sage-stubs/manifolds/differentiable/scalarfield.pyi, sage-stubs/manifolds/differentiable/scalarfield_algebra.pyi, sage-stubs/manifolds/differentiable/symplectic_form.pyi, sage-stubs/manifolds/differentiable/tangent_space.pyi, sage-stubs/manifolds/differentiable/tangent_vector.pyi, sage-stubs/manifolds/differentiable/tensorfield.pyi

- [ ] T379 Clear existing type and lint diagnostics in the listed sage-stubs/manifolds/differentiable stubs.

### Unit R380: T380
Paths: sage-stubs/manifolds/differentiable/tensorfield_module.pyi, sage-stubs/manifolds/differentiable/tensorfield_paral.pyi, sage-stubs/manifolds/differentiable/vector_bundle.pyi, sage-stubs/manifolds/differentiable/vectorfield.pyi, sage-stubs/manifolds/differentiable/vectorfield_module.pyi, sage-stubs/manifolds/differentiable/vectorframe.pyi

- [ ] T380 Clear existing type and lint diagnostics in the listed sage-stubs/manifolds/differentiable stubs.

### Unit R381: T381
Paths: sage-stubs/manifolds/differentiable/examples/euclidean.pyi, sage-stubs/manifolds/differentiable/examples/real_line.pyi, sage-stubs/manifolds/differentiable/examples/sphere.pyi, sage-stubs/manifolds/differentiable/examples/symplectic_space.pyi

- [ ] T381 Clear existing type and lint diagnostics in the listed sage-stubs/manifolds/differentiable/examples stubs.

### Unit R382: T382
Paths: sage-stubs/manifolds/subsets/closure.pyi

- [ ] T382 Clear existing type and lint diagnostics in the listed sage-stubs/manifolds/subsets stubs.

### Unit R383: T383
Paths: sage-stubs/matroids/basis_exchange_matroid.pyi, sage-stubs/matroids/basis_matroid.pyi, sage-stubs/matroids/chow_ring.pyi, sage-stubs/matroids/chow_ring_ideal.pyi, sage-stubs/matroids/circuit_closures_matroid.pyi, sage-stubs/matroids/circuits_matroid.pyi, sage-stubs/matroids/constructor.pyi, sage-stubs/matroids/database_matroids.pyi

- [ ] T383 Clear existing type and lint diagnostics in the listed sage-stubs/matroids stubs.

### Unit R384: T384
Paths: sage-stubs/matroids/dual_matroid.pyi, sage-stubs/matroids/extension.pyi, sage-stubs/matroids/flats_matroid.pyi, sage-stubs/matroids/gammoid.pyi, sage-stubs/matroids/graphic_matroid.pyi, sage-stubs/matroids/linear_matroid.pyi, sage-stubs/matroids/matroid.pyi, sage-stubs/matroids/matroids_plot_helpers.pyi

- [ ] T384 Clear existing type and lint diagnostics in the listed sage-stubs/matroids stubs.

### Unit R385: T385
Paths: sage-stubs/matroids/minor_matroid.pyi, sage-stubs/matroids/set_system.pyi, sage-stubs/matroids/transversal_matroid.pyi, sage-stubs/matroids/union_matroid.pyi, sage-stubs/matroids/unpickling.pyi, sage-stubs/matroids/utilities.pyi

- [ ] T385 Clear existing type and lint diagnostics in the listed sage-stubs/matroids stubs.

### Unit R386: T386
Paths: sage-stubs/misc/banner.pyi, sage-stubs/misc/benchmark.pyi, sage-stubs/misc/bindable_class.pyi, sage-stubs/misc/c3.pyi, sage-stubs/misc/c3_controlled.pyi, sage-stubs/misc/cachefunc.pyi, sage-stubs/misc/call.pyi, sage-stubs/misc/citation.pyi

- [ ] T386 Clear existing type and lint diagnostics in the listed sage-stubs/misc stubs.

### Unit R387: T387
Paths: sage-stubs/misc/classgraph.pyi, sage-stubs/misc/compat.pyi, sage-stubs/misc/converting_dict.pyi, sage-stubs/misc/copying.pyi, sage-stubs/misc/cython.pyi, sage-stubs/misc/decorators.pyi, sage-stubs/misc/dev_tools.pyi, sage-stubs/misc/edit_module.pyi

- [ ] T387 Clear existing type and lint diagnostics in the listed sage-stubs/misc stubs.

### Unit R388: T388
Paths: sage-stubs/misc/explain_pickle.pyi, sage-stubs/misc/fast_methods.pyi, sage-stubs/misc/flatten.pyi, sage-stubs/misc/fpickle.pyi, sage-stubs/misc/function_mangling.pyi, sage-stubs/misc/functional.pyi, sage-stubs/misc/gperftools.pyi, sage-stubs/misc/html.pyi

- [ ] T388 Clear existing type and lint diagnostics in the listed sage-stubs/misc stubs.

### Unit R389: T389
Paths: sage-stubs/misc/inline_fortran.pyi, sage-stubs/misc/instancedoc.pyi, sage-stubs/misc/latex_macros.pyi, sage-stubs/misc/latex_standalone.pyi, sage-stubs/misc/lazy_attribute.pyi, sage-stubs/misc/lazy_format.pyi, sage-stubs/misc/lazy_list.pyi, sage-stubs/misc/lazy_string.pyi

- [ ] T389 Clear existing type and lint diagnostics in the listed sage-stubs/misc stubs.

### Unit R390: T390
Paths: sage-stubs/misc/map_threaded.pyi, sage-stubs/misc/mathml.pyi, sage-stubs/misc/misc.pyi, sage-stubs/misc/misc_c.pyi, sage-stubs/misc/mrange.pyi, sage-stubs/misc/nested_class.pyi, sage-stubs/misc/package.pyi, sage-stubs/misc/parser.pyi

- [ ] T390 Clear existing type and lint diagnostics in the listed sage-stubs/misc stubs.

### Unit R391: T391
Paths: sage-stubs/misc/persist.pyi, sage-stubs/misc/prandom.pyi, sage-stubs/misc/proof.pyi, sage-stubs/misc/python.pyi, sage-stubs/misc/random_testing.pyi, sage-stubs/misc/randstate.pyi, sage-stubs/misc/repr.pyi, sage-stubs/misc/rest_index_of_methods.pyi

- [ ] T391 Clear existing type and lint diagnostics in the listed sage-stubs/misc stubs.

### Unit R392: T392
Paths: sage-stubs/misc/sage_input.pyi, sage-stubs/misc/sage_ostools.pyi, sage-stubs/misc/sage_timeit.pyi, sage-stubs/misc/sage_unittest.pyi, sage-stubs/misc/sagedoc.pyi, sage-stubs/misc/sagedoc_conf.pyi, sage-stubs/misc/sageinspect.pyi, sage-stubs/misc/sh.pyi

- [ ] T392 Clear existing type and lint diagnostics in the listed sage-stubs/misc stubs.

### Unit R393: T393
Paths: sage-stubs/misc/superseded.pyi, sage-stubs/misc/timing.pyi

- [ ] T393 Clear existing type and lint diagnostics in the listed sage-stubs/misc stubs.

### Unit R394: T394
Paths: sage-stubs/modular/buzzard.pyi, sage-stubs/modular/congroup.pyi, sage-stubs/modular/congroup_element.pyi, sage-stubs/modular/cusps_nf.pyi, sage-stubs/modular/dims.pyi, sage-stubs/modular/dirichlet.pyi, sage-stubs/modular/etaproducts.pyi, sage-stubs/modular/hypergeometric_misc.pyi

- [ ] T394 Clear existing type and lint diagnostics in the listed sage-stubs/modular stubs.

### Unit R395: T395
Paths: sage-stubs/modular/hypergeometric_motive.pyi, sage-stubs/modular/multiple_zeta.pyi, sage-stubs/modular/multiple_zeta_F_algebra.pyi

- [ ] T395 Clear existing type and lint diagnostics in the listed sage-stubs/modular stubs.

### Unit R396: T396
Paths: sage-stubs/modular/abvar/abvar.pyi, sage-stubs/modular/abvar/abvar_ambient_jacobian.pyi, sage-stubs/modular/abvar/abvar_newform.pyi, sage-stubs/modular/abvar/constructor.pyi, sage-stubs/modular/abvar/cuspidal_subgroup.pyi, sage-stubs/modular/abvar/finite_subgroup.pyi, sage-stubs/modular/abvar/homology.pyi, sage-stubs/modular/abvar/homspace.pyi

- [ ] T396 Clear existing type and lint diagnostics in the listed sage-stubs/modular/abvar stubs.

### Unit R397: T397
Paths: sage-stubs/modular/abvar/lseries.pyi, sage-stubs/modular/abvar/morphism.pyi, sage-stubs/modular/abvar/torsion_point.pyi, sage-stubs/modular/abvar/torsion_subgroup.pyi

- [ ] T397 Clear existing type and lint diagnostics in the listed sage-stubs/modular/abvar stubs.

### Unit R398: T398
Paths: sage-stubs/modular/arithgroup/arithgroup_generic.pyi, sage-stubs/modular/arithgroup/arithgroup_perm.pyi, sage-stubs/modular/arithgroup/congroup.pyi, sage-stubs/modular/arithgroup/congroup_gamma.pyi, sage-stubs/modular/arithgroup/congroup_gamma0.pyi, sage-stubs/modular/arithgroup/congroup_gamma1.pyi, sage-stubs/modular/arithgroup/congroup_gammaH.pyi, sage-stubs/modular/arithgroup/congroup_generic.pyi

- [ ] T398 Clear existing type and lint diagnostics in the listed sage-stubs/modular/arithgroup stubs.

### Unit R399: T399
Paths: sage-stubs/modular/arithgroup/congroup_sl2z.pyi

- [ ] T399 Clear existing type and lint diagnostics in the listed sage-stubs/modular/arithgroup stubs.

### Unit R400: T400
Paths: sage-stubs/modular/btquotients/__init__.pyi, sage-stubs/modular/btquotients/btquotient.pyi, sage-stubs/modular/btquotients/pautomorphicform.pyi

- [ ] T400 Clear existing type and lint diagnostics in the listed sage-stubs/modular/btquotients stubs.

### Unit R401: T401
Paths: sage-stubs/modular/drinfeld_modform/congroup_gamma0.pyi, sage-stubs/modular/drinfeld_modform/element.pyi, sage-stubs/modular/drinfeld_modform/ring.pyi, sage-stubs/modular/drinfeld_modform/tutorial.pyi

- [ ] T401 Clear existing type and lint diagnostics in the listed sage-stubs/modular/drinfeld_modform stubs.

### Unit R402: T402
Paths: sage-stubs/modular/hecke/algebra.pyi, sage-stubs/modular/hecke/ambient_module.pyi, sage-stubs/modular/hecke/degenmap.pyi, sage-stubs/modular/hecke/element.pyi, sage-stubs/modular/hecke/hecke_operator.pyi, sage-stubs/modular/hecke/homspace.pyi, sage-stubs/modular/hecke/morphism.pyi, sage-stubs/modular/hecke/submodule.pyi

- [ ] T402 Clear existing type and lint diagnostics in the listed sage-stubs/modular/hecke stubs.

### Unit R403: T403
Paths: sage-stubs/modular/local_comp/liftings.pyi, sage-stubs/modular/local_comp/local_comp.pyi, sage-stubs/modular/local_comp/smoothchar.pyi, sage-stubs/modular/local_comp/type_space.pyi

- [ ] T403 Clear existing type and lint diagnostics in the listed sage-stubs/modular/local_comp stubs.

### Unit R404: T404
Paths: sage-stubs/modular/modform/ambient.pyi, sage-stubs/modular/modform/ambient_R.pyi, sage-stubs/modular/modform/ambient_eps.pyi, sage-stubs/modular/modform/ambient_g0.pyi, sage-stubs/modular/modform/ambient_g1.pyi, sage-stubs/modular/modform/constructor.pyi, sage-stubs/modular/modform/cuspidal_submodule.pyi, sage-stubs/modular/modform/defaults.pyi

- [ ] T404 Clear existing type and lint diagnostics in the listed sage-stubs/modular/modform stubs.

### Unit R405: T405
Paths: sage-stubs/modular/modform/eis_series.pyi, sage-stubs/modular/modform/eis_series_cython.pyi, sage-stubs/modular/modform/eisenstein_submodule.pyi, sage-stubs/modular/modform/element.pyi, sage-stubs/modular/modform/half_integral.pyi, sage-stubs/modular/modform/hecke_operator_on_qexp.pyi, sage-stubs/modular/modform/j_invariant.pyi, sage-stubs/modular/modform/l_series_gross_zagier.pyi

- [ ] T405 Clear existing type and lint diagnostics in the listed sage-stubs/modular/modform stubs.

### Unit R406: T406
Paths: sage-stubs/modular/modform/l_series_gross_zagier_coeffs.pyi, sage-stubs/modular/modform/notes.pyi, sage-stubs/modular/modform/numerical.pyi, sage-stubs/modular/modform/periods.pyi, sage-stubs/modular/modform/ring.pyi, sage-stubs/modular/modform/space.pyi, sage-stubs/modular/modform/submodule.pyi, sage-stubs/modular/modform/theta.pyi

- [ ] T406 Clear existing type and lint diagnostics in the listed sage-stubs/modular/modform stubs.

### Unit R407: T407
Paths: sage-stubs/modular/modform/vm_basis.pyi, sage-stubs/modular/modform/weight1.pyi

- [ ] T407 Clear existing type and lint diagnostics in the listed sage-stubs/modular/modform stubs.

### Unit R408: T408
Paths: sage-stubs/modular/modform_hecketriangle/abstract_ring.pyi, sage-stubs/modular/modform_hecketriangle/abstract_space.pyi, sage-stubs/modular/modform_hecketriangle/analytic_type.pyi, sage-stubs/modular/modform_hecketriangle/constructor.pyi, sage-stubs/modular/modform_hecketriangle/functors.pyi, sage-stubs/modular/modform_hecketriangle/graded_ring.pyi, sage-stubs/modular/modform_hecketriangle/graded_ring_element.pyi, sage-stubs/modular/modform_hecketriangle/hecke_triangle_group_element.pyi

- [ ] T408 Clear existing type and lint diagnostics in the listed sage-stubs/modular/modform_hecketriangle stubs.

### Unit R409: T409
Paths: sage-stubs/modular/modform_hecketriangle/hecke_triangle_groups.pyi, sage-stubs/modular/modform_hecketriangle/readme.pyi, sage-stubs/modular/modform_hecketriangle/series_constructor.pyi, sage-stubs/modular/modform_hecketriangle/space.pyi, sage-stubs/modular/modform_hecketriangle/subspace.pyi

- [ ] T409 Clear existing type and lint diagnostics in the listed sage-stubs/modular/modform_hecketriangle stubs.

### Unit R410: T410
Paths: sage-stubs/modular/modsym/ambient.pyi, sage-stubs/modular/modsym/apply.pyi, sage-stubs/modular/modsym/element.pyi, sage-stubs/modular/modsym/g1list.pyi, sage-stubs/modular/modsym/ghlist.pyi, sage-stubs/modular/modsym/hecke_operator.pyi, sage-stubs/modular/modsym/heilbronn.pyi, sage-stubs/modular/modsym/manin_symbol.pyi

- [ ] T410 Clear existing type and lint diagnostics in the listed sage-stubs/modular/modsym stubs.

### Unit R411: T411
Paths: sage-stubs/modular/modsym/manin_symbol_list.pyi, sage-stubs/modular/modsym/modsym.pyi, sage-stubs/modular/modsym/modular_symbols.pyi, sage-stubs/modular/modsym/p1list.pyi, sage-stubs/modular/modsym/p1list_nf.pyi, sage-stubs/modular/modsym/relation_matrix.pyi, sage-stubs/modular/modsym/relation_matrix_pyx.pyi, sage-stubs/modular/modsym/space.pyi

- [ ] T411 Clear existing type and lint diagnostics in the listed sage-stubs/modular/modsym stubs.

### Unit R412: T412
Paths: sage-stubs/modular/overconvergent/genus0.pyi, sage-stubs/modular/overconvergent/hecke_series.pyi, sage-stubs/modular/overconvergent/weightspace.pyi

- [ ] T412 Clear existing type and lint diagnostics in the listed sage-stubs/modular/overconvergent stubs.

### Unit R413: T413
Paths: sage-stubs/modular/pollack_stevens/dist.pyi, sage-stubs/modular/pollack_stevens/distributions.pyi, sage-stubs/modular/pollack_stevens/fund_domain.pyi, sage-stubs/modular/pollack_stevens/manin_map.pyi, sage-stubs/modular/pollack_stevens/modsym.pyi, sage-stubs/modular/pollack_stevens/padic_lseries.pyi, sage-stubs/modular/pollack_stevens/sigma0.pyi, sage-stubs/modular/pollack_stevens/space.pyi

- [ ] T413 Clear existing type and lint diagnostics in the listed sage-stubs/modular/pollack_stevens stubs.

### Unit R414: T414
Paths: sage-stubs/modular/quasimodform/element.pyi, sage-stubs/modular/quasimodform/ring.pyi

- [ ] T414 Clear existing type and lint diagnostics in the listed sage-stubs/modular/quasimodform stubs.

### Unit R415: T415
Paths: sage-stubs/modular/quatalg/brandt.pyi

- [ ] T415 Clear existing type and lint diagnostics in the listed sage-stubs/modular/quatalg stubs.

### Unit R416: T416
Paths: sage-stubs/modular/ssmod/ssmod.pyi

- [ ] T416 Clear existing type and lint diagnostics in the listed sage-stubs/modular/ssmod stubs.

### Unit R417: T417
Paths: sage-stubs/monoids/automatic_semigroup.pyi, sage-stubs/monoids/free_abelian_monoid.pyi, sage-stubs/monoids/free_abelian_monoid_element.pyi, sage-stubs/monoids/free_monoid.pyi, sage-stubs/monoids/free_monoid_element.pyi, sage-stubs/monoids/hecke_monoid.pyi, sage-stubs/monoids/indexed_free_monoid.pyi, sage-stubs/monoids/string_monoid.pyi

- [ ] T417 Clear existing type and lint diagnostics in the listed sage-stubs/monoids stubs.

### Unit R418: T418
Paths: sage-stubs/monoids/string_monoid_element.pyi, sage-stubs/monoids/string_ops.pyi, sage-stubs/monoids/trace_monoid.pyi

- [ ] T418 Clear existing type and lint diagnostics in the listed sage-stubs/monoids stubs.

### Unit R419: T419
Paths: sage-stubs/numerical/gauss_legendre.pyi, sage-stubs/numerical/interactive_simplex_method.pyi, sage-stubs/numerical/knapsack.pyi, sage-stubs/numerical/linear_functions.pyi, sage-stubs/numerical/linear_tensor.pyi, sage-stubs/numerical/linear_tensor_constraints.pyi, sage-stubs/numerical/linear_tensor_element.pyi, sage-stubs/numerical/mip.pyi

- [ ] T419 Clear existing type and lint diagnostics in the listed sage-stubs/numerical stubs.

### Unit R420: T420
Paths: sage-stubs/numerical/optimize.pyi, sage-stubs/numerical/sdp.pyi

- [ ] T420 Clear existing type and lint diagnostics in the listed sage-stubs/numerical stubs.

### Unit R421: T421
Paths: sage-stubs/numerical/backends/cvxopt_backend.pyi, sage-stubs/numerical/backends/cvxopt_sdp_backend.pyi, sage-stubs/numerical/backends/cvxpy_backend.pyi, sage-stubs/numerical/backends/generic_backend.pyi, sage-stubs/numerical/backends/generic_sdp_backend.pyi, sage-stubs/numerical/backends/glpk_backend.pyi, sage-stubs/numerical/backends/glpk_exact_backend.pyi, sage-stubs/numerical/backends/glpk_graph_backend.pyi

- [ ] T421 Clear existing type and lint diagnostics in the listed sage-stubs/numerical/backends stubs.

### Unit R422: T422
Paths: sage-stubs/numerical/backends/highs_backend.pyi, sage-stubs/numerical/backends/interactivelp_backend.pyi, sage-stubs/numerical/backends/logging_backend.pyi, sage-stubs/numerical/backends/matrix_sdp_backend.pyi, sage-stubs/numerical/backends/ppl_backend.pyi, sage-stubs/numerical/backends/scip_backend.pyi

- [ ] T422 Clear existing type and lint diagnostics in the listed sage-stubs/numerical/backends stubs.

### Unit R423: T423
Paths: sage-stubs/parallel/decorate.pyi, sage-stubs/parallel/map_reduce.pyi, sage-stubs/parallel/multiprocessing_sage.pyi, sage-stubs/parallel/ncpus.pyi, sage-stubs/parallel/parallelism.pyi, sage-stubs/parallel/reference.pyi, sage-stubs/parallel/use_fork.pyi

- [ ] T423 Clear existing type and lint diagnostics in the listed sage-stubs/parallel stubs.

### Unit R424: T424
Paths: sage-stubs/plot/animate.pyi, sage-stubs/plot/arc.pyi, sage-stubs/plot/arrow.pyi, sage-stubs/plot/bar_chart.pyi, sage-stubs/plot/bezier_path.pyi, sage-stubs/plot/circle.pyi, sage-stubs/plot/colors.pyi, sage-stubs/plot/complex_plot.pyi

- [ ] T424 Clear existing type and lint diagnostics in the listed sage-stubs/plot stubs.

### Unit R425: T425
Paths: sage-stubs/plot/contour_plot.pyi, sage-stubs/plot/density_plot.pyi, sage-stubs/plot/disk.pyi, sage-stubs/plot/ellipse.pyi, sage-stubs/plot/graphics.pyi, sage-stubs/plot/histogram.pyi, sage-stubs/plot/hyperbolic_arc.pyi, sage-stubs/plot/hyperbolic_polygon.pyi

- [ ] T425 Clear existing type and lint diagnostics in the listed sage-stubs/plot stubs.

### Unit R426: T426
Paths: sage-stubs/plot/hyperbolic_regular_polygon.pyi, sage-stubs/plot/line.pyi, sage-stubs/plot/matrix_plot.pyi, sage-stubs/plot/misc.pyi, sage-stubs/plot/multigraphics.pyi, sage-stubs/plot/plot.pyi, sage-stubs/plot/plot_field.pyi, sage-stubs/plot/point.pyi

- [ ] T426 Clear existing type and lint diagnostics in the listed sage-stubs/plot stubs.

### Unit R427: T427
Paths: sage-stubs/plot/polygon.pyi, sage-stubs/plot/primitive.pyi, sage-stubs/plot/scatter_plot.pyi, sage-stubs/plot/step.pyi, sage-stubs/plot/streamline_plot.pyi, sage-stubs/plot/text.pyi

- [ ] T427 Clear existing type and lint diagnostics in the listed sage-stubs/plot stubs.

### Unit R428: T428
Paths: sage-stubs/plot/plot3d/base.pyi, sage-stubs/plot/plot3d/implicit_plot3d.pyi, sage-stubs/plot/plot3d/implicit_surface.pyi, sage-stubs/plot/plot3d/index_face_set.pyi, sage-stubs/plot/plot3d/list_plot3d.pyi, sage-stubs/plot/plot3d/parametric_plot3d.pyi, sage-stubs/plot/plot3d/parametric_surface.pyi, sage-stubs/plot/plot3d/platonic.pyi

- [ ] T428 Clear existing type and lint diagnostics in the listed sage-stubs/plot/plot3d stubs.

### Unit R429: T429
Paths: sage-stubs/plot/plot3d/plot3d.pyi, sage-stubs/plot/plot3d/plot_field3d.pyi, sage-stubs/plot/plot3d/revolution_plot3d.pyi, sage-stubs/plot/plot3d/shapes.pyi, sage-stubs/plot/plot3d/shapes2.pyi, sage-stubs/plot/plot3d/tachyon.pyi, sage-stubs/plot/plot3d/texture.pyi, sage-stubs/plot/plot3d/transform.pyi

- [ ] T429 Clear existing type and lint diagnostics in the listed sage-stubs/plot/plot3d stubs.

### Unit R430: T430
Paths: sage-stubs/plot/plot3d/tri_plot.pyi

- [ ] T430 Clear existing type and lint diagnostics in the listed sage-stubs/plot/plot3d stubs.

### Unit R431: T431
Paths: sage-stubs/probability/probability_distribution.pyi, sage-stubs/probability/random_variable.pyi

- [ ] T431 Clear existing type and lint diagnostics in the listed sage-stubs/probability stubs.

### Unit R432: T432
Paths: sage-stubs/quadratic_forms/binary_qf.pyi, sage-stubs/quadratic_forms/bqf_class_group.pyi, sage-stubs/quadratic_forms/constructions.pyi, sage-stubs/quadratic_forms/count_local_2.pyi, sage-stubs/quadratic_forms/extras.pyi, sage-stubs/quadratic_forms/qfsolve.pyi, sage-stubs/quadratic_forms/quadratic_form__automorphisms.pyi, sage-stubs/quadratic_forms/quadratic_form__count_local_2.pyi

- [ ] T432 Clear existing type and lint diagnostics in the listed sage-stubs/quadratic_forms stubs.

### Unit R433: T433
Paths: sage-stubs/quadratic_forms/quadratic_form__equivalence_testing.pyi, sage-stubs/quadratic_forms/quadratic_form__evaluate.pyi, sage-stubs/quadratic_forms/quadratic_form__genus.pyi, sage-stubs/quadratic_forms/quadratic_form__local_density_congruence.pyi, sage-stubs/quadratic_forms/quadratic_form__local_density_interfaces.pyi, sage-stubs/quadratic_forms/quadratic_form__local_field_invariants.pyi, sage-stubs/quadratic_forms/quadratic_form__local_normal_form.pyi, sage-stubs/quadratic_forms/quadratic_form__local_representation_conditions.pyi

- [ ] T433 Clear existing type and lint diagnostics in the listed sage-stubs/quadratic_forms stubs.

### Unit R434: T434
Paths: sage-stubs/quadratic_forms/quadratic_form__mass.pyi, sage-stubs/quadratic_forms/quadratic_form__mass__Conway_Sloane_masses.pyi, sage-stubs/quadratic_forms/quadratic_form__mass__Siegel_densities.pyi, sage-stubs/quadratic_forms/quadratic_form__reduction_theory.pyi, sage-stubs/quadratic_forms/quadratic_form__siegel_product.pyi, sage-stubs/quadratic_forms/quadratic_form__split_local_covering.pyi, sage-stubs/quadratic_forms/quadratic_form__ternary_Tornaria.pyi, sage-stubs/quadratic_forms/quadratic_form__theta.pyi

- [ ] T434 Clear existing type and lint diagnostics in the listed sage-stubs/quadratic_forms stubs.

### Unit R435: T435
Paths: sage-stubs/quadratic_forms/quadratic_form__variable_substitutions.pyi, sage-stubs/quadratic_forms/random_quadraticform.pyi, sage-stubs/quadratic_forms/special_values.pyi, sage-stubs/quadratic_forms/ternary.pyi, sage-stubs/quadratic_forms/ternary_qf.pyi

- [ ] T435 Clear existing type and lint diagnostics in the listed sage-stubs/quadratic_forms stubs.

### Unit R436: T436
Paths: sage-stubs/quadratic_forms/genera/normal_form.pyi, sage-stubs/quadratic_forms/genera/spinor_genus.pyi

- [ ] T436 Clear existing type and lint diagnostics in the listed sage-stubs/quadratic_forms/genera stubs.

### Unit R437: T437
Paths: sage-stubs/quivers/algebra.pyi, sage-stubs/quivers/algebra_elements.pyi, sage-stubs/quivers/ar_quiver.pyi, sage-stubs/quivers/homspace.pyi, sage-stubs/quivers/morphism.pyi, sage-stubs/quivers/paths.pyi, sage-stubs/quivers/representation.pyi

- [ ] T437 Clear existing type and lint diagnostics in the listed sage-stubs/quivers stubs.

### Unit R438: T438
Paths: sage-stubs/repl/attach.pyi, sage-stubs/repl/configuration.pyi, sage-stubs/repl/image.pyi, sage-stubs/repl/inputhook.pyi, sage-stubs/repl/interface_magic.pyi, sage-stubs/repl/interpreter.pyi, sage-stubs/repl/ipython_extension.pyi, sage-stubs/repl/ipython_tests.pyi

- [ ] T438 Clear existing type and lint diagnostics in the listed sage-stubs/repl stubs.

### Unit R439: T439
Paths: sage-stubs/repl/load.pyi, sage-stubs/repl/preparse.pyi, sage-stubs/repl/prompts.pyi, sage-stubs/repl/user_globals.pyi

- [ ] T439 Clear existing type and lint diagnostics in the listed sage-stubs/repl stubs.

### Unit R440: T440
Paths: sage-stubs/repl/display/fancy_repr.pyi, sage-stubs/repl/display/formatter.pyi, sage-stubs/repl/display/jsmol_iframe.pyi, sage-stubs/repl/display/pretty_print.pyi, sage-stubs/repl/display/util.pyi

- [ ] T440 Clear existing type and lint diagnostics in the listed sage-stubs/repl/display stubs.

### Unit R441: T441
Paths: sage-stubs/repl/ipython_kernel/__main__.pyi, sage-stubs/repl/ipython_kernel/all_jupyter.pyi, sage-stubs/repl/ipython_kernel/install.pyi, sage-stubs/repl/ipython_kernel/interact.pyi, sage-stubs/repl/ipython_kernel/kernel.pyi, sage-stubs/repl/ipython_kernel/widgets.pyi, sage-stubs/repl/ipython_kernel/widgets_sagenb.pyi

- [ ] T441 Clear existing type and lint diagnostics in the listed sage-stubs/repl/ipython_kernel stubs.

### Unit R442: T442
Paths: sage-stubs/repl/rich_output/backend_base.pyi, sage-stubs/repl/rich_output/backend_doctest.pyi, sage-stubs/repl/rich_output/backend_emacs.pyi, sage-stubs/repl/rich_output/backend_ipython.pyi, sage-stubs/repl/rich_output/buffer.pyi, sage-stubs/repl/rich_output/display_manager.pyi, sage-stubs/repl/rich_output/output_basic.pyi, sage-stubs/repl/rich_output/output_browser.pyi

- [ ] T442 Clear existing type and lint diagnostics in the listed sage-stubs/repl/rich_output stubs.

### Unit R443: T443
Paths: sage-stubs/repl/rich_output/output_catalog.pyi, sage-stubs/repl/rich_output/output_graphics.pyi, sage-stubs/repl/rich_output/output_graphics3d.pyi, sage-stubs/repl/rich_output/output_video.pyi, sage-stubs/repl/rich_output/preferences.pyi, sage-stubs/repl/rich_output/pretty_print.pyi

- [ ] T443 Clear existing type and lint diagnostics in the listed sage-stubs/repl/rich_output stubs.

### Unit R444: T444
Paths: sage-stubs/sandpiles/examples.pyi, sage-stubs/sandpiles/sandpile.pyi

- [ ] T444 Clear existing type and lint diagnostics in the listed sage-stubs/sandpiles stubs.

### Unit R445: T445
Paths: sage-stubs/sat/boolean_polynomials.pyi

- [ ] T445 Clear existing type and lint diagnostics in the listed sage-stubs/sat stubs.

### Unit R446: T446
Paths: sage-stubs/sat/converters/anf2cnf.pyi, sage-stubs/sat/converters/polybori.pyi

- [ ] T446 Clear existing type and lint diagnostics in the listed sage-stubs/sat/converters stubs.

### Unit R447: T447
Paths: sage-stubs/sat/solvers/cryptominisat.pyi, sage-stubs/sat/solvers/dimacs.pyi, sage-stubs/sat/solvers/picosat.pyi, sage-stubs/sat/solvers/sat_lp.pyi, sage-stubs/sat/solvers/satsolver.pyi

- [ ] T447 Clear existing type and lint diagnostics in the listed sage-stubs/sat/solvers stubs.

### Unit R448: T448
Paths: sage-stubs/schemes/overview.pyi

- [ ] T448 Clear existing type and lint diagnostics in the listed sage-stubs/schemes stubs.

### Unit R449: T449
Paths: sage-stubs/schemes/affine/affine_homset.pyi, sage-stubs/schemes/affine/affine_morphism.pyi, sage-stubs/schemes/affine/affine_point.pyi, sage-stubs/schemes/affine/affine_rational_point.pyi, sage-stubs/schemes/affine/affine_space.pyi, sage-stubs/schemes/affine/affine_subscheme.pyi

- [ ] T449 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/affine stubs.

### Unit R450: T450
Paths: sage-stubs/schemes/berkovich/berkovich_cp_element.pyi, sage-stubs/schemes/berkovich/berkovich_space.pyi

- [ ] T450 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/berkovich stubs.

### Unit R451: T451
Paths: sage-stubs/schemes/curves/affine_curve.pyi, sage-stubs/schemes/curves/closed_point.pyi, sage-stubs/schemes/curves/constructor.pyi, sage-stubs/schemes/curves/plane_curve_arrangement.pyi, sage-stubs/schemes/curves/point.pyi, sage-stubs/schemes/curves/projective_curve.pyi, sage-stubs/schemes/curves/weighted_projective_curve.pyi, sage-stubs/schemes/curves/zariski_vankampen.pyi

- [ ] T451 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/curves stubs.

### Unit R452: T452
Paths: sage-stubs/schemes/cyclic_covers/charpoly_frobenius.pyi, sage-stubs/schemes/cyclic_covers/constructor.pyi, sage-stubs/schemes/cyclic_covers/cycliccover_finite_field.pyi, sage-stubs/schemes/cyclic_covers/cycliccover_generic.pyi

- [ ] T452 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/cyclic_covers stubs.

### Unit R453: T453
Paths: sage-stubs/schemes/elliptic_curves/BSD.pyi, sage-stubs/schemes/elliptic_curves/Qcurves.pyi, sage-stubs/schemes/elliptic_curves/addition_formulas_ring.pyi, sage-stubs/schemes/elliptic_curves/cardinality.pyi, sage-stubs/schemes/elliptic_curves/cm.pyi, sage-stubs/schemes/elliptic_curves/constructor.pyi, sage-stubs/schemes/elliptic_curves/descent_two_isogeny.pyi, sage-stubs/schemes/elliptic_curves/ec_database.pyi

- [ ] T453 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/elliptic_curves stubs.

### Unit R454: T454
Paths: sage-stubs/schemes/elliptic_curves/ell_curve_isogeny.pyi, sage-stubs/schemes/elliptic_curves/ell_egros.pyi, sage-stubs/schemes/elliptic_curves/ell_field.pyi, sage-stubs/schemes/elliptic_curves/ell_finite_field.pyi, sage-stubs/schemes/elliptic_curves/ell_generic.pyi, sage-stubs/schemes/elliptic_curves/ell_local_data.pyi, sage-stubs/schemes/elliptic_curves/ell_modular_symbols.pyi, sage-stubs/schemes/elliptic_curves/ell_number_field.pyi

- [ ] T454 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/elliptic_curves stubs.

### Unit R455: T455
Paths: sage-stubs/schemes/elliptic_curves/ell_padic_field.pyi, sage-stubs/schemes/elliptic_curves/ell_point.pyi, sage-stubs/schemes/elliptic_curves/ell_rational_field.pyi, sage-stubs/schemes/elliptic_curves/ell_tate_curve.pyi, sage-stubs/schemes/elliptic_curves/ell_torsion.pyi, sage-stubs/schemes/elliptic_curves/ell_wp.pyi, sage-stubs/schemes/elliptic_curves/formal_group.pyi, sage-stubs/schemes/elliptic_curves/gal_reps.pyi

- [ ] T455 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/elliptic_curves stubs.

### Unit R456: T456
Paths: sage-stubs/schemes/elliptic_curves/gal_reps_number_field.pyi, sage-stubs/schemes/elliptic_curves/gp_simon.pyi, sage-stubs/schemes/elliptic_curves/heegner.pyi, sage-stubs/schemes/elliptic_curves/height.pyi, sage-stubs/schemes/elliptic_curves/hom.pyi, sage-stubs/schemes/elliptic_curves/hom_composite.pyi, sage-stubs/schemes/elliptic_curves/hom_fractional.pyi, sage-stubs/schemes/elliptic_curves/hom_frobenius.pyi

- [ ] T456 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/elliptic_curves stubs.

### Unit R457: T457
Paths: sage-stubs/schemes/elliptic_curves/hom_scalar.pyi, sage-stubs/schemes/elliptic_curves/hom_sum.pyi, sage-stubs/schemes/elliptic_curves/hom_velusqrt.pyi, sage-stubs/schemes/elliptic_curves/homset.pyi, sage-stubs/schemes/elliptic_curves/isogeny_class.pyi, sage-stubs/schemes/elliptic_curves/isogeny_small_degree.pyi, sage-stubs/schemes/elliptic_curves/jacobian.pyi, sage-stubs/schemes/elliptic_curves/kodaira_symbol.pyi

- [ ] T457 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/elliptic_curves stubs.

### Unit R458: T458
Paths: sage-stubs/schemes/elliptic_curves/kraus.pyi, sage-stubs/schemes/elliptic_curves/mod5family.pyi, sage-stubs/schemes/elliptic_curves/mod_poly.pyi, sage-stubs/schemes/elliptic_curves/mod_sym_num.pyi, sage-stubs/schemes/elliptic_curves/modular_parametrization.pyi, sage-stubs/schemes/elliptic_curves/padic_lseries.pyi, sage-stubs/schemes/elliptic_curves/padics.pyi, sage-stubs/schemes/elliptic_curves/period_lattice.pyi

- [ ] T458 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/elliptic_curves stubs.

### Unit R459: T459
Paths: sage-stubs/schemes/elliptic_curves/period_lattice_region.pyi, sage-stubs/schemes/elliptic_curves/saturation.pyi, sage-stubs/schemes/elliptic_curves/sha_tate.pyi, sage-stubs/schemes/elliptic_curves/weierstrass_morphism.pyi, sage-stubs/schemes/elliptic_curves/weierstrass_transform.pyi

- [ ] T459 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/elliptic_curves stubs.

### Unit R460: T460
Paths: sage-stubs/schemes/generic/algebraic_scheme.pyi, sage-stubs/schemes/generic/ambient_space.pyi, sage-stubs/schemes/generic/divisor.pyi, sage-stubs/schemes/generic/divisor_group.pyi, sage-stubs/schemes/generic/glue.pyi, sage-stubs/schemes/generic/homset.pyi, sage-stubs/schemes/generic/hypersurface.pyi, sage-stubs/schemes/generic/morphism.pyi

- [ ] T460 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/generic stubs.

### Unit R461: T461
Paths: sage-stubs/schemes/generic/point.pyi, sage-stubs/schemes/generic/scheme.pyi, sage-stubs/schemes/generic/spec.pyi

- [ ] T461 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/generic stubs.

### Unit R462: T462
Paths: sage-stubs/schemes/hyperelliptic_curves/constructor.pyi, sage-stubs/schemes/hyperelliptic_curves/hypellfrob.pyi, sage-stubs/schemes/hyperelliptic_curves/hyperelliptic_finite_field.pyi, sage-stubs/schemes/hyperelliptic_curves/hyperelliptic_g2.pyi, sage-stubs/schemes/hyperelliptic_curves/hyperelliptic_generic.pyi, sage-stubs/schemes/hyperelliptic_curves/hyperelliptic_padic_field.pyi, sage-stubs/schemes/hyperelliptic_curves/hyperelliptic_rational_field.pyi, sage-stubs/schemes/hyperelliptic_curves/invariants.pyi

- [ ] T462 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/hyperelliptic_curves stubs.

### Unit R463: T463
Paths: sage-stubs/schemes/hyperelliptic_curves/jacobian_endomorphism_utils.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_g2_generic.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_g2_homset_inert.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_g2_homset_ramified.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_g2_homset_split.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_generic.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_homset_generic.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_homset_inert.pyi

- [ ] T463 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/hyperelliptic_curves stubs.

### Unit R464: T464
Paths: sage-stubs/schemes/hyperelliptic_curves/jacobian_homset_ramified.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_homset_split.pyi, sage-stubs/schemes/hyperelliptic_curves/jacobian_morphism.pyi, sage-stubs/schemes/hyperelliptic_curves/kummer_surface.pyi, sage-stubs/schemes/hyperelliptic_curves/mestre.pyi, sage-stubs/schemes/hyperelliptic_curves/monsky_washnitzer.pyi

- [ ] T464 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/hyperelliptic_curves stubs.

### Unit R465: T465
Paths: sage-stubs/schemes/jacobians/abstract_jacobian.pyi

- [ ] T465 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/jacobians stubs.

### Unit R466: T466
Paths: sage-stubs/schemes/plane_conics/con_field.pyi, sage-stubs/schemes/plane_conics/con_finite_field.pyi, sage-stubs/schemes/plane_conics/con_number_field.pyi, sage-stubs/schemes/plane_conics/con_rational_field.pyi, sage-stubs/schemes/plane_conics/con_rational_function_field.pyi, sage-stubs/schemes/plane_conics/constructor.pyi

- [ ] T466 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/plane_conics stubs.

### Unit R467: T467
Paths: sage-stubs/schemes/plane_quartics/quartic_constructor.pyi, sage-stubs/schemes/plane_quartics/quartic_generic.pyi

- [ ] T467 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/plane_quartics stubs.

### Unit R468: T468
Paths: sage-stubs/schemes/product_projective/homset.pyi, sage-stubs/schemes/product_projective/morphism.pyi, sage-stubs/schemes/product_projective/point.pyi, sage-stubs/schemes/product_projective/rational_point.pyi, sage-stubs/schemes/product_projective/space.pyi, sage-stubs/schemes/product_projective/subscheme.pyi

- [ ] T468 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/product_projective stubs.

### Unit R469: T469
Paths: sage-stubs/schemes/projective/proj_bdd_height.pyi, sage-stubs/schemes/projective/projective_homset.pyi, sage-stubs/schemes/projective/projective_morphism.pyi, sage-stubs/schemes/projective/projective_point.pyi, sage-stubs/schemes/projective/projective_rational_point.pyi, sage-stubs/schemes/projective/projective_space.pyi, sage-stubs/schemes/projective/projective_subscheme.pyi

- [ ] T469 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/projective stubs.

### Unit R470: T470
Paths: sage-stubs/schemes/riemann_surfaces/riemann_surface.pyi

- [ ] T470 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/riemann_surfaces stubs.

### Unit R471: T471
Paths: sage-stubs/schemes/toric/chow_group.pyi, sage-stubs/schemes/toric/divisor.pyi, sage-stubs/schemes/toric/divisor_class.pyi, sage-stubs/schemes/toric/fano_variety.pyi, sage-stubs/schemes/toric/homset.pyi, sage-stubs/schemes/toric/ideal.pyi, sage-stubs/schemes/toric/library.pyi, sage-stubs/schemes/toric/morphism.pyi

- [ ] T471 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/toric stubs.

### Unit R472: T472
Paths: sage-stubs/schemes/toric/points.pyi, sage-stubs/schemes/toric/toric_subscheme.pyi, sage-stubs/schemes/toric/variety.pyi, sage-stubs/schemes/toric/weierstrass.pyi, sage-stubs/schemes/toric/weierstrass_covering.pyi, sage-stubs/schemes/toric/weierstrass_higher.pyi

- [ ] T472 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/toric stubs.

### Unit R473: T473
Paths: sage-stubs/schemes/toric/sheaf/constructor.pyi, sage-stubs/schemes/toric/sheaf/klyachko.pyi

- [ ] T473 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/toric/sheaf stubs.

### Unit R474: T474
Paths: sage-stubs/schemes/weighted_projective/weighted_projective_homset.pyi, sage-stubs/schemes/weighted_projective/weighted_projective_point.pyi, sage-stubs/schemes/weighted_projective/weighted_projective_space.pyi

- [ ] T474 Clear existing type and lint diagnostics in the listed sage-stubs/schemes/weighted_projective stubs.

### Unit R475: T475
Paths: sage-stubs/sets/cartesian_product.pyi, sage-stubs/sets/condition_set.pyi, sage-stubs/sets/disjoint_set.pyi, sage-stubs/sets/disjoint_union_enumerated_sets.pyi, sage-stubs/sets/family.pyi, sage-stubs/sets/finite_enumerated_set.pyi, sage-stubs/sets/finite_set.pyi, sage-stubs/sets/finite_set_map_cy.pyi

- [ ] T475 Clear existing type and lint diagnostics in the listed sage-stubs/sets stubs.

### Unit R476: T476
Paths: sage-stubs/sets/finite_set_maps.pyi, sage-stubs/sets/image_set.pyi, sage-stubs/sets/integer_range.pyi, sage-stubs/sets/primes.pyi, sage-stubs/sets/pythonclass.pyi, sage-stubs/sets/real_set.pyi, sage-stubs/sets/set.pyi, sage-stubs/sets/set_from_iterator.pyi

- [ ] T476 Clear existing type and lint diagnostics in the listed sage-stubs/sets stubs.

### Unit R477: T477
Paths: sage-stubs/sets/totally_ordered_finite_set.pyi

- [ ] T477 Clear existing type and lint diagnostics in the listed sage-stubs/sets stubs.

### Unit R478: T478
Paths: sage-stubs/stats/basic_stats.pyi, sage-stubs/stats/intlist.pyi, sage-stubs/stats/r.pyi, sage-stubs/stats/time_series.pyi

- [ ] T478 Clear existing type and lint diagnostics in the listed sage-stubs/stats stubs.

### Unit R479: T479
Paths: sage-stubs/stats/distributions/catalog.pyi, sage-stubs/stats/distributions/discrete_gaussian_integer.pyi, sage-stubs/stats/distributions/discrete_gaussian_lattice.pyi, sage-stubs/stats/distributions/discrete_gaussian_polynomial.pyi

- [ ] T479 Clear existing type and lint diagnostics in the listed sage-stubs/stats/distributions stubs.

### Unit R480: T480
Paths: sage-stubs/stats/hmm/chmm.pyi, sage-stubs/stats/hmm/distributions.pyi, sage-stubs/stats/hmm/hmm.pyi, sage-stubs/stats/hmm/util.pyi

- [ ] T480 Clear existing type and lint diagnostics in the listed sage-stubs/stats/hmm stubs.

### Unit R481: T481
Paths: sage-stubs/symbolic/assumptions.pyi, sage-stubs/symbolic/callable.pyi, sage-stubs/symbolic/comparison_impl.pyi, sage-stubs/symbolic/complexity_measures.pyi, sage-stubs/symbolic/constants.pyi, sage-stubs/symbolic/constants_c_impl.pyi, sage-stubs/symbolic/expression.pyi, sage-stubs/symbolic/expression_conversion_algebraic.pyi

- [ ] T481 Clear existing type and lint diagnostics in the listed sage-stubs/symbolic stubs.

### Unit R482: T482
Paths: sage-stubs/symbolic/expression_conversion_sympy.pyi, sage-stubs/symbolic/expression_conversions.pyi, sage-stubs/symbolic/function.pyi, sage-stubs/symbolic/function_factory.pyi, sage-stubs/symbolic/getitem_impl.pyi, sage-stubs/symbolic/maxima_wrapper.pyi, sage-stubs/symbolic/operators.pyi, sage-stubs/symbolic/pynac_constant_impl.pyi

- [ ] T482 Clear existing type and lint diagnostics in the listed sage-stubs/symbolic stubs.

### Unit R483: T483
Paths: sage-stubs/symbolic/pynac_function_impl.pyi, sage-stubs/symbolic/random_tests.pyi, sage-stubs/symbolic/relation.pyi, sage-stubs/symbolic/ring.pyi, sage-stubs/symbolic/series_impl.pyi, sage-stubs/symbolic/subring.pyi, sage-stubs/symbolic/symbols.pyi, sage-stubs/symbolic/symengine.pyi

- [ ] T483 Clear existing type and lint diagnostics in the listed sage-stubs/symbolic stubs.

### Unit R484: T484
Paths: sage-stubs/symbolic/units.pyi

- [ ] T484 Clear existing type and lint diagnostics in the listed sage-stubs/symbolic stubs.

### Unit R485: T485
Paths: sage-stubs/symbolic/integration/external.pyi, sage-stubs/symbolic/integration/integral.pyi

- [ ] T485 Clear existing type and lint diagnostics in the listed sage-stubs/symbolic/integration stubs.

### Unit R486: T486
Paths: sage-stubs/tensor/modules/alternating_contr_tensor.pyi, sage-stubs/tensor/modules/comp.pyi, sage-stubs/tensor/modules/ext_pow_free_module.pyi, sage-stubs/tensor/modules/finite_rank_free_module.pyi, sage-stubs/tensor/modules/format_utilities.pyi, sage-stubs/tensor/modules/free_module_alt_form.pyi, sage-stubs/tensor/modules/free_module_automorphism.pyi, sage-stubs/tensor/modules/free_module_basis.pyi

- [ ] T486 Clear existing type and lint diagnostics in the listed sage-stubs/tensor/modules stubs.

### Unit R487: T487
Paths: sage-stubs/tensor/modules/free_module_element.pyi, sage-stubs/tensor/modules/free_module_homset.pyi, sage-stubs/tensor/modules/free_module_morphism.pyi, sage-stubs/tensor/modules/free_module_tensor.pyi, sage-stubs/tensor/modules/reflexive_module.pyi, sage-stubs/tensor/modules/tensor_free_submodule.pyi, sage-stubs/tensor/modules/tensor_with_indices.pyi

- [ ] T487 Clear existing type and lint diagnostics in the listed sage-stubs/tensor/modules stubs.

### Unit R488: T488
Paths: sage-stubs/tests/article_heuberger_krenn_kropf_fsm-in-sage.pyi, sage-stubs/tests/arxiv_0812_2725.pyi, sage-stubs/tests/benchmark.pyi, sage-stubs/tests/book_schilling_zabrocki_kschur_primer.pyi, sage-stubs/tests/book_stein_ent.pyi, sage-stubs/tests/book_stein_modform.pyi, sage-stubs/tests/combinatorial_hopf_algebras.pyi, sage-stubs/tests/cython.pyi

- [ ] T488 Clear existing type and lint diagnostics in the listed sage-stubs/tests stubs.

### Unit R489: T489
Paths: sage-stubs/tests/finite_poset.pyi, sage-stubs/tests/functools_partial_src.pyi, sage-stubs/tests/gosper-sum.pyi, sage-stubs/tests/lazy_imports.pyi, sage-stubs/tests/modular_group_cohomology.pyi, sage-stubs/tests/numpy.pyi, sage-stubs/tests/parigp.pyi, sage-stubs/tests/startup.pyi

- [ ] T489 Clear existing type and lint diagnostics in the listed sage-stubs/tests stubs.

### Unit R490: T490
Paths: sage-stubs/tests/stl_vector.pyi, sage-stubs/tests/symbolic-series.pyi, sage-stubs/tests/sympy.pyi

- [ ] T490 Clear existing type and lint diagnostics in the listed sage-stubs/tests stubs.

### Unit R491: T491
Paths: sage-stubs/tests/books/computational_mathematics_with_sagemath/calculus_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/combinat_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/domaines_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/float_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/graphique_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/graphtheory_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/integration_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/linalg_doctest.pyi

- [ ] T491 Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/computational_mathematics_with_sagemath stubs.

### Unit R492: T492
Paths: sage-stubs/tests/books/computational_mathematics_with_sagemath/linsolve_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/lp_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/mpoly_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/nonlinear_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/numbertheory_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/polynomes_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/premierspas_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/programmation_doctest.pyi

- [ ] T492 Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/computational_mathematics_with_sagemath stubs.

### Unit R493: T493
Paths: sage-stubs/tests/books/computational_mathematics_with_sagemath/recequadiff_doctest.pyi

- [ ] T493 Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/computational_mathematics_with_sagemath stubs.

### Unit R494: T494
Paths: sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/calculus_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/combinat_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/domaines_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/float_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/graphique_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/graphtheory_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/integration_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/linalg_doctest.pyi

- [ ] T494 Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/computational_mathematics_with_sagemath/sol stubs.

### Unit R495: T495
Paths: sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/linsolve_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/lp_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/mpoly_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/nonlinear_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/numbertheory_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/polynomes_doctest.pyi, sage-stubs/tests/books/computational_mathematics_with_sagemath/sol/recequadiff_doctest.pyi

- [ ] T495 Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/computational_mathematics_with_sagemath/sol stubs.

### Unit R496: T496
Paths: sage-stubs/tests/books/judson_abstract_algebra/actions-sage-exercises.pyi, sage-stubs/tests/books/judson_abstract_algebra/actions-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/algcodes-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/boolean-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/cosets-sage-exercises.pyi, sage-stubs/tests/books/judson_abstract_algebra/cosets-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/crypt-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/cyclic-sage.pyi

- [ ] T496 Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/judson_abstract_algebra stubs.

### Unit R497: T497
Paths: sage-stubs/tests/books/judson_abstract_algebra/domains-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/fields-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/finite-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/galois-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/groups-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/homomorph-sage-exercises.pyi, sage-stubs/tests/books/judson_abstract_algebra/homomorph-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/integers-sage.pyi

- [ ] T497 Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/judson_abstract_algebra stubs.

### Unit R498: T498
Paths: sage-stubs/tests/books/judson_abstract_algebra/isomorph-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/normal-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/permute-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/poly-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/rings-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/sets-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/struct-sage.pyi, sage-stubs/tests/books/judson_abstract_algebra/sylow-sage.pyi

- [ ] T498 Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/judson_abstract_algebra stubs.

### Unit R499: T499
Paths: sage-stubs/tests/books/judson_abstract_algebra/vect-sage-exercises.pyi, sage-stubs/tests/books/judson_abstract_algebra/vect-sage.pyi

- [ ] T499 Clear existing type and lint diagnostics in the listed sage-stubs/tests/books/judson_abstract_algebra stubs.

### Unit R500: T500
Paths: sage-stubs/tests/memcheck/run_tests.pyi, sage-stubs/tests/memcheck/run_tests_in_valgrind.pyi, sage-stubs/tests/memcheck/symbolic_expression.pyi, sage-stubs/tests/memcheck/verify_no_leak.pyi

- [ ] T500 Clear existing type and lint diagnostics in the listed sage-stubs/tests/memcheck stubs.

### Unit R501: T501
Paths: sage-stubs/topology/cell_complex.pyi, sage-stubs/topology/cubical_complex.pyi, sage-stubs/topology/delta_complex.pyi, sage-stubs/topology/filtered_simplicial_complex.pyi, sage-stubs/topology/moment_angle_complex.pyi, sage-stubs/topology/simplicial_complex_catalog.pyi, sage-stubs/topology/simplicial_complex_examples.pyi, sage-stubs/topology/simplicial_complex_homset.pyi

- [ ] T501 Clear existing type and lint diagnostics in the listed sage-stubs/topology stubs.

### Unit R502: T502
Paths: sage-stubs/topology/simplicial_complex_morphism.pyi, sage-stubs/topology/simplicial_set.pyi, sage-stubs/topology/simplicial_set_catalog.pyi, sage-stubs/topology/simplicial_set_constructions.pyi, sage-stubs/topology/simplicial_set_examples.pyi, sage-stubs/topology/simplicial_set_morphism.pyi

- [ ] T502 Clear existing type and lint diagnostics in the listed sage-stubs/topology stubs.

### Unit R503: T503
Paths: sage-stubs/typeset/character_art.pyi, sage-stubs/typeset/character_art_factory.pyi, sage-stubs/typeset/symbols.pyi, sage-stubs/typeset/unicode_characters.pyi

- [ ] T503 Clear existing type and lint diagnostics in the listed sage-stubs/typeset stubs.

### Unit R900: T900
Paths: .agents/specs/001-categorical-kernel/tasks.md

- [ ] T900 Verify zero errors in both stub trees and all static consumer contracts. Require clean Ruff lint, formatting, guardrails and stub checks. Resolve residual failures as repair tasks before T001.

## Group: Object and owner graph

Group contracts: `typing_tests/category_kernel/parent_element.py`.

### Unit 8: T001
Paths: sage-stubs/structure/category_object.pyi

- [ ] T001 [US1] `structure/category_object.pyx`
### Unit 9: T002, T003
Paths: sage-stubs/structure/element.pyi, sage-stubs/structure/parent.pyi

- [ ] T002 [US1] `structure/element.pyx`
- [ ] T003 [US1] `structure/parent.pyx`
### Unit 10: T004
Paths: sage-stubs/structure/element_wrapper.pyi

- [ ] T004 [US1] `structure/element_wrapper.pyx`
### Unit 11: T005
Paths: sage-stubs/structure/parent_gens.pyi

- [ ] T005 [US1] `structure/parent_gens.pyx`
### Unit 12: T006
Paths: sage-stubs/structure/sage_object.pyi

- [ ] T006 [US1] `structure/sage_object.pyx`
### Unit 13: T007
Paths: typing_tests/category_kernel/parent_element.py

- [ ] T007 [US1] Group acceptance for Object and owner graph: add the cases of spec.md for `isinstance(x, Element)`, the element arithmetic rows, `ZZ(3).no_such_method`, `ZZ.no_such_method`, `x.parent().zero()`, `x + 0.5`, `P(x)`, the construction from an unsupported input type, `e.parent()` and `B.coerce_map_from(A)` to `typing_tests/category_kernel/parent_element.py`; it passes, and the full-tree comparison of the Acceptance section shows no new error.

## Group: Category and dynamic method providers

Group contracts: `typing_tests/category_kernel/categories.py`.

### Unit 14: T008
Paths: sage-stubs/categories/basic.pyi, .agents/phases/phase-01-exempt.md

- [ ] T008 [US1] `sage-stubs/categories/basic.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`categories/basic.py`)
### Unit 15: T009
Paths: sage-stubs/categories/category.pyi

- [ ] T009 [US1] `categories/category.py`
### Unit 16: T010
Paths: sage-stubs/categories/category_cy_helper.pyi, .agents/phases/phase-01-exempt.md

- [ ] T010 [US1] `sage-stubs/categories/category_cy_helper.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`categories/category_cy_helper.pyx`)
### Unit 17: T011
Paths: sage-stubs/categories/category_singleton.pyi

- [ ] T011 [US1] `categories/category_singleton.pyx`
### Unit 18: T012
Paths: sage-stubs/categories/category_types.pyi

- [ ] T012 [US1] `categories/category_types.py`
### Unit 19: T013
Paths: sage-stubs/categories/category_with_axiom.pyi

- [ ] T013 [US1] `categories/category_with_axiom.py`
### Unit 20: T014
Paths: sage-stubs/categories/objects.pyi

- [ ] T014 [US1] `categories/objects.py`
### Unit 21: T015
Paths: sage-stubs/categories/primer.pyi, .agents/phases/phase-01-exempt.md

- [ ] T015 [US1] `sage-stubs/categories/primer.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`categories/primer.py`)
### Unit 22: T016
Paths: sage-stubs/structure/dynamic_class.pyi

- [ ] T016 [US1] `structure/dynamic_class.py`
### Unit 23: T017
Paths: sage-stubs/structure/factory.pyi

- [ ] T017 [US1] `structure/factory.pyx`
### Unit 24: T018
Paths: sage-stubs/structure/unique_representation.pyi

- [ ] T018 [US1] `structure/unique_representation.py`
### Unit 25: T019
Paths: typing_tests/category_kernel/categories.py

- [ ] T019 [US1] Group acceptance for Category and dynamic method providers: add the cases of spec.md for `C.parent_class`, `C.element_class` and `dynamic_class` to `typing_tests/category_kernel/categories.py`; it passes, and the full-tree comparison of the Acceptance section shows no new error.

## Group: Maps, homsets, functors and coercion

Group contracts: `typing_tests/category_kernel/homset.py`.

### Unit 26: T020
Paths: sage-stubs/categories/action.pyi

- [ ] T020 [US1] `categories/action.pyx`
### Unit 27: T021
Paths: sage-stubs/categories/coercion_methods.pyi, .agents/phases/phase-01-exempt.md

- [ ] T021 [US1] `sage-stubs/categories/coercion_methods.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`categories/coercion_methods.pyx`)
### Unit 28: T022
Paths: sage-stubs/categories/covariant_functorial_construction.pyi

- [ ] T022 [US1] `categories/covariant_functorial_construction.py`
### Unit 29: T023
Paths: sage-stubs/categories/functor.pyi

- [ ] T023 [US1] `categories/functor.pyx`
### Unit 30: T024
Paths: sage-stubs/categories/homset.pyi

- [ ] T024 [US1] `categories/homset.py`
### Unit 31: T025
Paths: sage-stubs/categories/homsets.pyi

- [ ] T025 [US1] `categories/homsets.py`
### Unit 32: T026
Paths: sage-stubs/categories/map.pyi

- [ ] T026 [US1] `categories/map.pyx`
### Unit 33: T027
Paths: sage-stubs/categories/morphism.pyi

- [ ] T027 [US1] `categories/morphism.pyx`
### Unit 34: T028
Paths: sage-stubs/categories/poor_man_map.pyi

- [ ] T028 [US1] `categories/poor_man_map.py`
### Unit 35: T029
Paths: sage-stubs/categories/pushout.pyi

- [ ] T029 [US1] `categories/pushout.py`
### Unit 36: T030
Paths: sage-stubs/structure/coerce.pyi

- [ ] T030 [US1] `structure/coerce.pyx`
### Unit 37: T031
Paths: sage-stubs/structure/coerce_actions.pyi

- [ ] T031 [US1] `structure/coerce_actions.pyx`
### Unit 38: T032
Paths: sage-stubs/structure/coerce_dict.pyi

- [ ] T032 [US1] `structure/coerce_dict.pyx`
### Unit 39: T033
Paths: sage-stubs/structure/coerce_exceptions.pyi

- [ ] T033 [US1] `structure/coerce_exceptions.py`
### Unit 40: T034
Paths: sage-stubs/structure/coerce_maps.pyi

- [ ] T034 [US1] `structure/coerce_maps.pyx`
### Unit 41: T035
Paths: typing_tests/category_kernel/homset.py

- [ ] T035 [US1] Group acceptance for Maps, homsets, functors and coercion: add the cases of spec.md for `Hom(ZZ, ZZ)`, `f(y)`, `g * f`, `n * m`, `m * m`, `f.post_compose(g)` and the unchecked `coerce_map_from` result to `typing_tests/category_kernel/homset.py`; it passes, and the full-tree comparison of the Acceptance section shows no new error.

## Group: Kernel decorators and Cython support

Group contracts: `typing_tests/category_kernel/decorators.py`.

### Unit 42: T036
Paths: sage-stubs/cpython/atexit.pyi

- [ ] T036 [US1] Remove `sage-stubs/cpython/atexit.pyi`: the pinned source has no `cpython/atexit.pyx` (removed between 10.10.beta8 and 11.0.beta5) and no stub imports it.
### Unit 43: T037
Paths: sage-stubs/cpython/builtin_types.pyi, .agents/phases/phase-01-exempt.md

- [ ] T037 [US1] `sage-stubs/cpython/builtin_types.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`cpython/builtin_types.pyx`)
### Unit 44: T038
Paths: sage-stubs/cpython/cython_metaclass.pyi, .agents/phases/phase-01-exempt.md

- [ ] T038 [US1] `sage-stubs/cpython/cython_metaclass.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`cpython/cython_metaclass.pyx`)
### Unit 45: T039
Paths: sage-stubs/cpython/debug.pyi

- [ ] T039 [US1] `cpython/debug.pyx`
### Unit 46: T040
Paths: sage-stubs/cpython/dict_del_by_value.pyi, .agents/phases/phase-01-exempt.md

- [ ] T040 [US1] `sage-stubs/cpython/dict_del_by_value.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`cpython/dict_del_by_value.pyx`)
### Unit 47: T041
Paths: sage-stubs/cpython/getattr.pyi

- [ ] T041 [US1] `cpython/getattr.pyx`
### Unit 48: T042
Paths: sage-stubs/cpython/string.pyi, .agents/phases/phase-01-exempt.md

- [ ] T042 [US1] `sage-stubs/cpython/string.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`cpython/string.pyx`)
### Unit 49: T043
Paths: sage-stubs/cpython/type.pyi

- [ ] T043 [US1] `cpython/type.pyx`
### Unit 50: T044
Paths: sage-stubs/misc/abstract_method.pyi

- [ ] T044 [US1] `misc/abstract_method.py`
### Unit 51: T045
Paths: sage-stubs/misc/bindable_class.pyi

- [ ] T045 [US1] `misc/bindable_class.py`
### Unit 52: T046
Paths: sage-stubs/misc/c3.pyi

- [ ] T046 [US1] `misc/c3.pyx`
### Unit 53: T047
Paths: sage-stubs/misc/c3_controlled.pyi

- [ ] T047 [US1] `misc/c3_controlled.pyx`
### Unit 54: T048
Paths: sage-stubs/misc/cachefunc.pyi

- [ ] T048 [US1] `misc/cachefunc.pyx`
### Unit 55: T049
Paths: sage-stubs/misc/classcall_metaclass.pyi

- [ ] T049 [US1] `misc/classcall_metaclass.pyx`
### Unit 56: T050
Paths: sage-stubs/misc/decorators.pyi

- [ ] T050 [US1] `misc/decorators.py`
### Unit 57: T051
Paths: sage-stubs/misc/fast_methods.pyi

- [ ] T051 [US1] `misc/fast_methods.pyx`
### Unit 58: T052
Paths: sage-stubs/misc/lazy_attribute.pyi

- [ ] T052 [US1] `misc/lazy_attribute.pyx`
### Unit 59: T053
Paths: sage-stubs/misc/lazy_import.pyi

- [ ] T053 [US1] `misc/lazy_import.pyx`
### Unit 60: T054
Paths: sage-stubs/misc/lazy_import_cache.pyi, .agents/phases/phase-01-exempt.md

- [ ] T054 [US1] `sage-stubs/misc/lazy_import_cache.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`misc/lazy_import_cache.py`)
### Unit 61: T055
Paths: sage-stubs/misc/method_decorator.pyi, .agents/phases/phase-01-exempt.md

- [ ] T055 [US1] `sage-stubs/misc/method_decorator.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`misc/method_decorator.py`)
### Unit 62: T056
Paths: typing_tests/category_kernel/decorators.py

- [ ] T056 [US1] Group acceptance for Kernel decorators and Cython support: add the cases of spec.md for `@cached_method` (`C().m()` is `int` under strict mode) to `typing_tests/category_kernel/decorators.py`; it passes, and the full-tree comparison of the Acceptance section shows no new error.

## Group: Other structure primitives

Group contracts: `typing_tests/category_kernel/structure_primitives.py`.

### Unit 63: T057
Paths: sage-stubs/structure/debug_options.pyi, .agents/phases/phase-01-exempt.md

- [ ] T057 [US1] `sage-stubs/structure/debug_options.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/debug_options.pyx`)
### Unit 64: T058
Paths: sage-stubs/structure/factorization.pyi

- [ ] T058 [US1] `structure/factorization.py`
### Unit 65: T059
Paths: sage-stubs/structure/factorization_integer.pyi

- [ ] T059 [US1] `structure/factorization_integer.py`
### Unit 66: T060
Paths: sage-stubs/structure/formal_sum.pyi

- [ ] T060 [US1] `structure/formal_sum.py`
### Unit 67: T061
Paths: sage-stubs/structure/gens_py.pyi

- [ ] T061 [US1] `structure/gens_py.py`
### Unit 68: T062
Paths: sage-stubs/structure/global_options.pyi

- [ ] T062 [US1] `structure/global_options.py`
### Unit 69: T063
Paths: sage-stubs/structure/list_clone.pyi

- [ ] T063 [US1] `structure/list_clone.pyx`
### Unit 70: T064
Paths: sage-stubs/structure/list_clone_demo.pyi, .agents/phases/phase-01-exempt.md

- [ ] T064 [US1] `sage-stubs/structure/list_clone_demo.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/list_clone_demo.pyx`)
### Unit 71: T065
Paths: sage-stubs/structure/list_clone_timings.pyi, .agents/phases/phase-01-exempt.md

- [ ] T065 [US1] `sage-stubs/structure/list_clone_timings.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/list_clone_timings.py`)
### Unit 72: T066
Paths: sage-stubs/structure/list_clone_timings_cy.pyi, .agents/phases/phase-01-exempt.md

- [ ] T066 [US1] `sage-stubs/structure/list_clone_timings_cy.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/list_clone_timings_cy.pyx`)
### Unit 73: T067
Paths: sage-stubs/structure/mutability.pyi

- [ ] T067 [US1] `structure/mutability.pyx`
### Unit 74: T068
Paths: sage-stubs/structure/nonexact.pyi

- [ ] T068 [US1] `structure/nonexact.py`
### Unit 75: T071
Paths: sage-stubs/structure/proof/proof.pyi, .agents/phases/phase-01-exempt.md

- [ ] T071 [US1] `sage-stubs/structure/proof/proof.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/proof/proof.py`)
### Unit 76: T072
Paths: sage-stubs/structure/richcmp.pyi

- [ ] T072 [US1] `structure/richcmp.pyx`
### Unit 77: T073
Paths: sage-stubs/structure/sequence.pyi

- [ ] T073 [US1] `structure/sequence.py`
### Unit 78: T074
Paths: sage-stubs/structure/set_factories.pyi

- [ ] T074 [US1] `structure/set_factories.py`
### Unit 79: T075
Paths: sage-stubs/structure/set_factories_example.pyi, .agents/phases/phase-01-exempt.md

- [ ] T075 [US1] `sage-stubs/structure/set_factories_example.pyi` — historical exemption: keep the exemption only if FR-006 holds (no Python-reachable consumer API); otherwise remove its bullet from `.agents/phases/phase-01-exempt.md` and give the stub full parity under module items 1-4 (`structure/set_factories_example.py`)
### Unit 80: T076
Paths: sage-stubs/structure/support_view.pyi

- [ ] T076 [US1] `structure/support_view.py`
### Unit 81: T077
Paths: typing_tests/category_kernel/structure_primitives.py

- [ ] T077 [US1] Group acceptance for Other structure primitives: add the cases of spec.md for `UniqueFactory` (`F(*args)`) to `typing_tests/category_kernel/structure_primitives.py`; it passes, and the full-tree comparison of the Acceptance section shows no new error.

## Feature acceptance

### Unit 82: T078
Paths: typing_tests/category_kernel/**, scripts/check_category_kernel.py

- [ ] T078 Verify the complete feature: the scenarios of spec.md pass in both analyzers; `scripts/check_category_kernel.py` passes; the full-tree comparison shows no new error; the coverage report lists every in-scope module of this feature as covered and each remaining exemption of this feature (FR-006) as exempt.
