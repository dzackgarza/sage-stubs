# Tasks: Combinatorial enumeration and primitive objects

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 002, 003, 005 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Enumeration and partitions (1/3: combinat/SJT … combinat/q_bernoulli): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/SJT.py`
  - `combinat/backtrack.py`
  - `combinat/cartesian_product.py`
  - `combinat/colored_permutations.py`
  - `combinat/combinat.py`
  - `combinat/combinat_cython.pyx`
  - `combinat/combination.py`
  - `combinat/composition.py`
  - `combinat/composition_signed.py`
  - `combinat/counting.py`
  - `combinat/decorated_permutation.py`
  - `combinat/derangements.py`
  - `combinat/enumerated_sets.py`
  - `combinat/expnums.pyx`
  - `combinat/fast_vector_partitions.pyx`
  - `combinat/integer_matrices.py`
  - `combinat/integer_vector.py`
  - `combinat/integer_vector_weighted.py`
  - `combinat/partition.py`
  - `combinat/partition_tuple.py`
  - `combinat/partitions.pyx`
  - `combinat/permutation.py`
  - `combinat/permutation_cython.pyx`
  - `combinat/q_analogues.py`
  - `combinat/q_bernoulli.pyx`

- [ ] T002 [US1] Complete Enumeration and partitions (2/3: combinat/ranker … combinat/vector_partition): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/ranker.py`
  - `combinat/set_partition.py`
  - `combinat/set_partition_iterator.pyx`
  - `combinat/set_partition_ordered.py`
  - `combinat/skew_partition.py`
  - `combinat/subset.py`
  - `combinat/superpartition.py`
  - `combinat/tuple.py`
  - `combinat/vector_partition.py`

- [ ] T003 [US1] Complete Enumeration and partitions (3/3: combinat/integer_lists/base … combinat/integer_lists/nn): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/integer_lists/base.pyx`
  - `combinat/integer_lists/invlex.pyx`
  - `combinat/integer_lists/lists.py`
  - `combinat/integer_lists/nn.py`

- [ ] T004 [US1] Complete Words, tableaux and trees (1/2: combinat/abstract_tree … combinat/tableau_tuple): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/abstract_tree.py`
  - `combinat/binary_tree.py`
  - `combinat/composition_tableau.py`
  - `combinat/dyck_word.py`
  - `combinat/k_tableau.py`
  - `combinat/lr_tableau.py`
  - `combinat/ordered_tree.py`
  - `combinat/quasi_ribbon_tableau.py` — missing stub at baseline
  - `combinat/ribbon_shaped_tableau.py`
  - `combinat/ribbon_tableau.py`
  - `combinat/rooted_tree.py`
  - `combinat/rsk.py`
  - `combinat/shifted_primed_tableau.py`
  - `combinat/skew_tableau.py`
  - `combinat/super_tableau.py`
  - `combinat/tableau.py`
  - `combinat/tableau_residues.py`
  - `combinat/tableau_tuple.py`

- [ ] T005 [US1] Complete Words, tableaux and trees (2/2: combinat/words/abstract_word … combinat/words/words): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/words/abstract_word.py`
  - `combinat/words/alphabet.py`
  - `combinat/words/finite_word.py`
  - `combinat/words/infinite_word.py`
  - `combinat/words/lyndon_word.py`
  - `combinat/words/morphic.py`
  - `combinat/words/morphism.py`
  - `combinat/words/paths.py`
  - `combinat/words/shuffle_product.py`
  - `combinat/words/suffix_trees.py`
  - `combinat/words/word.py`
  - `combinat/words/word_char.pyx`
  - `combinat/words/word_datatypes.pyx`
  - `combinat/words/word_generators.py`
  - `combinat/words/word_infinite_datatypes.py`
  - `combinat/words/word_options.py`
  - `combinat/words/words.py`

- [ ] T006 [US1] Complete Posets and lattice categories: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/finite_lattice_posets.py`
  - `categories/finite_posets.py`
  - `categories/lattice_posets.py`
  - `categories/posets.py`
  - `sage-stubs/combinat/posets/all.pyi` — excluded/re-export source; validate runtime export (`combinat/posets/all.py`)
  - `combinat/posets/bubble_shuffle.py`
  - `combinat/posets/cartesian_product.py`
  - `combinat/posets/chute_move.py` — missing stub at baseline
  - `combinat/posets/d_complete.py`
  - `combinat/posets/elements.py`
  - `combinat/posets/forest.py`
  - `combinat/posets/hasse_cython.pyx`
  - `combinat/posets/hasse_cython_flint.pyx`
  - `combinat/posets/hasse_diagram.py`
  - `combinat/posets/hochschild_lattice.py`
  - `combinat/posets/incidence_algebras.py`
  - `combinat/posets/lattices.py`
  - `combinat/posets/linear_extension_iterator.pyx`
  - `combinat/posets/linear_extensions.py`
  - `combinat/posets/mobile.py`
  - `combinat/posets/moebius_algebra.py`
  - `combinat/posets/poset_examples.py`
  - `combinat/posets/posets.py`
  - `combinat/posets/sashes.py`

- [ ] T007 [US1] Complete Tableau and word monoids: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `monoids/hypoplactic_monoid.py` — missing stub at baseline
  - `monoids/plactic_monoid.py` — missing stub at baseline

## Phase 2: Feature acceptance

- [ ] T008 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Check partitions/compositions, permutations on noninteger labels, tableaux and words, enumeration and rank/unrank, parent membership and explicit construction. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
