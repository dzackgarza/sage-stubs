# Tasks: Convex, polyhedral and lattice geometry

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 015, 009, 011 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Polyhedron core and backends (1/5: categories/polyhedra … categories/polyhedra): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/categories/polyhedra.pyi` — historical exemption; validate existing exported stub (`categories/polyhedra.py`)

- [ ] T002 [US1] Complete Polyhedron core and backends (2/5: geometry/polyhedron/backend_cdd … geometry/polyhedron/double_description_inhomogeneous): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `geometry/polyhedron/backend_cdd.py`
  - `geometry/polyhedron/backend_cdd_rdf.py`
  - `geometry/polyhedron/backend_field.py`
  - `geometry/polyhedron/backend_normaliz.py`
  - `geometry/polyhedron/backend_number_field.py`
  - `geometry/polyhedron/backend_polymake.py`
  - `geometry/polyhedron/backend_ppl.py`
  - `geometry/polyhedron/base.py`
  - `geometry/polyhedron/base0.py`
  - `geometry/polyhedron/base1.py`
  - `geometry/polyhedron/base2.py`
  - `geometry/polyhedron/base3.py`
  - `geometry/polyhedron/base4.py`
  - `geometry/polyhedron/base5.py`
  - `geometry/polyhedron/base6.py`
  - `geometry/polyhedron/base7.py`
  - `geometry/polyhedron/base_QQ.py`
  - `geometry/polyhedron/base_RDF.py`
  - `geometry/polyhedron/base_ZZ.py`
  - `geometry/polyhedron/base_mutable.py`
  - `geometry/polyhedron/base_number_field.py`
  - `geometry/polyhedron/cdd_file_format.py`
  - `geometry/polyhedron/constructor.py`
  - `geometry/polyhedron/double_description.py`
  - `geometry/polyhedron/double_description_inhomogeneous.py`

- [ ] T003 [US1] Complete Polyhedron core and backends (3/5: geometry/polyhedron/face … geometry/polyhedron/representation): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `geometry/polyhedron/face.py`
  - `geometry/polyhedron/generating_function.py`
  - `geometry/polyhedron/lattice_euclidean_group_element.py`
  - `geometry/polyhedron/library.py`
  - `geometry/polyhedron/misc.py`
  - `geometry/polyhedron/palp_database.py`
  - `geometry/polyhedron/parent.py` — 573ead7 changed `sage-stubs/geometry/polyhedron/parent.pyi`. Re-derive widened signatures from the pinned source.
  - `geometry/polyhedron/plot.py`
  - `geometry/polyhedron/ppl_lattice_polygon.py`
  - `geometry/polyhedron/ppl_lattice_polytope.py`
  - `geometry/polyhedron/representation.py`

- [ ] T004 [US1] Complete Polyhedron core and backends (4/5: geometry/polyhedron/combinatorial_polyhedron/base … geometry/polyhedron/combinatorial_polyhedron/polyhedron_face_lattice): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `geometry/polyhedron/combinatorial_polyhedron/base.pyx`
  - `geometry/polyhedron/combinatorial_polyhedron/combinatorial_face.pyx`
  - `geometry/polyhedron/combinatorial_polyhedron/conversions.pyx`
  - `geometry/polyhedron/combinatorial_polyhedron/face_iterator.pyx`
  - `geometry/polyhedron/combinatorial_polyhedron/face_list_data_structure.pyx`
  - `geometry/polyhedron/combinatorial_polyhedron/list_of_faces.pyx`
  - `geometry/polyhedron/combinatorial_polyhedron/polyhedron_face_lattice.pyx`

- [ ] T005 [US1] Complete Polyhedron core and backends (5/5: geometry/polyhedron/modules/formal_polyhedra_module … geometry/polyhedron/modules/formal_polyhedra_module): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `geometry/polyhedron/modules/formal_polyhedra_module.py`

- [ ] T006 [US1] Complete Cones, fans, lattices and other geometry (1/5: geometry/abc … geometry/voronoi_diagram): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `geometry/abc.pyx`
  - `geometry/cone.py`
  - `geometry/cone_catalog.py`
  - `geometry/cone_critical_angles.py`
  - `geometry/convex_set.py`
  - `geometry/fan.py`
  - `geometry/fan_isomorphism.py`
  - `geometry/fan_morphism.py`
  - `geometry/hasse_diagram.py`
  - `geometry/integral_points.py`
  - `geometry/integral_points_generic_dense.pyx`
  - `geometry/integral_points_integer_dense.pyx`
  - `geometry/lattice_polytope.py` — 573ead7 changed `sage-stubs/geometry/lattice_polytope.pyi`. Re-derive widened signatures from the pinned source.
  - `geometry/linear_expression.py`
  - `geometry/newton_polygon.py`
  - `geometry/palp_normal_form.pyx`
  - `geometry/point_collection.pyx`
  - `geometry/polyhedral_complex.py`
  - `geometry/pseudolines.py`
  - `geometry/relative_interior.py`
  - `geometry/ribbon_graph.py`
  - `geometry/toric_lattice.py`
  - `geometry/toric_lattice_element.pyx`
  - `geometry/toric_plotter.py`
  - `geometry/voronoi_diagram.py`

- [ ] T007 [US1] Complete Cones, fans, lattices and other geometry (2/5: geometry/hyperbolic_space/hyperbolic_coercion … geometry/hyperbolic_space/hyperbolic_point): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `geometry/hyperbolic_space/hyperbolic_coercion.py`
  - `geometry/hyperbolic_space/hyperbolic_constants.py`
  - `geometry/hyperbolic_space/hyperbolic_geodesic.py`
  - `geometry/hyperbolic_space/hyperbolic_interface.py`
  - `geometry/hyperbolic_space/hyperbolic_isometry.py`
  - `geometry/hyperbolic_space/hyperbolic_model.py` — 573ead7 changed `sage-stubs/geometry/hyperbolic_space/hyperbolic_model.pyi`. Re-derive widened signatures from the pinned source.
  - `geometry/hyperbolic_space/hyperbolic_point.py` — 573ead7 changed `sage-stubs/geometry/hyperbolic_space/hyperbolic_point.pyi`. Re-derive widened signatures from the pinned source.

- [ ] T008 [US1] Complete Cones, fans, lattices and other geometry (3/5: geometry/hyperplane_arrangement/affine_subspace … geometry/hyperplane_arrangement/plot): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `geometry/hyperplane_arrangement/affine_subspace.py`
  - `geometry/hyperplane_arrangement/arrangement.py` — 573ead7 changed `sage-stubs/geometry/hyperplane_arrangement/arrangement.pyi`. Re-derive widened signatures from the pinned source.
  - `geometry/hyperplane_arrangement/check_freeness.py`
  - `geometry/hyperplane_arrangement/hyperplane.py`
  - `geometry/hyperplane_arrangement/library.py`
  - `geometry/hyperplane_arrangement/ordered_arrangement.py`
  - `geometry/hyperplane_arrangement/plot.py`

- [ ] T009 [US1] Complete Cones, fans, lattices and other geometry (4/5: geometry/riemannian_manifolds/parametrized_surface3d … geometry/riemannian_manifolds/surface3d_generators): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `geometry/riemannian_manifolds/parametrized_surface3d.py`
  - `geometry/riemannian_manifolds/surface3d_generators.py`

- [ ] T010 [US1] Complete Cones, fans, lattices and other geometry (5/5: geometry/triangulation/base … geometry/triangulation/point_configuration): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `geometry/triangulation/base.pyx`
  - `geometry/triangulation/element.py` — 573ead7 changed `sage-stubs/geometry/triangulation/element.pyi`. Re-derive widened signatures from the pinned source.
  - `geometry/triangulation/point_configuration.py`

## Phase 2: Feature acceptance

- [ ] T011 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test polyhedron construction over QQ/RDF, vertices and faces, lattice points, fan and cone maps, and coefficient changes. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
