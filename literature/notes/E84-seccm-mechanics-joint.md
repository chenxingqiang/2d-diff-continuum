# E84：SECCM 质子电流图 × AFM 连续介质/FEM 力学反演

日期：2026-12-21。对应 `problems/agent-queue-100.md` 中 E84。这是一次定向检索，不是穷尽文献。

## 问题界定

本笔记问的是：**是否已有工作把（1）SECCM 质子电流空间图** 与 **（2）由 AFM 形貌出发的 FvK/FEM 膜力学反演（面内应变、曲率或预应力场）** 放进**同一个可拟合/可反演的联合框架**里——例如同时估计力学边界条件与势垒或通量参数，并在共登记像素或器件上比较预测与观测。

以下不算「已联合」：

- 只做 SECCM 与 AFM **目视或形态相关**；
- AFM 只提供 **h、L 或粗糙度标量**，再引用文献或 DFT 解释电流；
- FEM 只解 **液相扩散/界面上电荷转移**，形貌来自 AFM 但不反演膜本构或预应力；
- 膜力学反演与 SECCM **不同样品、不同论文**。

## 检索结论（一句话）

**质子 SECCM + AFM 的共配准实验已由 Nature 2023（Wahab 等）占住；AFM 形貌→FvK 应变场有独立力学文献；SECCM + FEM 在其它电化学体系里用于动力学/输运标定。本次检索没有看到把「悬浮二维膜 FvK/FEM 力学反演」与「质子 SECCM 电流图」做联合拟合或贝叶斯反演的已发表工作。**

判读：**共配准叙事竞争激烈；可辨识的多模态联合反演（本仓库 M0/M1/M2 口径）仍是开放生态位。**

## 1. 质子褶皱：SECCM + AFM，非联合力学反演

