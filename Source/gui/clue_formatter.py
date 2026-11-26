"""Trình dịch lời khai logic mệnh đề sang Tiếng Việt tự nhiên & Công thức Toán học / CNF (Module E)."""

from __future__ import annotations

from typing import Any

from common.regions import resolve_region
from common.types import (
    Clue,
    ClueType,
    CompareOp,
    Parity,
    PublicState,
    Region,
    RegionKind,
    Status,
)
from logic.encoder import CNFEncoder


def _char_label(cell: str, state: PublicState | None, *, compact: bool = False) -> str:
    """Hiển thị tên nhân vật kèm tọa độ, ví dụ 'An (A1)'."""
    if state is None:
        return cell
    for ch in state.characters:
        if ch.cell == cell:
            return f"{ch.name} ({cell})"
    return cell


def _join_vn_list(items: list[str] | tuple[str, ...]) -> str:
    """Nối danh sách tự nhiên bằng dấu phẩy và chữ 'và' ở phần tử cuối (không dùng ngoặc nhọn)."""
    seq = [s for s in items if s]
    if not seq:
        return ""
    if len(seq) == 1:
        return seq[0]
    if len(seq) == 2:
        return f"{seq[0]} và {seq[1]}"
    return ", ".join(seq[:-1]) + f" và {seq[-1]}"


def _explicit_items(cells: tuple[str, ...], state: PublicState | None, *, compact: bool = False) -> list[str]:
    """Lấy danh sách tên nghi phạm (hoặc mã ô khi câu quá dài ở bàn 5x5)."""
    if compact and len(cells) > 3:
        return list(cells)
    return [_char_label(c, state, compact=True) for c in cells]


def format_region(region: Region, state: PublicState | None = None, *, compact: bool = False) -> str:
    """Mô tả vùng tham chiếu bằng Tiếng Việt tự nhiên (không dùng ký hiệu tập hợp {})."""
    if region.kind is RegionKind.ROW:
        return f"hàng {region.arg}"
    if region.kind is RegionKind.COL:
        return f"cột {region.arg}"
    if region.kind is RegionKind.NEIGHBORS:
        center = str(region.arg)
        if compact:
            return f"xung quanh ô {center}"
        who = _char_label(center, state, compact=True)
        return f"xung quanh {who}"
    if region.kind is RegionKind.EXPLICIT:
        cells = tuple(region.arg) if isinstance(region.arg, (tuple, list)) else ()
        items = _explicit_items(cells, state, compact=compact)
        joined = _join_vn_list(items)
        if compact and len(cells) > 3:
            return f"các ô {joined}"
        if len(cells) == 2:
            return f"hai người {joined}"
        return f"nhóm {joined}"
    return "vùng chỉ định"


def _region_locative(region: Region, state: PublicState | None, *, compact: bool = False) -> str:
    """Cụm trạng ngữ vị trí tự nhiên dùng cho câu đếm / so sánh."""
    if region.kind is RegionKind.ROW:
        return f"ở hàng {region.arg}"
    if region.kind is RegionKind.COL:
        return f"ở cột {region.arg}"
    if region.kind is RegionKind.NEIGHBORS:
        center = str(region.arg)
        who = center if compact else _char_label(center, state, compact=True)
        return f"xung quanh {who}"
    if region.kind is RegionKind.EXPLICIT:
        cells = tuple(region.arg) if isinstance(region.arg, (tuple, list)) else ()
        items = _explicit_items(cells, state, compact=compact)
        joined = _join_vn_list(items)
        if compact and len(cells) > 3:
            return f"trong các ô {joined}"
        if len(cells) == 2:
            return f"giữa {joined}"
        return f"trong số {joined}"
    return "trong vùng này"


def _cap_first(sentence: str) -> str:
    if not sentence:
        return sentence
    return sentence[0].upper() + sentence[1:]


