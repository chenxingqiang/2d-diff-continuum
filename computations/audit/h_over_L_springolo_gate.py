#!/usr/bin/env python3
"""F87 纸面关口：几何只通过 h/L 进入，φ 取 Springolo 表，ΔV = φ κ。

未屏蔽开路 flexovoltage，不是质子势垒 ΔG‡，不是 SECCM 电流或机制判据。
曲率用正弦 ripple 剖面 w = h cos(2πx/L)，与 Wahab 类 h/L 标度一致。
"""

from __future__ import annotations

import argparse
import math
import sys
from collections.abc import Iterable

from dimensional_flexovoltage import (
    PHI_PRESETS_V_M,
    open_circuit_flexovoltage,
    sinusoid_peak_curvature,
)

# Springolo PRL 2021 表 1 合计 → V·m（见 literature/prl-2021-springolo-flexovoltage.md）
SPRINGO_PHI_V_M: dict[str, float] = {
    "graphene_springolo": PHI_PRESETS_V_M["graphene_quoted"][0],
    "hbn_springolo": PHI_PRESETS_V_M["hbn_quoted"][0],
}

# Nature 2023 Wahab Extended Data 转述的 ripple h/L 量级，仅作图中参考带，非本仓库拟合。
WAHAB_H_OVER_L_BAND = (0.06, 0.18)


def sweep_h_over_L(
    h_over_L_values: Iterable[float],
    anchor_lengths_nm: Iterable[float],
    phi_v_m: float,
    material: str,
) -> list[dict[str, float | str]]:
    rows: list[dict[str, float | str]] = []
    for ratio in tuple(h_over_L_values):
        if ratio <= 0:
            raise ValueError("h/L 必须为正。")
        for length_nm in tuple(anchor_lengths_nm):
            if length_nm <= 0:
                raise ValueError("横向尺度锚点 L_anchor 必须为正。")
            height_nm = ratio * length_nm
            height_m = height_nm * 1e-9
            length_m = length_nm * 1e-9
            curvature = sinusoid_peak_curvature(height_m, length_m)
            delta_v_mV = open_circuit_flexovoltage(phi_v_m, curvature) * 1e3
            in_wahab_band = (
                WAHAB_H_OVER_L_BAND[0] <= ratio <= WAHAB_H_OVER_L_BAND[1]
            )
            rows.append(
                {
                    "material": material,
                    "h_over_L": ratio,
                    "L_anchor_nm": length_nm,
                    "h_nm": height_nm,
                    "kappa_per_nm": curvature * 1e-9,
                    "R_nm": 1e9 / curvature,
                    "delta_v_mV": delta_v_mV,
                    "wahab_h_over_L_band": "yes" if in_wahab_band else "no",
                }
            )
    return rows


def _parse_range(text: str) -> list[float]:
    start, stop, count = (float(part) for part in text.split(":"))
    if count < 2:
        raise ValueError("扫描点数至少为 2，格式 start:stop:count。")
    step = (stop - start) / (count - 1)
    return [start + index * step for index in range(int(count))]


def _parse_float_list(text: str) -> list[float]:
    return [float(part.strip()) for part in text.split(",") if part.strip()]


def _ascii_delta_v_vs_h_over_L(
    rows: list[dict[str, float | str]],
    *,
    width: int = 56,
    height: int = 12,
) -> str:
    """简易字符图：固定 L_anchor 取最小值时，|ΔV| 随 h/L（纸面示意）。"""
    if not rows:
        return ""
    anchors = sorted({float(row["L_anchor_nm"]) for row in rows})
    anchor = anchors[0]
    subset = [
        row
        for row in rows
        if float(row["L_anchor_nm"]) == anchor
    ]
    subset.sort(key=lambda row: float(row["h_over_L"]))
    ratios = [float(row["h_over_L"]) for row in subset]
    values = [abs(float(row["delta_v_mV"])) for row in subset]
    vmax = max(values) or 1.0
    lines: list[str] = [
        f"# ASCII |ΔV| (mV) vs h/L @ L_anchor={anchor:g} nm（未屏蔽 φκ，示意）",
    ]
    for row_index in range(height, -1, -1):
        threshold = vmax * row_index / height
        chars: list[str] = []
        for value in values:
            chars.append("*" if value >= threshold else " ")
        lines.append(f"{threshold:8.3g} mV |{''.join(chars)}|")
    lo, hi = ratios[0], ratios[-1]
    lines.append(f"         +{'-' * len(values)}+")
    lines.append(f"          h/L {lo:g} → {hi:g}")
    lines.append(
        f"# 文献 h/L 参考带 [{WAHAB_H_OVER_L_BAND[0]}, {WAHAB_H_OVER_L_BAND[1]}] "
        "（Wahab Extended Data 转述，非实验结论）"
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="纸面关口：h/L 扫描 + Springolo 开路 φ → 未屏蔽 ΔV=φκ",
    )
    parser.add_argument(
        "--h-over-L",
        default="0.02:0.22:21",
        help="h/L 比值扫描，格式 start:stop:count",
    )
    parser.add_argument(
        "--L-anchor-nm",
        default="30,50,100",
        help="横向尺度锚点（nm），逗号分隔；同一 h/L 下 ΔV ∝ 1/L",
    )
    parser.add_argument(
        "--material",
        default="graphene_springolo",
        choices=list(SPRINGO_PHI_V_M),
    )
    parser.add_argument(
        "--ascii-plot",
        action="store_true",
        help="在 CSV 后输出固定 L_anchor 的字符 ΔV 图（纸面示意）",
    )
    args = parser.parse_args()
    phi_v_m = SPRINGO_PHI_V_M[args.material]
    rows = sweep_h_over_L(
        _parse_range(args.h_over_L),
        _parse_float_list(args.L_anchor_nm),
        phi_v_m,
        args.material,
    )
    print("# unscreened open-circuit ΔV=φκ；Springolo φ；仅 h/L 几何；非质子势垒。")
    print(
        "material,h_over_L,L_anchor_nm,h_nm,kappa_per_nm,R_nm,delta_v_mV,"
        "wahab_h_over_L_band"
    )
    for row in rows:
        print(
            f"{row['material']},{row['h_over_L']:.6g},{row['L_anchor_nm']:.6g},"
            f"{row['h_nm']:.6g},{row['kappa_per_nm']:.6g},{row['R_nm']:.6g},"
            f"{row['delta_v_mV']:.6g},{row['wahab_h_over_L_band']}"
        )
    if args.ascii_plot:
        print(_ascii_delta_v_vs_h_over_L(rows), file=sys.stderr)


if __name__ == "__main__":
    main()