| 来源 | 做了什么 | 与「联合 FvK/FEM 反演」的距离 |
|------|-----------|-------------------------------|
| Wahab et al., *Nature* 620, 782–786 (2023), DOI [10.1038/s41586-023-06247-6](https://www.nature.com/articles/s41586-023-06247-6) | 高分辨 SECCM 质子电流图；与 AFM 黏附/形貌对照；褶皱、孔边与高电流区域空间相关；DFT 给出应变、曲率对相对势垒 E/E₀ 的趋势 | Methods 写明 AFM 用于估计应变：膜心迹线给出整体约 0.5% 量级；孔缘与褶皱附近「数个百分点」；褶皱用 AFM 测得的 **h 与 L** 与「不能只靠弯曲、需面内应变」的论述一致。**没有**从整张高度图求解 FvK 位移/应力场，也**没有**用 SECCM 电流反演力学参数或逐点拟合 ΔG‡(x) |
| 仓库笔记 `literature/nature-2023-wahab.md` | 同上；强调 5× 来自分布模态经验比，不是逐点通量定律 | — |
| Wahab 博士论文（Warwick，公开 PDF：[WRAP_THESIS_Wahab_2022](https://wrap.warwick.ac.uk/id/eprint/175770/1/WRAP_THESIS_Wahab_2022.pdf)）第 7 章 | 与 Nature 一致的 SECCM–AFM 相关；CVD 样品有同步 topography；DFT 条形图 | 同章表述褶皱旁残余压应变促成输运，仍属**结构–活性相关 + 第一性原理**，不是膜力学反演 |
| Wang, Wu & Hu, *J. Phys. Chem. Lett.*（2026），DOI [10.1021/acs.jpclett.6c02778](https://pubs.acs.org/doi/10.1021/acs.jpclett.6c02778) | 起伏石墨烯上应变与曲率对质子路径的**竞争**（摘要级；仓库 `literature/jpcl-2026-wang-corrugated-graphene.md`） | **无 SECCM、无 AFM 反演**；与实验联合拟合无关 |
| Liebig et al., 扭转双层石墨烯 SECCM 建模（例如 PMC [PMC11284846](https://pmc.ncbi.nlm.nih.gov/articles/PMC11284846/)） | 有限元 + PNP 解 SECCM 条件下的电势与离子场 | **膜褶皱力学与 AFM 反演不在此文主线** |

**小结：** 领域已接受「褶皱/应变区 ↔ 高质子电流」；机制解释走向 DFT 与更新的环分辨计算。**缺口**在于：从 AFM 高度**反演** ε、κ（及不可从单高度图辨识的预应力等）并**同时**用 SECCM 似然约束或区分 M0/M1/M2。

## 2. AFM 形貌 → FvK/连续介质：有先例，但未接 SECCM

| 来源 | 内容 | 备注 |
|------|------|------|
| Rostami et al., *Appl. Phys. Lett.* 117, 021902 (2020)，DOI [10.1063/5.0012817](https://doi.org/10.1063/5.0012817) | 仅用 AFM 拓扑 + 泊松比，数值解 FvK，得到纳米泡应变张量 | 开源 MATLAB：[Nanobubble-Strain-Tensor-Calc](https://github.com/T1618/Nanobubble-Strain-Tensor-Calc)；对象多为纳米泡/鼓膜，**不是**质子 SECCM 器件 |
| npj 2D Mater. Appl. 等：超大石墨烯鼓膜应力（例如 [s41699-024-00485-6](https://www.nature.com/articles/s41699-024-00485-6)） | 模态/形貌反演预应力分布 | 观测量是共振或鼓膜几何，**不是 SECCM** |

这些工作支持「AFM → FvK」路线可行，但**未与 SECCM 质子图共似然**。

## 3. SECCM + FEM + 显微形貌：其它化学体系（E76 邻域）

质子膜之外的先例说明「SECCM 图 + FEM」常见，但物理耦合对象不同：

| 来源 | SECCM | 形貌 | FEM 角色 |
|------|-------|------|----------|
| Wahab 等，ITO 纳米电化学（与博士论文第 3 章一致；Anal. Chem. 路线，见 [PMC9007413](https://pmc.ncbi.nlm.nih.gov/articles/PMC9007413/)） | 氧化还原探针电流图 | 不一定 AFM 全场反演 | **轴对称液相/界面**模型，从 SECCM 曲线提取 k₀、α |
| 牙釉质酸溶（Warwick 论文集，摘要见 [warw.33705715](https://doi.org/10.82444/warw.33705715)） | SECCM 溶蚀 + AFM 蚀坑 | AFM 测蚀坑 | FEM 在**确定传质**下提取本征溶解速率常数 |
| LiCoO₂ 阴极老化（例如 [PMC13583917](https://pmc.ncbi.nlm.nih.gov/articles/PMC13583917/)） | SECCM + AFM + Raman | AFM 粗糙度因子 a_F | 多物理场**正演**解耦形貌与化学，**非**二维 suspended FvK |

它们**不**构成「悬浮石墨烯/hBN 质子膜：FvK 反演 + SECCM 联合拟合」的竞争对手，但表明 SECCM 社区熟悉用 FEM **标定**局域过程——本仓库若做联合反演，方法上可对话，科学上是新问题。

## 4. 与本仓库 `problems/README.md` 的对齐

已写口径要求：

- **共登记** AFM 与 SECCM（公开 Zenodo 仅有文件名级共存，见 `datasets/wahab_2023/README.md`，不能假定已配准坐标）；
- 前向链：几何 → 应变、曲率、（M2）静电势代理 → 势垒/通量；
- **器件级留出**、通量权重 F_flux、可辨识性（φκ 退化等）。

Nature 2023 满足「发现共配准现象」，**不满足**上述反演与模型比较协议。JPCL 2026 满足「势垒对应变–曲率竞争的理论」，**不满足**多模态拟合。

## 5. 竞争 vs 开放生态位

| 层级 | 状态 | 说明 |
|------|------|------|
| 「褶皱处质子更通」实验叙事 | **已有强占位** | Nature 2023 + 后续理论 |
| 「h/L + DFT 相对势垒」半定量解释 | **拥挤** | 与仓库 `problems/breakthrough-scan.md` 一致，不宜再当全新发现 |
| **AFM 全场 FvK/FEM 力学反演**（含不可辨识参数的诚实报告） | **分野有工具，质子 SECCM 未见** | 可引用纳米泡/鼓膜 FvK 数值解，但 suspended 孔膜 + 褶皱非轴对称仍是建模细节 |
| **SECCM 电流图作为第二观测模态约束力学或区分 M0/M1/M2** | **本次未找到直接竞品** | 若实现可微前向 + 器件留出 + 后验变窄，更接近 **方法/反演** 稿件而非重复 Nature 机制文 |
| 电解液屏蔽、溶剂化 ΔG‡、hBN 环分辨、设备级验证 | **仍空或弱** | 见 `problems/breakthrough-scan.md`；与联合反演正交 |

**建议定位：** 不把工作说成「第一个发现褶皱促进质子」；可强调 **identifiability-aware multimodal inference**（队列 E83 用语）：在共登记（或未来共登记）数据上，检验仅应变、应变+曲率、再加 φκ 代理是否在**留出器件**上给出可重复的预测增益。

## 6. 检索限制

- 未系统检索专利、预印本全文与非英文库；「没有找到」仅指本次 Web/已打开仓库笔记范围内的结果。
- 若干 Warwick 论文集页面为论文元数据，未逐章核对是否含未索引的联合反演。
- 未把中科院分区或引用次数写入本文（遵守仓库规则）。

## 7. 相关仓库路径

- 问题队列：E84，`problems/agent-queue-100.md`
- 突破口汇总：`problems/breakthrough-scan.md`
- 数据 caution：`datasets/wahab_2023/README.md`
- 方法停止标准：`problems/README.md`