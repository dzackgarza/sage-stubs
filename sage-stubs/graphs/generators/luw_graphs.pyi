from sage.rings.integer import Integer
from sage.rings.ring import Ring
from sage.structure.element import Element

def define_luw_graph(
    ring: Ring,
    equations: Element | int | str | bool | None,
    name: str,
    A: Element | int | str | bool | None,
    B: Element | int | str | bool | None,
    point_coordinate_sets: Element | int | str | bool | None,
    line_coordinate_sets: Element | int | str | bool | None,
) -> Element: ...
def LUWGraph(
    ring: Ring,
    equations: Element | int | str | bool | None,
    name: str,
    A: Element | int | str | bool | None,
    B: Element | int | str | bool | None,
    point_coordinate_sets: Element | int | str | bool | None,
    line_coordinate_sets: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def Akq(
    k: int,
    q: int,
    A: Element | int | str | bool | None,
    B: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def Dkq(
    k: int,
    q: int,
    A: Element | int | str | bool | None,
    B: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def WengerGraph(
    m: int,
    q: int,
    A: Element | int | str | bool | None,
    B: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def define_Akq(
    k: int,
    q: int,
    A: Element | int | str | bool | None,
    B: Element | int | str | bool | None,
) -> Element: ...
def define_Dkq(
    k: int,
    q: int,
    A: Element | int | str | bool | None,
    B: Element | int | str | bool | None,
) -> Element: ...
def define_WengerGraph(
    m: int,
    q: int,
    A: Element | int | str | bool | None,
    B: Element | int | str | bool | None,
) -> Element: ...

class LUWGraphDescriptor:
    def dimension(self) -> int: ...
    def base_ring(self) -> Element: ...
    def point_first_coordinates(self) -> Element: ...
    def line_first_coordinates(self) -> Element: ...
    def point_count(self) -> Element: ...
    def line_count(self) -> Element: ...
    def order(self) -> Integer: ...
    def size(self) -> Element: ...
    def adjacency_matrix(
        self, vertices: Element | int | str | bool | None
    ) -> Element: ...
    def equations(self) -> Element: ...
    def graph(self, immutable: Element | int | str | bool | None) -> Element: ...
    def ball(
        self,
        start_vertex: Element | int | str | bool | None,
        depth: Element | int | str | bool | None,
        immutable: Element | int | str | bool | None,
    ) -> Element: ...
    def neighbors(self, vertex: Element | int | str | bool | None) -> Element: ...
    def lift(
        self, new_functions: Element | int | str | bool | None, name: str
    ) -> Element: ...
    def project_down(self, x: Element, name: str) -> Element: ...
