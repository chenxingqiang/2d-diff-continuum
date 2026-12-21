# A06：MLIP/NNP 在弯曲/褶皱/应变晶格上的质子穿膜势垒

- 队列：`problems/agent-queue-100.md` 任务 A06
- 检索窗口：2023–2026（并记入窗口外、但可拼 workflow 的邻近工作）
- 检索日：2025-12-21
- 范围：**二维晶格穿膜**（经六元环等 basal 路径的势垒或 AIMD 穿膜），几何为 **褶皱、ripple、显式曲率或机制性应变**，不是化学功能化后的 **graphanol/graphamine 表面 Grotthuss**。
- 说明：这不是计算结果。只记录能核对题名的公开来源；全文未打开的，只写摘要或已抓取段落里有的句子。

## 检索结论

在 2023–2026 文献中，**未发现**同时满足下列三点的同行评议或预印本工作：

1. 使用 **MLIP / NNP / 深度学习势**（如 GAP、Behler–Parrinello、DeePMD、NequIP、MACE、hNN 等）作为穿膜轨迹的能量与力来源；
2. 晶格为 **非平面**（预置褶皱、ripple MD、曲率约束、与 SECCM 同类的应变–曲率耦合形貌），而不是仅平直超胞加均匀双轴应变；
3. 报告 **质子穿膜**势垒、CI-NEB 最小能量路径或穿膜 AIMD，而不是水/氢在纳米管或功能化表面的输运。

因此 A06 对应的是 **方法缺口**，不是「已有 MLIP 论文但被忽略」。与形貌相关的质子势垒目前主要由 **第一性原理**（Wahab et al. Nature 2023；Wang et al. J. Phys. Chem. Lett. 2026）承担；与 ML 相关的高通量工作（Li et al. ACS Nano 2025）针对 **平直**二维结构，不把局部曲率当作输入几何。

对本仓库主线（M0/M1/M2 多模态反演）：**不能**用现有 MLIP 文献直接替代「起伏晶格上的 ΔG‡ 场」；更现实的路径是 **DFT 或反应性 MLIP 在代表性弯曲构型上造训练集**，或 **结构 MLIP 生成 ripple 构型 + 量子化学算穿质子** 的两步法（下文「可拼接」条目）。

## A. 形貌 + 穿膜质子（第一性原理，非 MLIP）

这些论文定义了问题与 DFT 基准，但 **不是** MLIP/NNP 研究；列在此处是为了与 A06 区分，避免把 Wang 2026 误标为机器学习势工作。

