# Tasks: Coding, cryptography and discrete optimization

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 026, 007, 010 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Coding and cryptography (1/10: coding/abstract_code … coding/hamming_code): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `coding/abstract_code.py`
  - `coding/ag_code.py`
  - `coding/ag_code_decoders.pyx`
  - `coding/bch_code.py`
  - `coding/binary_code.pyx`
  - `coding/bounds_catalog.py`
  - `coding/channel.py`
  - `coding/channels_catalog.py`
  - `coding/code_bounds.py`
  - `coding/code_constructions.py`
  - `coding/codes_catalog.py`
  - `coding/cyclic_code.py`
  - `coding/databases.py`
  - `coding/decoder.py`
  - `coding/decoders_catalog.py`
  - `coding/delsarte_bounds.py`
  - `coding/encoder.py`
  - `coding/encoders_catalog.py`
  - `coding/extended_code.py`
  - `coding/gabidulin_code.py`
  - `coding/golay_code.py`
  - `coding/goppa_code.py`
  - `coding/grs_code.py`
  - `coding/guava.py`
  - `coding/hamming_code.py`

- [ ] T002 [US1] Complete Coding and cryptography (2/10: coding/information_set_decoder … coding/two_weight_db): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `coding/information_set_decoder.py`
  - `coding/kasami_codes.pyx`
  - `coding/linear_code.py`
  - `coding/linear_code_no_metric.py`
  - `coding/linear_rank_metric.py`
  - `coding/parity_check_code.py`
  - `coding/punctured_code.py`
  - `coding/reed_muller_code.py`
  - `coding/self_dual_codes.py`
  - `coding/subfield_subcode.py`
  - `coding/two_weight_db.py`

- [ ] T003 [US1] Complete Coding and cryptography (3/10: coding/codecan/autgroup_can_label … coding/codecan/codecan): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `coding/codecan/autgroup_can_label.pyx`
  - `coding/codecan/codecan.pyx`

- [ ] T004 [US1] Complete Coding and cryptography (4/10: coding/guruswami_sudan/gs_decoder … coding/guruswami_sudan/utils): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `coding/guruswami_sudan/gs_decoder.py`
  - `coding/guruswami_sudan/interpolation.py`
  - `coding/guruswami_sudan/utils.py`

- [ ] T005 [US1] Complete Coding and cryptography (5/10: coding/source_coding/huffman … coding/source_coding/huffman): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `coding/source_coding/huffman.py`

- [ ] T006 [US1] Complete Coding and cryptography (6/10: crypto/boolean_function … crypto/util): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `crypto/boolean_function.pyx`
  - `crypto/cipher.py`
  - `crypto/classical.py`
  - `crypto/classical_cipher.py`
  - `crypto/cryptosystem.py`
  - `crypto/lattice.py`
  - `crypto/lfsr.py`
  - `crypto/lwe.py`
  - `crypto/sbox.pyx`
  - `crypto/sboxes.py`
  - `crypto/stream.py`
  - `crypto/stream_cipher.py`
  - `crypto/util.py`

- [ ] T007 [US1] Complete Coding and cryptography (7/10: crypto/block_cipher/des … crypto/block_cipher/sdes): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `crypto/block_cipher/des.py`
  - `crypto/block_cipher/miniaes.py`
  - `crypto/block_cipher/present.py`
  - `crypto/block_cipher/sdes.py`

- [ ] T008 [US1] Complete Coding and cryptography (8/10: crypto/mq/mpolynomialsystemgenerator … crypto/mq/sr): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `crypto/mq/mpolynomialsystemgenerator.py`
  - `crypto/mq/rijndael_gf.py`
  - `crypto/mq/sbox.py`
  - `crypto/mq/sr.py`

- [ ] T009 [US1] Complete Coding and cryptography (9/10: crypto/public_key/blum_goldwasser … crypto/public_key/blum_goldwasser): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `crypto/public_key/blum_goldwasser.py`

- [ ] T010 [US1] Complete Coding and cryptography (10/10: crypto/public_key/key_exchange/finite_field_diffie_hellman … crypto/public_key/key_exchange/sidh): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `crypto/public_key/key_exchange/finite_field_diffie_hellman.py`
  - `crypto/public_key/key_exchange/key_exchange_base.py`
  - `crypto/public_key/key_exchange/sidh.py`

- [ ] T011 [US1] Complete SAT, game theory and discrete applied domains: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `game_theory/catalog.py`
  - `game_theory/catalog_normal_form_games.py`
  - `game_theory/cooperative_game.py`
  - `game_theory/matching_game.py`
  - `game_theory/normal_form_game.py`
  - `game_theory/parser.py`
  - `games/hexad.py`
  - `games/quantumino.py`
  - `games/sudoku.py`
  - `games/sudoku_backtrack.pyx`
  - `logic/booleval.py`
  - `logic/boolformula.py`
  - `logic/logic.py`
  - `logic/logicparser.py`
  - `logic/logictable.py`
  - `logic/propcalc.py`
  - `sat/boolean_polynomials.py`
  - `sat/converters/anf2cnf.py`
  - `sat/converters/polybori.py`
  - `sat/solvers/cryptominisat.py`
  - `sat/solvers/dimacs.py`
  - `sat/solvers/picosat.py`
  - `sat/solvers/sat_lp.py`
  - `sat/solvers/satsolver.pyx`

## Phase 2: Feature acceptance

- [ ] T012 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Check encoder/decoder types, syndrome and distance, finite-field cryptographic operations, SAT solver assignment and optimization output. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
