class _Transform:
    default_priority: int
    def apply(self) -> None: ...

def process_docstring_aliases(
    app: object,
    what: str,
    name: str,
    obj: object,
    options: object,
    docstringlines: list[str],
) -> None: ...
def process_directives(
    app: object,
    what: str,
    name: str,
    obj: object,
    options: object,
    docstringlines: list[str],
) -> None: ...
def process_docstring_cython(
    app: object,
    what: str,
    name: str,
    obj: object,
    options: object,
    docstringlines: list[str],
) -> None: ...
def process_docstring_module_title(
    app: object,
    what: str,
    name: str,
    obj: object,
    options: object,
    docstringlines: list[str],
) -> None: ...
def process_dollars(
    app: object,
    what: str,
    name: str,
    obj: object,
    options: object,
    docstringlines: list[str],
) -> None: ...
def process_inherited(
    app: object,
    what: str,
    name: str,
    obj: object,
    options: object,
    docstringlines: list[str],
) -> None: ...
def skip_TESTS_block(
    app: object,
    what: str,
    name: str,
    obj: object,
    options: object,
    docstringlines: list[str],
) -> None: ...

class SagemathTransform(_Transform):
    default_priority: int
    def apply(self) -> None: ...

def setup(app: object) -> None: ...
