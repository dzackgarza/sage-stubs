# Tasks: Plotting, REPL, documentation and remaining nonmathematical surface

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 039, 034, 037, 038 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Plot and interactive presentation (1/5: interacts/algebra … interacts/statistics): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `interacts/algebra.py`
  - `interacts/calculus.py`
  - `interacts/fractals.py`
  - `interacts/geometry.py`
  - `interacts/library.py`
  - `interacts/library_cython.pyx`
  - `interacts/statistics.py`

- [ ] T002 [US1] Complete Plot and interactive presentation (2/5: plot/animate … plot/polygon): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `plot/animate.py`
  - `plot/arc.py`
  - `plot/arrow.py`
  - `plot/bar_chart.py`
  - `plot/bezier_path.py`
  - `plot/circle.py`
  - `plot/colors.py`
  - `plot/complex_plot.pyx`
  - `plot/contour_plot.py`
  - `plot/density_plot.py`
  - `plot/disk.py`
  - `plot/ellipse.py`
  - `plot/graphics.py`
  - `plot/histogram.py`
  - `plot/hyperbolic_arc.py`
  - `plot/hyperbolic_polygon.py`
  - `plot/hyperbolic_regular_polygon.py`
  - `plot/line.py`
  - `plot/matrix_plot.py`
  - `plot/misc.py`
  - `plot/multigraphics.py`
  - `plot/plot.py`
  - `plot/plot_field.py`
  - `plot/point.py`
  - `plot/polygon.py`

- [ ] T003 [US1] Complete Plot and interactive presentation (3/5: plot/primitive … plot/text): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `plot/primitive.py`
  - `plot/scatter_plot.py`
  - `plot/step.py`
  - `plot/streamline_plot.py`
  - `plot/text.py`

- [ ] T004 [US1] Complete Plot and interactive presentation (4/5: plot/plot3d/base … plot/plot3d/tri_plot): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `plot/plot3d/base.pyx`
  - `plot/plot3d/implicit_plot3d.py`
  - `plot/plot3d/implicit_surface.pyx`
  - `plot/plot3d/index_face_set.pyx`
  - `plot/plot3d/introduction.py`
  - `plot/plot3d/list_plot3d.py`
  - `plot/plot3d/parametric_plot3d.py`
  - `plot/plot3d/parametric_surface.pyx`
  - `plot/plot3d/platonic.py`
  - `plot/plot3d/plot3d.py`
  - `plot/plot3d/plot_field3d.py`
  - `plot/plot3d/revolution_plot3d.py`
  - `plot/plot3d/shapes.pyx`
  - `plot/plot3d/shapes2.py`
  - `plot/plot3d/tachyon.py`
  - `plot/plot3d/texture.py`
  - `plot/plot3d/transform.pyx`
  - `plot/plot3d/tri_plot.py`

- [ ] T005 [US1] Complete Plot and interactive presentation (5/5: typeset/ascii_art … typeset/unicode_characters): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `typeset/ascii_art.py`
  - `typeset/character_art.py`
  - `typeset/character_art_factory.py`
  - `typeset/symbols.py`
  - `typeset/unicode_art.py`
  - `typeset/unicode_characters.py`

- [ ] T006 [US1] Complete Database, REPL and test/development interfaces (1/12: databases/conway … databases/symbolic_data): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `databases/conway.py`
  - `databases/cremona.py`
  - `databases/cubic_hecke_db.py`
  - `databases/cunningham_tables.py`
  - `databases/db_class_polynomials.py`
  - `databases/db_modular_polynomials.py`
  - `databases/findstat.py`
  - `databases/jones.py`
  - `databases/knotinfo_db.py`
  - `databases/odlyzko.py`
  - `databases/oeis.py`
  - `databases/sloane.py`
  - `databases/sql_db.py`
  - `databases/stein_watkins.py`
  - `databases/symbolic_data.py`

