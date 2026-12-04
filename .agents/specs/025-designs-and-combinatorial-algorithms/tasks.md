# Tasks: Designs, cluster quivers and residual combinatorial algorithms

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 019, 021, 020, 009 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Designs and combinatorial matrices: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/designs/MOLS_handbook_data.py`
  - `combinat/designs/bibd.py`
  - `combinat/designs/block_design.py`
  - `combinat/designs/covering_array.py`
  - `combinat/designs/covering_design.py`
  - `combinat/designs/database.py`
  - `combinat/designs/design_catalog.py`
  - `combinat/designs/designs_pyx.pyx`
  - `combinat/designs/difference_family.py`
  - `combinat/designs/difference_matrices.py`
  - `combinat/designs/evenly_distributed_sets.pyx`
  - `combinat/designs/ext_rep.py`
  - `combinat/designs/gen_quadrangles_with_spread.pyx`
  - `combinat/designs/group_divisible_designs.py`
  - `combinat/designs/incidence_structures.py`
  - `combinat/designs/latin_squares.py`
  - `combinat/designs/orthogonal_arrays.py`
  - `combinat/designs/orthogonal_arrays_build_recursive.py`
  - `combinat/designs/orthogonal_arrays_find_recursive.pyx`
  - `combinat/designs/resolvable_bibd.py`
  - `combinat/designs/steiner_quadruple_systems.py`
  - `combinat/designs/subhypergraph_search.pyx`
  - `combinat/designs/twographs.py`
  - `combinat/matrices/dancing_links.pyx`
  - `combinat/matrices/dlxcpp.py`
  - `combinat/matrices/hadamard_matrix.py`
  - `combinat/matrices/latin.py`

- [ ] T002 [US1] Complete Cluster and path tableau constructions: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/cluster_algebra_quiver/cluster_seed.py`
  - `combinat/cluster_algebra_quiver/interact.py`
  - `combinat/cluster_algebra_quiver/mutation_class.py`
  - `combinat/cluster_algebra_quiver/mutation_type.py`
  - `combinat/cluster_algebra_quiver/quiver.py`
  - `combinat/cluster_algebra_quiver/quiver_mutation_type.py`
  - `combinat/path_tableaux/catalog.py`
  - `combinat/path_tableaux/dyck_path.py`
  - `combinat/path_tableaux/frieze.py`
  - `combinat/path_tableaux/path_tableau.py`
  - `combinat/path_tableaux/semistandard.py`

- [ ] T003 [US1] Complete Remaining combinatorial source modules (1/3: combinat/affine_permutation … combinat/gelfand_tsetlin_patterns): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/affine_permutation.py`
  - `combinat/algebraic_combinatorics.py`
  - `sage-stubs/combinat/all.pyi` — excluded/re-export source; validate runtime export (`combinat/all.py`)
  - `combinat/alternating_sign_matrix.py`
  - `combinat/baxter_permutations.py`
  - `combinat/bijectionist.py`
  - `combinat/binary_recurrence_sequences.py`
  - `combinat/blob_algebra.py`
  - `combinat/catalog_partitions.py`
  - `combinat/cluster_complex.py`
  - `combinat/combinatorial_map.py`
  - `combinat/constellation.py`
  - `combinat/core.py`
  - `combinat/cyclic_sieving_phenomenon.py`
  - `combinat/debruijn_sequence.pyx`
  - `combinat/degree_sequences.pyx`
  - `combinat/diagram.py`
  - `combinat/dlx.py`
  - `combinat/e_one_star.py`
  - `combinat/enumeration_mod_permgroup.pyx`
  - `combinat/finite_state_machine.py`
  - `combinat/finite_state_machine_generators.py`
  - `combinat/fully_commutative_elements.py`
  - `combinat/fully_packed_loop.py`
  - `combinat/gelfand_tsetlin_patterns.py`

- [ ] T004 [US1] Complete Remaining combinatorial source modules (2/3: combinat/graph_path … combinat/restricted_growth): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/graph_path.py`
  - `combinat/gray_codes.py`
  - `combinat/growth.py`
  - `combinat/hillman_grassl.py`
  - `combinat/integer_vectors_mod_permgroup.py`
  - `combinat/interval_posets.py`
  - `combinat/kazhdan_lusztig.py`
  - `combinat/knutson_tao_puzzles.py`
  - `combinat/misc.py`
  - `combinat/multiset_partition_into_sets_ordered.py`
  - `combinat/necklace.py`
  - `combinat/non_decreasing_parking_function.py`
  - `combinat/nu_dyck_word.py`
  - `combinat/nu_tamari_lattice.py`
  - `combinat/output.py`
  - `combinat/parallelogram_polyomino.py`
  - `combinat/parking_functions.py`
  - `combinat/partition_kleshchev.py`
  - `combinat/perfect_matching.py`
  - `combinat/plane_partition.py`
  - `combinat/quickref.py`
  - `combinat/recognizable_series.py`
  - `combinat/regular_sequence.py`
  - `combinat/regular_sequence_bounded.py`
  - `combinat/restricted_growth.py`

- [ ] T005 [US1] Complete Remaining combinatorial source modules (3/3: combinat/ribbon … combinat/yang_baxter_graph): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/ribbon.py`
  - `combinat/shard_order.py`
  - `combinat/shuffle.py`
  - `combinat/sidon_sets.py`
  - `combinat/similarity_class_type.py`
  - `combinat/sine_gordon.py`
  - `combinat/six_vertex_model.py`
  - `combinat/sloane_functions.py`
  - `combinat/subsets_hereditary.py`
  - `combinat/subsets_pairwise.py`
  - `combinat/subword.py`
  - `combinat/subword_complex.py`
  - `combinat/subword_complex_c.pyx`
  - `combinat/t_sequences.py`
  - `combinat/tamari_blossoming_tree.py`
  - `combinat/tamari_lattices.py`
  - `combinat/tiling.py`
  - `combinat/tools.py`
  - `combinat/triangles_FHM.py`
  - `combinat/tutorial.py`
  - `combinat/yang_baxter_graph.py`

## Phase 2: Feature acceptance

- [ ] T006 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Check block and point label types, design incidence matrices, cluster mutation, finite-state transitions and construction-specific result types. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