| 文献 | 几何/方法 | 与 A06 关系 |
|------|-----------|-------------|
| Wahab et al., *Nature* 2023, [s41586-023-06247-6](https://www.nature.com/articles/s41586-023-06247-6) | SECCM + AFM；DFT：约 5% 拉伸降低势垒、ripple 上应变+曲率进一步降低 | 实验–DFT 标杆；势垒数值见 Extended Data，**非 MLIP** |
| Wang, Wu & Hu, *J. Phys. Chem. Lett.* 2026, [10.1021/acs.jpclett.6c02778](https://doi.org/10.1021/acs.jpclett.6c02778) | 第一性原理，**单道褶皱**上逐环穿膜路径；曲率最大处不一定最易透 | 细化局域应变/初态竞争；**非 MLIP**；仓库另见 `literature/jpcl-2026-wang-corrugated-graphene.md` |
| Bahamon et al., *APL Energy* 2026, [aplenergy 笔记](../aplenergy-2026-substituted-graphene.md) | 化学取代石墨烯的 DFT 势垒；正文将纳米起伏列为可能缩小真空–实验差距的因素 | **平直/取代化学**，不是 MLIP + 褶皱 |

## B. MLIP/NNP + 褶皱/ripple/应变形貌（无质子穿膜势垒）

| 文献 | 势类型 | 内容（仅摘要级） | 与 A06 关系 |
|------|--------|------------------|-------------|
| Hawthorne et al., *J. Phys. Chem. C* 2025, [10.1021/acs.jpcc.5c03470](https://doi.org/10.1021/acs.jpcc.5c03470)（arXiv:2505.12140） | 反应性 MLIP（AIMD 训练） | 大单层石墨烯应力–应变、断裂、声子；**未涉及 H⁺ 穿膜** | 可提供 **大尺度应变/撕裂** 构型生成器，需另算质子 |
| Ataei et al., *Phys. Scr.* 2025, [10.1088/1402-4896/adf897](https://doi.org/10.1088/1402-4896/adf897) | **hNN-Grx** 神经网络势（OpenKIM） | 空位浓度对 **corrugation** 的 MD；训练集含多种应变与缺陷 | **形貌 MD 有、质子无**；引用 Thiemann 等的 CAF 度量 |
| Huang et al., arXiv 2023, [2310.19306](https://arxiv.org/abs/2310.19306) | **DeePMD**（NN-F3） | 石墨烯与 h-BN **裂纹/极端面内应变** 主动学习势 | 覆盖高应变非平衡态；**无质子** |
| Thiemann 博士论文（UCL 2022，PDF: [discovery.ucl.ac.uk/10154960](https://discovery.ucl.ac.uk/id/eprint/10154960/2/flthiemann_final.pdf)） | **hBN-GAP**、GAP-20 | 热/机械 ripple、缺陷致褶皱；结论章 **展望未来** 用 ripple 构型研究 **proton transfer**（引用 Hu et al. *Nature* 2014 等） | **显式承认质子+褶皱尚未用 GAP 完成**；hBN-GAP 公开于 [libatoms.org](http://www.libatoms.org) |

窗口外但常被 ripple MD 引用的：**Thiemann et al., *J. Phys. Chem. C* 2020**（hBN-GAP ±2% 应变 ripple）、**Rowe et al., *Nano Lett.* 2021**（GAP-20 缺陷致 corrugation）——机械形貌基础设施，**不含质子穿膜**。

## C. 机器学习 + 质子（排除或仅弱相关）

按用户要求，**graphamine/graphanol 平面膜 Grotthuss** 不算 A06 答案；下列仍列入以免检索重复劳动。

| 文献 | 类型 | 排除/弱相关原因 |
|------|------|-----------------|
| Li et al., *ACS Nano* 2025, [10.1021/acsnano.5c15161](https://doi.org/10.1021/acsnano.5c15161) | AIMD + **Random Forest** 等回归模型预测 **平直** 2D 穿膜势垒 | ML 在 **组成/描述符** 层，不是 MLIP 轨迹；**无曲率几何**（见 `literature/acsnano-2025-aimd-proton-screening.md`） |
| Ananthabhotla et al., *J. Phys. Chem. C* 2025, [10.1021/acs.jpcc.5c05356](https://doi.org/10.1021/acs.jpcc.5c05356) | **DeePMD** 于 **graphamine** | 面内 **Grotthuss**，非缺陷/曲率穿膜 |
| Achar et al. / Johnson 组 graphanol DeePMD（2023 及以后） | 同上 | 功能化 sp³ 膜，非起伏 sp² 穿环 |
| Azom et al., *Chem. Commun.* 2025, [10.1039/d5cc03431k](https://doi.org/10.1039/d5cc03431k) | **深度势** GO–水界面质子转移 | 氧化片 + 溶剂化，不是 sp² 褶皱穿膜 |
| MACE 等 + hBN **平面狭缝**水合氢/氢氧根（如 OSTI [3014615](https://www.osti.gov/pages/servlets/purl/3014615)） | ML 加速 AIMD | **层间受限水合离子**，不是褶皱 lattice 穿膜势垒 |

## D. 非 MLIP、但含自发 ripple + 穿膜 MD（对照）

| 文献 | 力场 | 备注 |
|------|------|------|
| Shaharudin et al., *ACS Appl. Energy Mater.* 2025, [10.1021/acsaem.5c02702](https://doi.org/10.1021/acsaem.5c02702) | **ReaxFF**，非 MLIP | 允许面外起伏形成 ripple；讨论曲率与电荷密度对 H⁺ 翻转穿环的影响；引用 Wahab 2023 等。**不能当作 NNP 证据**，仅说明「起伏 + 穿膜 MD」在经典反应力场中已有 |

（上表 ACS AEM 题名：*Insights into Proton Permeation Mechanism in Graphene and Graphene Oxide for PEM Fuel Cells*，2025-11-10 在线。）

## 对本仓库的含义

1. **反演目标**：若要把 SECCM 图上褶皱热点接到 **局域 ΔG‡**，目前应优先对齐 **DFT 路线**（Wahab Extended Data；Wang 2026 逐环景观），而不是引用某篇现成的「褶皱 MLIP 质子论文」。
2. **可执行的 MLIP 路线（文献支撑的组合，非已有论文）**  
   - 用 **hBN-GAP / GAP-20 / hNN-Grx / Hawthorne MLIP** 生成 **ripple/预应变构型 ensemble**；  
   - 对 representative 环中心用 **DFT CI-NEB 或少量含 H 的 MLIP（需主动学习含 transition state）** 算穿膜势垒；  
   - 或扩展 Li 式高通量，但在 AIMD 训练集中 **加入弯曲超胞**（当前 ACS Nano 2025 流水线未做）。
3. **勿混用机制**：graphanol/graphamine 的 **meV 级表面扩散** 与 pristine 石墨烯 **~eV 穿环** 不是同一物理；弯曲 sp² 膜上 flexoelectric 与静电（仓库其他笔记）也 **不能** 从 Grotthuss MLIP 论文类推。
4. **与队列 F90**：MACE/NequIP **用于质子穿膜** 的公开案例在 2023–2026 检索中仍偏向 **水溶液/界面**；**弯曲晶格穿膜** 仍为空缺。

## 建议后续检索式

- `"machine learning potential" AND (corrugat* OR wrinkle OR ripple) AND (proton permeation OR proton barrier) AND graphene`
- `GAP OR "neural network potential" AND "proton transport" AND hBN AND strain`
- 预印本服务器：ChemRxiv / arXiv cond-mat.mtrl-sci 按月补扫（本笔记完成时 parallel-cli 未安装，主要用公开页面摘要）。

## 链接索引

- Nature 2023 起伏质子：[https://www.nature.com/articles/s41586-023-06247-6](https://www.nature.com/articles/s41586-023-06247-6)
- JPCL 2026 褶皱石墨烯 DFT：[https://doi.org/10.1021/acs.jpclett.6c02778](https://doi.org/10.1021/acs.jpclett.6c02778)
- ACS Nano 2025 ML 筛选（平直）：[https://doi.org/10.1021/acsnano.5c15161](https://doi.org/10.1021/acsnano.5c15161)
- Phys. Scr. 2025 hNN-Grx corrugation：[https://doi.org/10.1088/1402-4896/adf897](https://doi.org/10.1088/1402-4896/adf897)
- JPCC 2025 石墨烯 MLIP：[https://doi.org/10.1021/acs.jpcc.5c03470](https://doi.org/10.1021/acs.jpcc.5c03470)
- NN-F3 极端力学 DeePMD：[https://arxiv.org/abs/2310.19306](https://arxiv.org/abs/2310.19306)
- Thiemann 论文（hBN-GAP + 未来质子）：[https://discovery.ucl.ac.uk/id/eprint/10154960/](https://discovery.ucl.ac.uk/id/eprint/10154960/)
- ACS AEM 2025 ReaxFF ripple（非 MLIP）：[https://doi.org/10.1021/acsaem.5c02702](https://doi.org/10.1021/acsaem.5c02702)