- [ ] T007 [US1] Complete Database, REPL and test/development interfaces (2/12: doctest/__main__ … doctest/util): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `doctest/__main__.py`
  - `doctest/check_tolerance.py`
  - `doctest/control.py`
  - `doctest/external.py`
  - `doctest/fixtures.py`
  - `doctest/forker.py`
  - `doctest/marked_output.py`
  - `doctest/parsing.py`
  - `doctest/reporting.py`
  - `doctest/rif_tol.py`
  - `doctest/sources.py`
  - `doctest/test.py`
  - `doctest/util.py`

- [ ] T008 [US1] Complete Database, REPL and test/development interfaces (3/12: repl/attach … repl/user_globals): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `repl/attach.py`
  - `repl/configuration.py`
  - `repl/image.py`
  - `repl/inputhook.py`
  - `repl/interface_magic.py`
  - `repl/interpreter.py`
  - `repl/ipython_extension.py`
  - `repl/ipython_tests.py`
  - `repl/load.py`
  - `repl/preparse.py`
  - `repl/prompts.py`
  - `repl/user_globals.py`

- [ ] T009 [US1] Complete Database, REPL and test/development interfaces (4/12: repl/display/fancy_repr … repl/display/util): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `repl/display/fancy_repr.py`
  - `repl/display/formatter.py`
  - `repl/display/jsmol_iframe.py`
  - `repl/display/pretty_print.py`
  - `repl/display/util.py`

- [ ] T010 [US1] Complete Database, REPL and test/development interfaces (5/12: repl/ipython_kernel/__main__ … repl/ipython_kernel/widgets_sagenb): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `repl/ipython_kernel/__main__.py`
  - `repl/ipython_kernel/all_jupyter.py`
  - `repl/ipython_kernel/install.py`
  - `repl/ipython_kernel/interact.py`
  - `repl/ipython_kernel/kernel.py`
  - `repl/ipython_kernel/widgets.py`
  - `repl/ipython_kernel/widgets_sagenb.py`

- [ ] T011 [US1] Complete Database, REPL and test/development interfaces (6/12: repl/rich_output/backend_base … repl/rich_output/pretty_print): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `repl/rich_output/backend_base.py`
  - `repl/rich_output/backend_doctest.py`
  - `repl/rich_output/backend_emacs.py`
  - `repl/rich_output/backend_ipython.py`
  - `repl/rich_output/buffer.py`
  - `repl/rich_output/display_manager.py`
  - `repl/rich_output/output_basic.py`
  - `repl/rich_output/output_browser.py`
  - `repl/rich_output/output_catalog.py`
  - `repl/rich_output/output_graphics.py`
  - `repl/rich_output/output_graphics3d.py`
  - `repl/rich_output/output_video.py`
  - `repl/rich_output/preferences.py`
  - `repl/rich_output/pretty_print.py`

- [ ] T012 [US1] Complete Database, REPL and test/development interfaces (7/12: tests/article_heuberger_krenn_kropf_fsm-in-sage … tests/sympy): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `tests/article_heuberger_krenn_kropf_fsm-in-sage.py`
  - `tests/arxiv_0812_2725.py`
  - `tests/benchmark.py`
  - `tests/book_schilling_zabrocki_kschur_primer.py`
  - `tests/book_stein_ent.py`
  - `tests/book_stein_modform.py`
  - `tests/combinatorial_hopf_algebras.py`
  - `tests/cython.pyx`
  - `tests/finite_poset.py`
  - `tests/functools_partial_src.py`
  - `tests/gosper-sum.py`
  - `tests/lazy_imports.py`
  - `tests/modular_group_cohomology.py`
  - `tests/numpy.py`
  - `tests/parigp.py`
  - `tests/startup.py`
  - `tests/stl_vector.pyx`
  - `tests/symbolic-series.py`
  - `tests/sympy.py`

