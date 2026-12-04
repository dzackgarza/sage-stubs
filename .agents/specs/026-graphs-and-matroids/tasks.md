# Tasks: Graphs, matroids and quivers

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 019, 006 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Graph and matroid categories and subtrees (1/9: categories/graphs … categories/graphs): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/categories/graphs.pyi` — historical exemption; validate existing exported stub (`categories/graphs.py`)

- [ ] T002 [US1] Complete Graph and matroid categories and subtrees (2/9: graphs/asteroidal_triples … graphs/graph_generators): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `graphs/asteroidal_triples.pyx`
  - `graphs/bipartite_graph.py`
  - `graphs/bliss.pyx`
  - `graphs/centrality.pyx`
  - `graphs/chrompoly.pyx`
  - `graphs/cliquer.pyx`
  - `graphs/cographs.py`
  - `graphs/comparability.pyx`
  - `graphs/connectivity.pyx`
  - `graphs/convexity_properties.pyx`
  - `graphs/cycle_enumeration.py`
  - `graphs/digraph.py`
  - `graphs/digraph_generators.py`
  - `graphs/distances_all_pairs.pyx`
  - `graphs/domination.py`
  - `graphs/dot2tex_utils.py`
  - `graphs/edge_connectivity.pyx`
  - `graphs/generic_graph.py`
  - `graphs/generic_graph_pyx.pyx`
  - `graphs/genus.pyx`
  - `graphs/graph.py`
  - `graphs/graph_coloring.pyx`
  - `graphs/graph_database.py`
  - `graphs/graph_editor.py`
  - `graphs/graph_generators.py`

- [ ] T003 [US1] Complete Graph and matroid categories and subtrees (3/9: graphs/graph_generators_pyx … graphs/schnyder): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `graphs/graph_generators_pyx.pyx`
  - `graphs/graph_input.py`
  - `graphs/graph_latex.py`
  - `graphs/graph_list.py`
  - `graphs/graph_plot.py`
  - `graphs/graph_plot_js.py`
  - `graphs/hyperbolicity.pyx`
  - `graphs/hypergraph_generators.py`
  - `graphs/independent_sets.pyx`
  - `graphs/isgci.py`
  - `graphs/isoperimetric_inequalities.pyx`
  - `graphs/line_graph.pyx`
  - `graphs/lovasz_theta.py`
  - `graphs/matching.py`
  - `graphs/matching_covered_graph.py`
  - `graphs/matchpoly.pyx`
  - `graphs/mcqd.pyx`
  - `graphs/morphisms.py`
  - `graphs/orientations.py`
  - `graphs/partial_cube.py`
  - `graphs/path_enumeration.pyx`
  - `graphs/planarity.pyx`
  - `graphs/pq_trees.py`
  - `graphs/print_graphs.py`
  - `graphs/schnyder.py`

- [ ] T004 [US1] Complete Graph and matroid categories and subtrees (4/9: graphs/spanning_tree … graphs/weakly_chordal): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `graphs/spanning_tree.pyx`
  - `graphs/strongly_regular_db.pyx`
  - `graphs/traversals.pyx`
  - `graphs/tutte_polynomial.py`
  - `graphs/views.pyx`
  - `graphs/weakly_chordal.pyx`

- [ ] T005 [US1] Complete Graph and matroid categories and subtrees (5/9: graphs/base/boost_graph … graphs/base/static_sparse_graph): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `graphs/base/boost_graph.pyx`
  - `graphs/base/c_graph.pyx`
  - `graphs/base/dense_graph.pyx`
  - `graphs/base/graph_backends.pyx`
  - `graphs/base/overview.py`
  - `graphs/base/sparse_graph.pyx`
  - `graphs/base/static_dense_graph.pyx`
  - `graphs/base/static_sparse_backend.pyx`
  - `graphs/base/static_sparse_graph.pyx`

- [ ] T006 [US1] Complete Graph and matroid categories and subtrees (6/9: graphs/generators/basic … graphs/generators/world_map): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `graphs/generators/basic.py`
  - `graphs/generators/chessboard.py`
  - `graphs/generators/classical_geometries.py`
  - `graphs/generators/degree_sequence.py`
  - `graphs/generators/distance_regular.pyx`
  - `graphs/generators/families.py`
  - `graphs/generators/intersection.py`
  - `graphs/generators/luw_graphs.py`
  - `graphs/generators/platonic_solids.py`
  - `graphs/generators/random.py`
  - `graphs/generators/smallgraphs.py`
  - `graphs/generators/trees.pyx`
  - `graphs/generators/world_map.py`

- [ ] T007 [US1] Complete Graph and matroid categories and subtrees (7/9: graphs/graph_decompositions/bandwidth … graphs/graph_decompositions/vertex_separation): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `graphs/graph_decompositions/bandwidth.pyx`
  - `graphs/graph_decompositions/clique_separators.pyx`
  - `graphs/graph_decompositions/cutwidth.pyx`
  - `graphs/graph_decompositions/fast_digraph.pyx`
  - `graphs/graph_decompositions/graph_products.pyx`
  - `graphs/graph_decompositions/modular_decomposition.pyx`
  - `graphs/graph_decompositions/rankwidth.pyx`
  - `graphs/graph_decompositions/slice_decomposition.pyx`
  - `graphs/graph_decompositions/tdlib.pyx`
  - `graphs/graph_decompositions/tree_decomposition.pyx`
  - `graphs/graph_decompositions/vertex_separation.pyx`

- [ ] T008 [US1] Complete Graph and matroid categories and subtrees (8/9: matroids/advanced … matroids/transversal_matroid): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `matroids/advanced.py`
  - `matroids/basis_exchange_matroid.pyx`
  - `matroids/basis_matroid.pyx`
  - `matroids/catalog.py`
  - `matroids/chow_ring.py`
  - `matroids/chow_ring_ideal.py`
  - `matroids/circuit_closures_matroid.pyx`
  - `matroids/circuits_matroid.pyx`
  - `matroids/constructor.py`
  - `matroids/database_collections.py`
  - `matroids/database_matroids.py`
  - `matroids/dual_matroid.py`
  - `matroids/extension.pyx`
  - `matroids/flats_matroid.pyx`
  - `matroids/gammoid.py`
  - `matroids/graphic_matroid.pyx`
  - `matroids/lean_matrix.pyx`
  - `matroids/linear_matroid.pyx`
  - `matroids/matroid.pyx`
  - `matroids/matroids_catalog.py`
  - `matroids/matroids_plot_helpers.py`
  - `matroids/minor_matroid.py`
  - `matroids/rank_matroid.py`
  - `matroids/set_system.pyx`
  - `matroids/transversal_matroid.pyx`

- [ ] T009 [US1] Complete Graph and matroid categories and subtrees (9/9: matroids/union_matroid … matroids/utilities): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `matroids/union_matroid.pyx`
  - `matroids/unpickling.pyx`
  - `matroids/utilities.py`

- [ ] T010 [US1] Complete Quivers and sandpiles: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `quivers/algebra.py`
  - `quivers/algebra_elements.pyx`
  - `quivers/ar_quiver.py`
  - `quivers/homspace.py`
  - `quivers/morphism.py`
  - `quivers/path_semigroup.py`
  - `quivers/paths.pyx`
  - `quivers/representation.py`
  - `sandpiles/examples.py`
  - `sandpiles/sandpile.py`

## Phase 2: Feature acceptance

- [ ] T011 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Use existing graph connectivity/cycle regressions; check noninteger vertex labels, edge iterators, minors, matroid duals and quiver morphisms. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
