from sage.rings.ring import Ring
from sage.structure.element import Element

def zero_sum_projection(d: int, base_ring: Ring) -> Element: ...
def project_points() -> Element: ...
def gale_transform_to_polytope(
    vectors: Element | int | str | bool | None,
    base_ring: Ring,
    backend: Element | int | str | bool | None,
) -> Element: ...
def gale_transform_to_primal(
    vectors: Element | int | str | bool | None,
    base_ring: Ring,
    backend: Element | int | str | bool | None,
) -> Element: ...

class Polytopes:
    def regular_polygon(
        self,
        n: int,
        exact: Element | int | str | bool | None,
        base_ring: Ring,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def Birkhoff_polytope(
        self, n: int, backend: Element | int | str | bool | None
    ) -> Element: ...
    def simplex(
        self,
        dim: Element | int | str | bool | None,
        project: Element | int | str | bool | None,
        base_ring: Ring,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def icosahedron(
        self,
        exact: Element | int | str | bool | None,
        base_ring: Ring,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def dodecahedron(
        self,
        exact: Element | int | str | bool | None,
        base_ring: Ring,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def small_rhombicuboctahedron(
        self,
        exact: Element | int | str | bool | None,
        base_ring: Ring,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def great_rhombicuboctahedron(
        self,
        exact: Element | int | str | bool | None,
        base_ring: Ring,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def rhombic_dodecahedron(
        self, backend: Element | int | str | bool | None
    ) -> Element: ...
    def cuboctahedron(self, backend: Element | int | str | bool | None) -> Element: ...
    def truncated_cube(
        self,
        exact: Element | int | str | bool | None,
        base_ring: Ring,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def tetrahedron(self, backend: Element | int | str | bool | None) -> Element: ...
    def truncated_tetrahedron(
        self, backend: Element | int | str | bool | None
    ) -> Element: ...
    def truncated_octahedron(
        self, backend: Element | int | str | bool | None
    ) -> Element: ...
    def octahedron(self, backend: Element | int | str | bool | None) -> Element: ...
    def snub_cube(
        self,
        exact: Element | int | str | bool | None,
        base_ring: Ring,
        backend: Element | int | str | bool | None,
        verbose: bool,
    ) -> Element: ...
    def buckyball(
        self,
        exact: Element | int | str | bool | None,
        base_ring: Ring,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def icosidodecahedron(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def icosidodecahedron_V2(
        self,
        exact: Element | int | str | bool | None,
        base_ring: Ring,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def truncated_dodecahedron(
        self,
        exact: Element | int | str | bool | None,
        base_ring: Ring,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def pentakis_dodecahedron(
        self,
        exact: Element | int | str | bool | None,
        base_ring: Ring,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def Kirkman_icosahedron(
        self, backend: Element | int | str | bool | None
    ) -> Element: ...
    def rhombicosidodecahedron(
        self,
        exact: Element | int | str | bool | None,
        base_ring: Ring,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def truncated_icosidodecahedron(
        self,
        exact: Element | int | str | bool | None,
        base_ring: Ring,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def snub_dodecahedron(
        self, base_ring: Ring, backend: Element | int | str | bool | None, verbose: bool
    ) -> Element: ...
    def twenty_four_cell(
        self, backend: Element | int | str | bool | None
    ) -> Element: ...
    def runcitruncated_six_hundred_cell(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def cantitruncated_six_hundred_cell(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def bitruncated_six_hundred_cell(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def cantellated_six_hundred_cell(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def truncated_six_hundred_cell(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def rectified_six_hundred_cell(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def six_hundred_cell(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def grand_antiprism(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
        verbose: bool,
    ) -> Element: ...
    def Gosset_3_21(self, backend: Element | int | str | bool | None) -> Element: ...
    def cyclic_polytope(
        self,
        dim: Element | int | str | bool | None,
        n: int,
        base_ring: Ring,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def hypersimplex(
        self,
        dim: Element | int | str | bool | None,
        k: int,
        project: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def permutahedron(
        self,
        n: int,
        project: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def generalized_permutahedron(
        self,
        coxeter_type: Element | int | str | bool | None,
        point: Element | int | str | bool | None,
        exact: Element | int | str | bool | None,
        regular: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def harmonic_polytope(self, n: int) -> Element: ...
    def omnitruncated_one_hundred_twenty_cell(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def runcitruncated_one_hundred_twenty_cell(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def cantitruncated_one_hundred_twenty_cell(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def runcinated_one_hundred_twenty_cell(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def cantellated_one_hundred_twenty_cell(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def truncated_one_hundred_twenty_cell(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def rectified_one_hundred_twenty_cell(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def one_hundred_twenty_cell(
        self,
        exact: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
        construction: Element | int | str | bool | None,
    ) -> Element: ...
    def hypercube(
        self,
        dim: Element | int | str | bool | None,
        intervals: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def cube(
        self,
        intervals: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def cross_polytope(
        self,
        dim: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
    def parallelotope(
        self,
        generators: Element | int | str | bool | None,
        backend: Element | int | str | bool | None,
    ) -> Element: ...