- [ ] T013 [US1] Complete Database, REPL and test/development interfaces (8/12: tests/books/computational_mathematics_with_sagemath/calculus_doctest … tests/books/computational_mathematics_with_sagemath/recequadiff_doctest): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `tests/books/computational_mathematics_with_sagemath/calculus_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/combinat_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/domaines_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/float_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/graphique_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/graphtheory_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/integration_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/linalg_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/linsolve_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/lp_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/mpoly_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/nonlinear_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/numbertheory_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/polynomes_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/premierspas_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/programmation_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/recequadiff_doctest.py`

- [ ] T014 [US1] Complete Database, REPL and test/development interfaces (9/12: tests/books/computational_mathematics_with_sagemath/sol/calculus_doctest … tests/books/computational_mathematics_with_sagemath/sol/recequadiff_doctest): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `tests/books/computational_mathematics_with_sagemath/sol/calculus_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/sol/combinat_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/sol/domaines_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/sol/float_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/sol/graphique_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/sol/graphtheory_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/sol/integration_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/sol/linalg_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/sol/linsolve_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/sol/lp_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/sol/mpoly_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/sol/nonlinear_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/sol/numbertheory_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/sol/polynomes_doctest.py`
  - `tests/books/computational_mathematics_with_sagemath/sol/recequadiff_doctest.py`

- [ ] T015 [US1] Complete Database, REPL and test/development interfaces (10/12: tests/books/judson_abstract_algebra/actions-sage … tests/books/judson_abstract_algebra/vect-sage): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `tests/books/judson_abstract_algebra/actions-sage.py`
  - `tests/books/judson_abstract_algebra/actions-sage-exercises.py`
  - `tests/books/judson_abstract_algebra/algcodes-sage.py`
  - `tests/books/judson_abstract_algebra/boolean-sage.py`
  - `tests/books/judson_abstract_algebra/cosets-sage.py`
  - `tests/books/judson_abstract_algebra/cosets-sage-exercises.py`
  - `tests/books/judson_abstract_algebra/crypt-sage.py`
  - `tests/books/judson_abstract_algebra/cyclic-sage.py`
  - `tests/books/judson_abstract_algebra/domains-sage.py`
  - `tests/books/judson_abstract_algebra/fields-sage.py`
  - `tests/books/judson_abstract_algebra/finite-sage.py`
  - `tests/books/judson_abstract_algebra/galois-sage.py`
  - `tests/books/judson_abstract_algebra/groups-sage.py`
  - `tests/books/judson_abstract_algebra/homomorph-sage.py`
  - `tests/books/judson_abstract_algebra/homomorph-sage-exercises.py`
  - `tests/books/judson_abstract_algebra/integers-sage.py`
  - `tests/books/judson_abstract_algebra/isomorph-sage.py`
  - `tests/books/judson_abstract_algebra/normal-sage.py`
  - `tests/books/judson_abstract_algebra/permute-sage.py`
  - `tests/books/judson_abstract_algebra/poly-sage.py`
  - `tests/books/judson_abstract_algebra/rings-sage.py`
  - `tests/books/judson_abstract_algebra/sets-sage.py`
  - `tests/books/judson_abstract_algebra/struct-sage.py`
  - `tests/books/judson_abstract_algebra/sylow-sage.py`
  - `tests/books/judson_abstract_algebra/vect-sage.py`

- [ ] T016 [US1] Complete Database, REPL and test/development interfaces (11/12: tests/books/judson_abstract_algebra/vect-sage-exercises … tests/books/judson_abstract_algebra/vect-sage-exercises): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `tests/books/judson_abstract_algebra/vect-sage-exercises.py`

- [ ] T017 [US1] Complete Database, REPL and test/development interfaces (12/12: tests/memcheck/run_tests … tests/memcheck/verify_no_leak): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `tests/memcheck/run_tests.py`
  - `tests/memcheck/run_tests_in_valgrind.py`
  - `tests/memcheck/symbolic_expression.py`
  - `tests/memcheck/verify_no_leak.py`

## Phase 2: Feature acceptance

- [ ] T018 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Check graphics and graphics arrays, plot parameter overloads, database queries and REPL/tooling result types. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