def format_clue(clue: Clue, state: PublicState | None = None, *, compact: bool = False) -> str:
    """Chuyển đổi cấu trúc Clue sang câu lời khai Tiếng Việt tự nhiên, kết thúc bằng dấu chấm."""
    ctype = clue.type

    if ctype is ClueType.FACT:
        cell = clue.cells[0] if clue.cells else "?"
        who = _char_label(cell, state, compact=compact)
        if clue.status is Status.CRIMINAL:
            return f"{who} chính là thủ phạm."
        return f"{who} hoàn toàn vô tội."

    if ctype is ClueType.SAME:
        c1 = clue.cells[0] if clue.cells and len(clue.cells) > 0 else "?"
        c2 = clue.cells[1] if clue.cells and len(clue.cells) > 1 else "?"
        w1 = _char_label(c1, state, compact=compact)
        w2 = _char_label(c2, state, compact=compact)
        if compact:
            return f"{w1} và {w2} cùng phe với nhau."
        return f"{w1} và {w2} cùng phe — cả hai đều vô tội hoặc đều là thủ phạm."

    if ctype is ClueType.DIFFERENT:
        c1 = clue.cells[0] if clue.cells and len(clue.cells) > 0 else "?"
        c2 = clue.cells[1] if clue.cells and len(clue.cells) > 1 else "?"
        w1 = _char_label(c1, state, compact=compact)
        w2 = _char_label(c2, state, compact=compact)
        if compact:
            return f"Giữa {w1} và {w2} chỉ có đúng 1 thủ phạm."
        return f"Giữa {w1} và {w2}, một người vô tội còn người kia là thủ phạm."

    if ctype is ClueType.EXACTLY:
        assert clue.region is not None
        k = int(clue.k or 0)
        if clue.region.kind is RegionKind.EXPLICIT:
            cells = tuple(clue.region.arg) if isinstance(clue.region.arg, (tuple, list)) else ()
            items = _explicit_items(cells, state, compact=compact)
            joined = _join_vn_list(items)
            if k == 0:
                if compact and len(cells) > 3:
                    return f"Các ô {joined} đều vô tội."
                return f"Cả {joined} đều vô tội."
            if len(cells) > 0 and k == len(cells):
                if compact and len(cells) > 3:
                    return f"Các ô {joined} đều là thủ phạm."
                return f"Cả {joined} đều là thủ phạm."
        loc = _cap_first(_region_locative(clue.region, state, compact=compact))
        if k == 0:
            return f"{loc} không có ai là thủ phạm."
        if k == 1:
            return f"{loc} chỉ có đúng 1 thủ phạm."
        return f"{loc} có đúng {k} thủ phạm."

    if ctype is ClueType.AT_LEAST:
        assert clue.region is not None
        k = int(clue.k or 0)
        loc = _cap_first(_region_locative(clue.region, state, compact=compact))
        return f"{loc} có ít nhất {k} thủ phạm."

    if ctype is ClueType.AT_MOST:
        assert clue.region is not None
        k = int(clue.k or 0)
        loc = _cap_first(_region_locative(clue.region, state, compact=compact))
        if k == 0:
            return f"{loc} không có ai là thủ phạm."
        return f"{loc} có nhiều nhất {k} thủ phạm."

    if ctype is ClueType.PARITY:
        assert clue.region is not None
        par_str = "số chẵn" if clue.parity is Parity.EVEN else "số lẻ"
        loc = _region_locative(clue.region, state, compact=compact)
        if clue.region.kind in (RegionKind.ROW, RegionKind.COL):
            return f"Số thủ phạm {loc} là một {par_str}."
        return f"{_cap_first(loc)} có một {par_str} thủ phạm."

    if ctype is ClueType.COMPARE:
        assert clue.left is not None and clue.right is not None
        left_loc = _region_locative(clue.left, state, compact=compact)
        right_loc = _region_locative(clue.right, state, compact=compact)
        op_map = {
            CompareOp.GT: "nhiều hơn",
            CompareOp.GE: "không ít hơn",
            CompareOp.LT: "ít hơn",
            CompareOp.LE: "không nhiều hơn",
            CompareOp.EQ: "bằng với",
        }
        op_vn = op_map.get(clue.op, "so với")
        return f"Số thủ phạm {left_loc} {op_vn} {right_loc}."

    return f"Lời khai mã {clue.id}."


