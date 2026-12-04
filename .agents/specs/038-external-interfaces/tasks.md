# Tasks: Remaining external library wrappers and interfaces

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 004, 034, 017 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Remaining native wrappers: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `libs/arb/arith.pyx`
  - `libs/braiding.pyx`
  - `libs/coxeter3/coxeter.pyx`
  - `libs/coxeter3/coxeter_group.py`
  - `libs/ecl.pyx`
  - `libs/eclib/constructor.py`
  - `libs/eclib/homspace.pyx`
  - `libs/eclib/interface.py`
  - `libs/eclib/mat.pyx`
  - `libs/eclib/mwrank.pyx`
  - `libs/eclib/newforms.pyx`
  - `libs/giac/giac.py`
  - `libs/gsl/array.pyx`
  - `libs/homfly.pyx`
  - `libs/lcalc/lcalc_Lfunction.pyx`
  - `libs/libecm.pyx`
  - `libs/lrcalc/lrcalc.py`
  - `libs/meataxe.pyx`
  - `libs/mpmath/utils.pyx`
  - `libs/sirocco.pyx`
  - `libs/symmetrica/symmetrica.pyx`

- [ ] T002 [US1] Complete External CAS interfaces (1/3: interfaces/abc … interfaces/macaulay2): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `interfaces/abc.py`
  - `interfaces/axiom.py`
  - `interfaces/ecm.py`
  - `interfaces/expect.py`
  - `interfaces/four_ti_2.py`
  - `interfaces/fricas.py`
  - `interfaces/fricas_translator.py`
  - `interfaces/frobby.py`
  - `interfaces/gap.py`
  - `interfaces/gap3.py`
  - `interfaces/gap_workspace.py`
  - `interfaces/genus2reduction.py`
  - `interfaces/gfan.py`
  - `interfaces/giac.py`
  - `interfaces/gnuplot.py`
  - `interfaces/gp.py`
  - `interfaces/interface.py`
  - `interfaces/jmoldata.py`
  - `interfaces/kash.py`
  - `interfaces/kenzo.py`
  - `interfaces/khoca.py`
  - `interfaces/latte.py`
  - `interfaces/lie.py`
  - `interfaces/lisp.py`
  - `interfaces/macaulay2.py`

- [ ] T003 [US1] Complete External CAS interfaces (2/3: interfaces/magma … interfaces/sage0): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `interfaces/magma.py`
  - `interfaces/magma_free.py`
  - `interfaces/maple.py`
  - `interfaces/mathematica.py`
  - `interfaces/mathics.py`
  - `interfaces/matlab.py`
  - `interfaces/maxima.py`
  - `interfaces/maxima_abstract.py`
  - `interfaces/maxima_lib.py`
  - `interfaces/mupad.py`
  - `interfaces/mwrank.py`
  - `interfaces/octave.py`
  - `interfaces/phc.py`
  - `interfaces/polymake.py`
  - `interfaces/povray.py`
  - `interfaces/process.pyx`
  - `interfaces/psage.py`
  - `interfaces/python_internal.py` — missing stub at baseline
  - `interfaces/qepcad.py`
  - `interfaces/quit.py`
  - `interfaces/r.py`
  - `interfaces/read_data.py`
  - `interfaces/regina.py`
  - `interfaces/rubik.py`
  - `interfaces/sage0.py`

- [ ] T004 [US1] Complete External CAS interfaces (3/3: interfaces/sagespawn … interfaces/tides): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `interfaces/sagespawn.pyx`
  - `interfaces/scilab.py`
  - `interfaces/singular.py`
  - `interfaces/snappy.py` — missing stub at baseline
  - `interfaces/sympy.py`
  - `interfaces/sympy_wrapper.py`
  - `interfaces/tab_completion.py`
  - `interfaces/tachyon.py`
  - `interfaces/tides.py`

## Phase 2: Feature acceptance

- [ ] T005 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Verify Sage-to-external and external-to-Sage conversions, native wrapper return types and subprocess/interface-specific errors. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
