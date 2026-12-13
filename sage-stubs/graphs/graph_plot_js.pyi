from sage.structure.element import Element

def gen_html_code(
    G: Element | int | str | bool | None,
    vertex_labels: Element | int | str | bool | None,
    edge_labels: Element | int | str | bool | None,
    vertex_partition: Element | int | str | bool | None,
    vertex_colors: Element | int | str | bool | None,
    edge_partition: Element | int | str | bool | None,
    force_spring_layout: Element | int | str | bool | None,
    charge: Element | int | str | bool | None,
    link_distance: Element | int | str | bool | None,
    link_strength: Element | int | str | bool | None,
    gravity: Element | int | str | bool | None,
    vertex_size: Element | int | str | bool | None,
    edge_thickness: Element | int | str | bool | None,
) -> Element: ...
