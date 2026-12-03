#!/usr/bin/env python3
"""问题一的脚本骨架。

只定义占位接口，不是生产计算流程。
不计算退极化 ΔV，不计算溶剂化质子自由能，也不写出任何数值。
问题一的预注册门槛见 problems/README.md：不少于 90% 的褶皱面积上
ΔV < 50 meV 则判死。本文件不实现该估计。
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
    """退极化电势差的评估钩子。

    纸面口径是 ΔV ≃ P h / (ε₀ ε_r)，P = μ / R。
    预注册门槛：不少于 90% 的褶皱面积上 ΔV < 50 meV 则问题一判死。
    本函数不计算，也不返回电势或面积分位。
    """
    raise NotImplementedError(
        "TODO: 退极化 ΔV 的纸面估计尚未实现。"
        "门槛已预注册为不少于 90% 面积上 ΔV < 50 meV 则判死。"
    )


def main() -> None:
    """说明预定调用顺序，然后停止。不创建输出文件。"""
    print("问题一骨架。计算尚未开始，无 ΔV，无质子自由能，无面积分位。")
    print("预定接口顺序：")
    print("1. read_afm_wrinkle_morphology")
    print("2. build_dft_supercell")
    print("3. write_vasp_inputs 或 write_qe_inputs")
    print("4. submit_job")
    print("5. search_proton_path_neb（上游接收 ΔG；此处不计算势垒）")
    print("6. evaluate_local_electric_field（纸面 ΔV；不少于 90% 面积上 < 50 meV 则判死）")
    raise NotImplementedError(
        "TODO: 问题一尚未开始，拒绝以占位流程冒充计算结果。"
    )


if __name__ == "__main__":
    main()
