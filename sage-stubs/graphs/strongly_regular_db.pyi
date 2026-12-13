from sage.structure.element import Element

def is_paley(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_mathon_PC_srg(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_muzychuk_S6(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_orthogonal_array_block_graph(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_johnson(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_steiner(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_affine_polar(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_orthogonal_polar(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_goethals_seidel(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_NOodd(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_NOperp_F5(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_NO_F2(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_NO_F3(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_NU(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_haemers(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_cossidente_penttila(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_complete_multipartite(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_polhill(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def additive_cayley(vertices: Element | int | str | bool | None) -> Element: ...
def is_RSHCD(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def SRG_from_RSHCD(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
    existence: Element | int | str | bool | None,
    check: bool,
) -> Element: ...
def sgn(x: Element) -> Element: ...
def is_unitary_polar(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_unitary_dual_polar(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_GQqmqp(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_twograph_descendant_of_srg(
    v: Element,
    k0: Element | int | str | bool | None,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_taylor_twograph_srg(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_switch_skewhad(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def is_switch_OA_srg(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def switch_OA_srg(c: Element, n: int) -> Element: ...
def is_nowhere0_twoweight(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> bool: ...
def eigenmatrix(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> Element: ...
def latin_squares_graph_parameters(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
) -> Element: ...
def SRG_100_44_18_20() -> Element: ...
def SRG_100_45_20_20() -> Element: ...
def SRG_105_32_4_12() -> Element: ...
def SRG_120_77_52_44() -> Element: ...
def SRG_144_39_6_12() -> Element: ...
def SRG_176_49_12_14() -> Element: ...
def SRG_176_105_68_54() -> Element: ...
def SRG_210_99_48_45() -> Element: ...
def ekg(g0: Element | int | str | bool | None) -> Element: ...
def SRG_243_110_37_60() -> Element: ...
def SRG_253_140_87_65() -> Element: ...
def SRG_196_91_42_42() -> Element: ...
def SRG_220_84_38_28() -> Element: ...
def SRG_276_140_58_84() -> Element: ...
def SRG_280_135_70_60() -> Element: ...
def SRG_280_117_44_52() -> Element: ...
def strongly_regular_from_two_weight_code(
    L: Element | int | str | bool | None,
) -> Element: ...
def SRG_416_100_36_20() -> Element: ...
def SRG_560_208_72_80() -> Element: ...
def strongly_regular_from_two_intersection_set(
    M: Element | int | str | bool | None,
) -> Element: ...
def SRG_120_63_30_36() -> Element: ...
def SRG_126_25_8_4() -> Element: ...
def SRG_175_72_20_36() -> Element: ...
def SRG_176_90_38_54() -> Element: ...
def SRG_630_85_20_10() -> Element: ...
def SRG_126_50_13_24() -> Element: ...
def SRG_1288_792_476_504() -> Element: ...
def strongly_regular_graph(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
    existence: Element | int | str | bool | None,
    check: bool,
) -> Element: ...
def strongly_regular_graph_lazy(
    v: Element,
    k: int,
    l: Element | int | str | bool | None,
    mu: Element | int | str | bool | None,
    existence: Element | int | str | bool | None,
) -> Element: ...
def apparently_feasible_parameters(n: int) -> Element: ...
