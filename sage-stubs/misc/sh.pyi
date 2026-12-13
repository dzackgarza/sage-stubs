class Sh:
    def eval(
        self,
        code: str,
        globals: dict[str, object] | None = ...,
        locals: dict[str, object] | None = ...,
    ) -> str: ...

sh: Sh
