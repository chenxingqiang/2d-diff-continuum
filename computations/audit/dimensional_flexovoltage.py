#!/usr/bin/env python3
"""裸 open-circuit flexovoltage 的量纲审计。

ΔV_flexo = φ κ 只是未屏蔽的开路电压，不是质子势垒变化。
φ 预设取自 Springolo et al., Phys. Rev. Lett. 127, 216801 (2021) 预印本表 1
（见 literature/prl-2021-springolo-flexovoltage.md）：开路系数，未屏蔽。
"""

from __future__ import annotations

import argparse
import math
from collections.abc import Callable, Iterable


# Springolo 表 1 合计（nV·m → V·Å，1 nV·m = 10 V·Å）：石墨烯 −1.134、hBN −2.009。
# 存为 V·m：1 V·Å = 1e-10 V·m。未屏蔽开路系数，非质子势垒。
PHI_PRESETS_V_M: dict[str, tuple[float, float]] = {
    "graphene_quoted": (-1.134e-10, -1.134e-10),
    "hbn_quoted": (-2.009e-10, -2.009e-10),
}


def sinusoid_peak_curvature(height_m: float, wavelength_m: float) -> float:
    """w = h cos(2πx/L) 在波峰的 |κ| = h (2π/L)^2。"""
    _require_positive(height_m, wavelength_m)
    return height_m * (2 * math.pi / wavelength_m) ** 2


def gaussian_peak_curvature(height_m: float, fwhm_m: float) -> float:
    """w = h exp(-4 ln2 x^2 / L^2)，FWHM 为 L，波峰 |κ| = 8 ln2 h / L^2。"""
    _require_positive(height_m, fwhm_m)
    return 8 * math.log(2) * height_m / fwhm_m**2


def circular_arc_curvature(height_m: float, chord_m: float) -> float:
    """圆拱矢高 h、弦长 L：R = L^2/(8h) + h/2，κ = 1/R。浅拱时 R ≈ L^2/(8h)。"""
    _require_positive(height_m, chord_m)
    radius = chord_m**2 / (8 * height_m) + height_m / 2
    return 1.0 / radius


def open_circuit_flexovoltage(phi_v_m: float, curvature_per_m: float) -> float:
    """未屏蔽开路电压 φ κ，单位 V。不是 ΔG‡。"""
    return phi_v_m * curvature_per_m


def _require_positive(*values: float) -> None:
    if any(value <= 0 for value in values):
        raise ValueError("高度与横向尺度必须为正。")


PROFILES: dict[str, Callable[[float, float], float]] = {
    "sinusoid": sinusoid_peak_curvature,
    "gaussian_fwhm": gaussian_peak_curvature,
    "circular_arc": circular_arc_curvature,
}


def sinusoid_signed_peak_curvature(height_m: float, wavelength_m: float) -> float:
    """峰顶 κ = ∂²w/∂x²。w = h cos(2πx/L) 向上凸起时为负。"""
    return -sinusoid_peak_curvature(height_m, wavelength_m)


def gaussian_signed_peak_curvature(height_m: float, fwhm_m: float) -> float:
    """峰顶 κ = ∂²w/∂x²。半高宽剖面向上凸起时为负。"""
    return -gaussian_peak_curvature(height_m, fwhm_m)


def circular_arc_signed_peak_curvature(height_m: float, chord_m: float) -> float:
    """峰顶 κ = ∂²w/∂x²。圆拱向上凸起时为负，绝对值仍是 8h/(L²+4h²)。"""
    return -circular_arc_curvature(height_m, chord_m)


def sweep(
    heights_m: Iterable[float],
    lengths_m: Iterable[float],
    phi_v_m: float,
) -> list[dict[str, float | str]]:
    height_values = tuple(heights_m)
    length_values = tuple(lengths_m)
    rows: list[dict[str, float | str]] = []
    for height in height_values:
        for length in length_values:
            for name, curvature_of in PROFILES.items():
                curvature = curvature_of(height, length)
                rows.append(
                    {
                        "profile": name,
                        "h_nm": height * 1e9,
                        "L_nm": length * 1e9,
                        "kappa_per_nm": curvature * 1e-9,
                        "R_nm": 1e9 / curvature,
                        "delta_v_mV": open_circuit_flexovoltage(phi_v_m, curvature) * 1e3,
                    }
                )
    return rows


def _parse_range(text: str) -> list[float]:
    start, stop, count = (float(part) for part in text.split(":"))
    if count < 2:
        raise ValueError("扫描点数至少为 2，格式 start:stop:count。")
    step = (stop - start) / (count - 1)
    return [start + index * step for index in range(int(count))]


def main() -> None:
    parser = argparse.ArgumentParser(description="未屏蔽 flexovoltage 量纲扫描")
    parser.add_argument("--heights-nm", default="0.2:5:6")
    parser.add_argument("--lengths-nm", default="3:100:6")
    parser.add_argument("--phi", default="graphene_quoted_hi", choices=[
        "graphene_quoted_lo",
        "graphene_quoted_hi",
        "hbn_quoted_lo",
        "hbn_quoted_hi",
    ])
    args = parser.parse_args()
    phi_table = {
        "graphene_quoted_lo": PHI_PRESETS_V_M["graphene_quoted"][0],
        "graphene_quoted_hi": PHI_PRESETS_V_M["graphene_quoted"][1],
        "hbn_quoted_lo": PHI_PRESETS_V_M["hbn_quoted"][0],
        "hbn_quoted_hi": PHI_PRESETS_V_M["hbn_quoted"][1],
    }
    print("# unscreened open-circuit ΔV=φκ；不是质子势垒，不是 SECCM 拟合。")
    print("profile,h_nm,L_nm,kappa_per_nm,R_nm,delta_v_mV")
    for row in sweep(
        (value * 1e-9 for value in _parse_range(args.heights_nm)),
        (value * 1e-9 for value in _parse_range(args.lengths_nm)),
        phi_table[args.phi],
    ):
        print(
            f"{row['profile']},{row['h_nm']:.6g},{row['L_nm']:.6g},"
            f"{row['kappa_per_nm']:.6g},{row['R_nm']:.6g},{row['delta_v_mV']:.6g}"
        )


if __name__ == "__main__":
    main()