def _format_literal(lit: int, encoder: CNFEncoder) -> str:
    sign = "¬" if lit < 0 else ""
    v = abs(lit)
    if v <= encoder.varmap.num_primary:
        cell = encoder.varmap.cell(v)
        return f"{sign}C_{cell}"
    return f"{sign}aux_{v - encoder.varmap.num_primary}"


def format_clue_formula(clue: Clue, n: int) -> dict[str, Any]:
    """Biểu diễn lời khai dưới dạng công thức logic mệnh đề (Section 3.2) và mệnh đề CNF thực tế."""
    ctype = clue.type
    math_formula = ""

    if ctype is ClueType.FACT:
        cell = clue.cells[0] if clue.cells else "?"
        math_formula = f"C_{cell}" if clue.status is Status.CRIMINAL else f"¬C_{cell}"
    elif ctype is ClueType.SAME:
        c1, c2 = clue.cells[0], clue.cells[1]
        math_formula = f"C_{c1} ↔ C_{c2}"
    elif ctype is ClueType.DIFFERENT:
        c1, c2 = clue.cells[0], clue.cells[1]
        math_formula = f"C_{c1} ⊕ C_{c2}"
    elif ctype in (ClueType.EXACTLY, ClueType.AT_LEAST, ClueType.AT_MOST):
        assert clue.region is not None
        rcells = resolve_region(clue.region, n)
        op_sym = "=" if ctype is ClueType.EXACTLY else ("≥" if ctype is ClueType.AT_LEAST else "≤")
        sum_terms = " + ".join(f"C_{c}" for c in rcells)
        math_formula = f"({sum_terms}) {op_sym} {clue.k}"
    elif ctype is ClueType.PARITY:
        assert clue.region is not None
        rcells = resolve_region(clue.region, n)
        xor_terms = " ⊕ ".join(f"C_{c}" for c in rcells)
        rem = 0 if clue.parity is Parity.EVEN else 1
        par_lbl = "Chẵn" if rem == 0 else "Lẻ"
        math_formula = f"({xor_terms}) ≡ {rem} (mod 2) [{par_lbl}]"
    elif ctype is ClueType.COMPARE:
        assert clue.left is not None and clue.right is not None
        lcells = resolve_region(clue.left, n)
        rcells = resolve_region(clue.right, n)
        op_map = {
            CompareOp.EQ: "=",
            CompareOp.LT: "<",
            CompareOp.LE: "≤",
            CompareOp.GT: ">",
            CompareOp.GE: "≥",
        }
        op_sym = op_map.get(clue.op, "=")
        l_sum = "+".join(f"C_{c}" for c in lcells)
        r_sum = "+".join(f"C_{c}" for c in rcells)
        math_formula = f"({l_sum}) {op_sym} ({r_sum})"

    enc = CNFEncoder(n)
    raw_clauses = enc.encode_clue(clue)
    formatted_clauses = [
        "(" + " ∨ ".join(_format_literal(lit, enc) for lit in cl) + ")"
        for cl in raw_clauses
    ]
    if len(formatted_clauses) <= 4:
        cnf_preview = " ∧ ".join(formatted_clauses)
    else:
        cnf_preview = " ∧ ".join(formatted_clauses[:3]) + f" ∧ ... (+{len(formatted_clauses) - 3} mệnh đề)"

    return {
        "math_formula": math_formula,
        "cnf_preview": cnf_preview,
        "clause_count": len(raw_clauses),
        "aux_count": enc.varmap.num_aux,
    }
