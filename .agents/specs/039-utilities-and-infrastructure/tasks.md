# Tasks: Utilities, containers, feature discovery and infrastructure

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 001, 002 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Shared miscellaneous utilities and data structures (1/7: data_structures/binary_search … data_structures/stream): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/data_structures/binary_search.pyi` — historical exemption; validate existing exported stub (`data_structures/binary_search.pyx`)
  - `data_structures/bitset.pyx`
  - `sage-stubs/data_structures/bitset_base.pyi` — historical exemption; validate existing exported stub (`data_structures/bitset_base.pyx`)
  - `data_structures/blas_dict.pyx`
  - `data_structures/bounded_integer_sequences.pyx`
  - `data_structures/list_of_pairs.pyx`
  - `data_structures/mutable_poset.py`
  - `sage-stubs/data_structures/pairing_heap.pyi` — historical exemption; validate existing exported stub (`data_structures/pairing_heap.pyx`)
  - `data_structures/stream.py`

- [ ] T002 [US1] Complete Shared miscellaneous utilities and data structures (2/7: ext/fast_callable … ext/memory): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `ext/fast_callable.pyx`
  - `ext/fast_eval.pyx`
  - `ext/memory.pyx`

- [ ] T003 [US1] Complete Shared miscellaneous utilities and data structures (3/7: misc/allocator … misc/gperftools): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/misc/allocator.pyi` — historical exemption; validate existing exported stub (`misc/allocator.pyx`)
  - `sage-stubs/misc/banner.pyi` — historical exemption; validate existing exported stub (`misc/banner.py`)
  - `sage-stubs/misc/benchmark.pyi` — historical exemption; validate existing exported stub (`misc/benchmark.py`)
  - `misc/binary_tree.pyx`
  - `misc/call.py`
  - `misc/callable_dict.pyx`
  - `sage-stubs/misc/citation.pyi` — historical exemption; validate existing exported stub (`misc/citation.pyx`)
  - `sage-stubs/misc/classgraph.pyi` — historical exemption; validate existing exported stub (`misc/classgraph.py`)
  - `sage-stubs/misc/compat.pyi` — historical exemption; validate existing exported stub (`misc/compat.py`)
  - `misc/constant_function.pyx`
  - `misc/converting_dict.py`
  - `sage-stubs/misc/copying.pyi` — historical exemption; validate existing exported stub (`misc/copying.py`)
  - `misc/cython.py`
  - `misc/defaults.py`
  - `misc/derivative.pyx`
  - `sage-stubs/misc/dev_tools.pyi` — historical exemption; validate existing exported stub (`misc/dev_tools.py`)
  - `sage-stubs/misc/edit_module.pyi` — historical exemption; validate existing exported stub (`misc/edit_module.py`)
  - `misc/element_with_label.py`
  - `sage-stubs/misc/explain_pickle.pyi` — historical exemption; validate existing exported stub (`misc/explain_pickle.py`)
  - `misc/flatten.py`
  - `misc/fpickle.pyx`
  - `misc/func_persist.py`
  - `misc/function_mangling.pyx`
  - `misc/functional.py`
  - `sage-stubs/misc/gperftools.pyi` — historical exemption; validate existing exported stub (`misc/gperftools.py`)

- [ ] T004 [US1] Complete Shared miscellaneous utilities and data structures (4/7: misc/html … misc/persist): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `misc/html.py`
  - `misc/inherit_comparison.pyx`
  - `sage-stubs/misc/inline_fortran.pyi` — historical exemption; validate existing exported stub (`misc/inline_fortran.py`)
  - `misc/instancedoc.pyx`
  - `misc/latex.py`
  - `misc/latex_macros.py`
  - `misc/latex_standalone.py`
  - `misc/lazy_format.py`
  - `misc/lazy_list.pyx`
  - `misc/lazy_string.pyx`
  - `misc/map_threaded.py`
  - `misc/mathml.py`
  - `misc/messaging.py`
  - `misc/misc.py`
  - `misc/misc_c.pyx`
  - `misc/mrange.py`
  - `misc/multireplace.py`
  - `misc/namespace_package.py`
  - `misc/nested_class.pyx`
  - `misc/object_multiplexer.py`
  - `misc/package.py`
  - `misc/package_dir.py`
  - `misc/pager.py`
  - `misc/parser.pyx`
  - `misc/persist.pyx`

