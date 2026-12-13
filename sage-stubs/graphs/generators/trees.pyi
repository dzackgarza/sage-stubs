from sage.structure.element import Element

def BalancedTree(
    r: int, h: Element, immutable: Element | int | str | bool | None
) -> Element: ...
def edges() -> Element: ...
def FibonacciTree(n: int, immutable: Element | int | str | bool | None) -> Element: ...
def fib(
    level: Element | int | str | bool | None,
    node: Element | int | str | bool | None,
    y: Element,
) -> Element: ...
def Caterpillar(
    spine: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def E3() -> Element: ...
def RandomLobster(
    n: int,
    p: int,
    q: int,
    seed: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def RandomTree(
    n: int,
    seed: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def RandomTreePowerlaw(
    n: int,
    gamma: Element | int | str | bool | None,
    tries: Element | int | str | bool | None,
    seed: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def trees(n: int, immutable: Element | int | str | bool | None) -> Element: ...

class TreeIterator:
    def nauty_gentreeg(
        self,
        options: Element | int | str | bool | None,
        debug: Element | int | str | bool | None,
        immutable: Element | int | str | bool | None,
    ) -> Element: ...
