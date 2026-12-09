"""应变、曲率与电势列的可辨识性。

模型是 ΔG‡ = G0 + a ε + b κ + c Φ。
若 Φ = φ κ 且 φ 为常数，则 b 与 c 只出现在组合 b + c φ 里。
单独取得的 Φ 仍可能落在截距、应变和曲率张成的空间里，例如 Φ = ε。
那时完整设计矩阵的秩仍小于 4。可分开的条件是电势列使这个矩阵满秩。
"""

from __future__ import annotations


def barrier_jacobian(
    samples: list[tuple[float, float, float | None]],
    phi_v_m: float,
) -> list[list[float]]:
    """每一行是 (1, ε, κ, Φ)。Φ 为 None 时使用 φ κ。"""
    rows: list[list[float]] = []
    for strain, curvature, potential in samples:
        voltage = phi_v_m * curvature if potential is None else potential
        rows.append([1.0, strain, curvature, voltage])
    return rows


def potential_in_covariate_span(rows: list[list[float]], tol: float = 1e-8) -> bool:
    """电势列是否已经落在截距、应变和曲率列的张成里。"""
    if not rows or len(rows[0]) != 4:
        raise ValueError("设计矩阵需要四列：截距、应变、曲率、电势。")
    scaled = _scale_columns(rows)
    covariate_rank = _row_echelon_rank([row[:3] for row in scaled], tol)
    return _row_echelon_rank(scaled, tol) == covariate_rank


def column_scaled_rank(rows: list[list[float]], tol: float = 1e-8) -> int:
    """按列最大绝对值缩放后再做行阶梯，避免曲率与常数项量级差造成假秩。"""
    if not rows:
        return 0
    return _row_echelon_rank(_scale_columns(rows), tol)


def _scale_columns(rows: list[list[float]]) -> list[list[float]]:
    if not rows:
        return []
    width = len(rows[0])
    scales = []
    for column in range(width):
        scale = max(abs(row[column]) for row in rows)
        scales.append(scale if scale > 0 else 1.0)
    return [[row[column] / scales[column] for column in range(width)] for row in rows]


def _row_echelon_rank(rows: list[list[float]], tol: float) -> int:
    matrix = [list(row) for row in rows]
    row_count = len(matrix)
    column_count = len(matrix[0])
    rank = 0
    column = 0
    while rank < row_count and column < column_count:
        pivot = max(range(rank, row_count), key=lambda index: abs(matrix[index][column]))
        if abs(matrix[pivot][column]) <= tol:
            column += 1
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        pivot_value = matrix[rank][column]
        for entry in range(column, column_count):
            matrix[rank][entry] /= pivot_value
        for index in range(row_count):
            if index == rank:
                continue
            factor = matrix[index][column]
            if abs(factor) <= tol:
                continue
            for entry in range(column, column_count):
                matrix[index][entry] -= factor * matrix[rank][entry]
        rank += 1
        column += 1
    return rank
