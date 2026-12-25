#!/usr/bin/env python3
"""已废弃的问题一占位。

不计算开路电压，不计算势垒，不拟合 SECCM。
现行问题在 problems/README.md。不要把 P = μ/R 或 50 meV 面积分位当作判据。
"""

from __future__ import annotations

from pathlib import Path
from typing import Any


def read_afm_wrinkle_morphology(geometry_path: str | Path) -> Any:
    """从文件路径读取 AFM 褶皱形貌 / 几何。

    TODO: 在形貌文件格式核对完成后再实现读取。
    """
    raise NotImplementedError(
        f"TODO: 读取 AFM 褶皱形貌尚未实现：{geometry_path}"
    )


def build_dft_supercell(morphology: Any) -> Any:
    """由形貌构建二维超胞 / 真空胞，供后续 DFT 使用。

    TODO: 超胞、真空层与上游 DFT 或 MLIP 弛豫的衔接尚未实现。
    连续介质或有限元不代替这一步结构弛豫。
    """
    raise NotImplementedError("TODO: 构建二维超胞与真空胞尚未实现。")


def write_vasp_inputs(cell: Any, workdir: str | Path) -> None:
    """VASP 输入占位。预期文件为 INCAR、POSCAR 等。

    不假定本机或任何集群已经安装某一 VASP 可执行文件。
    """
    raise NotImplementedError(
        f"TODO: VASP 输入（INCAR/POSCAR 等）尚未实现，工作目录占位：{workdir}"
    )


def write_qe_inputs(cell: Any, workdir: str | Path) -> None:
    """Quantum ESPRESSO 输入占位。

    不假定本机或任何集群已经安装某一 QE 可执行文件。
    """
    raise NotImplementedError(
        f"TODO: Quantum ESPRESSO 输入尚未实现，工作目录占位：{workdir}"
    )


def submit_job(workdir: str | Path, scheduler_hook: str | None = None) -> None:
    """作业提交钩子占位。

    ``scheduler_hook`` 只是调用点名称，不对应具体集群、队列或二进制路径。
    """
    raise NotImplementedError(
        "TODO: 作业提交钩子尚未实现："
        f"workdir={workdir}, scheduler_hook={scheduler_hook}"
    )


def search_proton_path_neb(cell: Any, workdir: str | Path) -> Any:
    """质子路径接口占位。

    穿膜与沿面 / Grotthuss 尚未区分。
    溶剂化质子自由能属于上游 MLIP 加显式水；本仓库只接收 ΔG(ε, κ)。
    此处不实现真空 NEB，也不返回势垒。
    """
    raise NotImplementedError(
        "TODO: 质子路径尚未区分穿膜与沿面 / Grotthuss。"
        f"不在本仓库计算势垒。工作目录占位：{workdir}"
    )


def evaluate_local_electric_field(
    morphology: Any,
    charge_density: Any | None = None,
) -> Any:
    """静电评估钩子。现行口径是未屏蔽的 φ κ，以及它对 ΔG‡ 的差分耦合。

    本函数不计算，也不返回电压或电流。
    """
    raise NotImplementedError(
        "TODO: 未实现。不要用面积分位上的裸 ΔV 判断机制。"
    )


def main() -> None:
    """说明预定调用顺序，然后停止。不创建输出文件。"""
    print("废弃占位。无开路电压，无势垒，无 SECCM 拟合。")
    print("现行口径见 problems/README.md。")
    raise NotImplementedError(
        "TODO: 旧关口已废弃，拒绝以占位流程冒充计算结果。"
    )


if __name__ == "__main__":
    main()
