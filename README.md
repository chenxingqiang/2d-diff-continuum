# 2d-diff-continuum

本仓库研究二维膜上的可微、跨模态反演：从形貌与输运测量里分解应变、曲率、静电与化学因素对质子输运的贡献，并报告可辨识性和不确定性。本构参数来自 DFT 或 MLIP。结构弛豫留在上游；连续介质与有限元不代替 DFT。

溶剂化质子自由能由上游计算。本仓库接收势垒代理或 ΔG‡(ε, κ, Φ) 的接口，不把真空 NEB 当作溶剂化势垒。

## 问题

> 能否从多模态纳米测量中，以可辨识、带不确定性的方式，分开形貌引起的应变、曲率静电和化学 / 电化学因素对质子输运的贡献？

不预设 flexoelectric 贡献大或小，也不预设应变一定主导。模型比较是：

- M0：ΔG‡ = f(ε)
- M1：ΔG‡ = f(ε, κ)
- M2：ΔG‡ = f(ε, κ, Φ)

用留出器件上的 SECCM 预测、而不是面积分位上的裸电压，决定 M2 是否必要。

开路 flexovoltage 写成 ΔV = φ κ，不是 P = μ/R 再乘膜厚。裸 ΔV 不是势垒变化。激活输运要同时看面积权重和通量权重。

## 投稿位置

按现有范围不投 Nature Methods。首选方向是 Nature Computational Science、Nature Nanotechnology、Nature Materials 或 Nature Communications / npj Computational Materials。只有方法本身成为生物膜或质子通道等基础生命科学问题的核心应用时，才重新评估 Nature Methods。

滑动铁电不在主线，见 `problems/archive-sliding-ferroelectricity.md`。

## 目录

- `literature/`：已核对论文笔记。
- `problems/`：方法问题、可辨识性和停止标准。
- `computations/`：量纲审计与旧骨架。审计脚本不产生实验结论。
- `results/`：以后的计算输出。目前没有结果。

## 当前状态

文献笔记已写入 `literature/`，包括 Wahab 2023、Tong 2024、2026 年褶皱质子势垒摘要与 flexovoltage 原文表。百条代理队列见 `problems/agent-queue-100.md`；子代理检索笔记在 `literature/notes/`。突破口检索见 `problems/breakthrough-scan.md`。审计脚本里的 φ 区间仍与 Springolo 表不一致（队列 D68）。单卡 A100 小时区间仍是原先议定的规划估计，不因问题改写而改成新的实测。跨模态反演和 SECCM 拟合都还没有开始。

本仓库为私人研究仓库。规划数字不是新的测量。
