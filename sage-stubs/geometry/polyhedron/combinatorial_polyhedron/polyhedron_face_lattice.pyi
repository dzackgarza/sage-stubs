from sage.structure.element import Element

class PolyhedronFaceLattice:
    def _find_face_from_combinatorial_face(
        self, face: Element | int | str | bool | None
    ) -> Element: ...
