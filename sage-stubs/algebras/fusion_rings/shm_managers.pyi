from collections.abc import Iterator

from sage.structure.element import Element

class KSHandler:
    def update(self, eqns: Element | int | str | bool | None) -> Element: ...
    def __iter__(self) -> Iterator[Element]: ...
    def items(self) -> Element: ...
    def make_KSHandler(
        self,
        n_slots: Element | int | str | bool | None,
        field: Element | int | str | bool | None,
        init_data: Element | int | str | bool | None,
    ) -> Element: ...

class FvarsHandler:
    def __getitem__(self, sextuple: Element | int | str | bool | None) -> Element: ...
    def make_FvarsHandler(
        self,
        n: int,
        field: Element | int | str | bool | None,
        idx_map: Element | int | str | bool | None,
        init_data: Element | int | str | bool | None,
    ) -> Element: ...
