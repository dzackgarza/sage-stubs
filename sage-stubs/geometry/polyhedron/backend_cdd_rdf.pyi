from sage.structure.element import Element

class Polyhedron_RDF_cdd(Polyhedron_cdd, Polyhedron_RDF):
    def _init_from_Vrepresentation_and_Hrepresentation(
        self,
        Vrep: Element | int | str | bool | None,
        Hrep: Element | int | str | bool | None,
        verbose: bool,
    ) -> Element: ...

class Polyhedron_RDF: ...
class Polyhedron_cdd: ...