- [ ] T005 [US1] Complete Shared miscellaneous utilities and data structures (5/7: misc/pickle_old … misc/stopgap): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `misc/pickle_old.pyx`
  - `misc/prandom.py`
  - `misc/profiler.py`
  - `sage-stubs/misc/proof.pyi` — historical exemption; validate existing exported stub (`misc/proof.py`)
  - `misc/python.py`
  - `misc/random_testing.py`
  - `misc/randstate.pyx`
  - `misc/remote_file.py`
  - `misc/repr.py`
  - `misc/reset.pyx`
  - `misc/rest_index_of_methods.py`
  - `misc/sage_eval.py`
  - `misc/sage_input.py`
  - `misc/sage_ostools.pyx`
  - `misc/sage_timeit.py`
  - `misc/sage_timeit_class.pyx`
  - `misc/sage_unittest.py`
  - `sage-stubs/misc/sagedoc.pyi` — historical exemption; validate existing exported stub (`misc/sagedoc.py`)
  - `misc/sagedoc_conf.py`
  - `misc/sageinspect.py`
  - `sage-stubs/misc/search.pyi` — historical exemption; validate existing exported stub (`misc/search.pyx`)
  - `misc/session.pyx`
  - `misc/sh.py`
  - `misc/sphinxify.py`
  - `misc/stopgap.pyx`

- [ ] T006 [US1] Complete Shared miscellaneous utilities and data structures (6/7: misc/superseded … misc/weak_dict): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/misc/superseded.pyi` — historical exemption; validate existing exported stub (`misc/superseded.py`)
  - `misc/table.py`
  - `misc/temporary_file.py`
  - `misc/timing.py`
  - `misc/trace.py`
  - `misc/unknown.py`
  - `misc/verbose.py`
  - `misc/viewer.py`
  - `misc/weak_dict.pyx`

- [ ] T007 [US1] Complete Shared miscellaneous utilities and data structures (7/7: parallel/decorate … parallel/use_fork): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `parallel/decorate.py`
  - `parallel/map_reduce.py`
  - `parallel/multiprocessing_sage.py`
  - `parallel/ncpus.py`
  - `parallel/parallelism.py`
  - `parallel/reference.py`
  - `parallel/use_fork.py`

- [ ] T008 [US1] Complete Feature discovery and runtime environment (1/6: env … version): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `env.py`
  - `version.py`

- [ ] T009 [US1] Complete Feature discovery and runtime environment (2/6: cli/__main__ … cli/version_cmd): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `cli/__main__.py`
  - `cli/eval_cmd.py`
  - `cli/interactive_shell_cmd.py`
  - `cli/notebook_cmd.py`
  - `cli/options.py`
  - `cli/run_file_cmd.py`
  - `cli/version_cmd.py`

- [ ] T010 [US1] Complete Feature discovery and runtime environment (3/6: ext_data/nbconvert/postprocess … ext_data/nbconvert/postprocess): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `ext_data/nbconvert/postprocess.py`

- [ ] T011 [US1] Complete Feature discovery and runtime environment (4/6: features/bitness … features/info): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `features/bitness.py`
  - `features/bliss.py`
  - `features/brial.py`
  - `features/build_feature.py`
  - `features/cddlib.py`
  - `features/coxeter3.py`
  - `features/csdp.py`
  - `features/cython.py`
  - `features/databases.py`
  - `features/dot2tex.py`
  - `features/dvipng.py`
  - `features/ecm.py`
  - `features/ffmpeg.py`
  - `features/flatter.py`
  - `features/four_ti_2.py`
  - `features/fricas.py`
  - `features/gap.py`
  - `features/gfan.py`
  - `features/giac.py`
  - `features/graph_generators.py`
  - `features/graph_genus.py` — missing stub at baseline
  - `features/graphviz.py`
  - `features/igraph.py`
  - `features/imagemagick.py`
  - `features/info.py`

- [ ] T012 [US1] Complete Feature discovery and runtime environment (5/6: features/interfaces … features/rankwidth): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `features/interfaces.py`
  - `features/internet.py`
  - `features/jmol.py`
  - `features/join_feature.py`
  - `features/kenzo.py`
  - `features/khoca.py`
  - `features/latex.py`
  - `features/latte.py`
  - `features/libbraiding.py` — missing stub at baseline
  - `features/libhomfly.py`
  - `features/lrs.py`
  - `features/mcqd.py`
  - `features/meataxe.py`
  - `features/meson_editable.py`
  - `features/mip_backends.py`
  - `features/msolve.py`
  - `features/nauty.py`
  - `features/normaliz.py`
  - `features/palp.py`
  - `features/pandoc.py`
  - `features/phitigra.py`
  - `features/pkg_systems.py`
  - `features/polymake.py`
  - `features/poppler.py`
  - `features/rankwidth.py`

- [ ] T013 [US1] Complete Feature discovery and runtime environment (6/6: features/rubiks … features/topcom): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `features/rubiks.py`
  - `features/sagemath.py`
  - `features/sat.py`
  - `features/singular.py`
  - `features/sirocco.py`
  - `features/sloane_database.py`
  - `features/sphinx.py`
  - `features/standard.py`
  - `sage-stubs/features/symengine_py.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `features/tdlib.py`
  - `features/threejs.py`
  - `features/topcom.py`

## Phase 2: Feature acceptance

- [ ] T014 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Check cache/decorator identity, iterator and container types, feature discovery and config/runtime helpers. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
