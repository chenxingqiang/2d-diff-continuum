# A02：hBN 与 graphene 在相近几何下曲率符号 / 应变对照与质子穿膜或 SECCM（2020–2026）

检索日期：2026-12-21。题干要求：**同一或可对齐的几何**（褶皱、h/L、悬挂膜 SECCM 器件等）下，比较 **hBN 与 graphene** 的 **曲率符号**（凸 / 凹）或 **应变热点** 对 **穿膜质子电流 / 势垒** 的响应；遵守仓库连续介质约定：开路 flexovoltage 记 **ΔV = φκ** 且标明 **未屏蔽**（电解质中常数 φ 不能直接沿用真空 DFT 表，见 `literature/prl-2021-springolo-flexovoltage.md`）。来源为 Nature / ACS / Science 出版页、PMC 全文与仓库已有卡片；**未打开全文的条目只写摘要或 Methods 可核对句**。检索未穷尽预印本与学位论文。

## 结论（三条，对应任务返回）

1. **室温 SECCM 最直接的对照实验只有 Nature 2023 一条链**：石墨烯与单层 hBN 采用相同的悬挂 SiNₓ 孔 + Nafion 收集极 + SECCM（HCl）协议；两种材料均在 **褶皱与孔缘应变区** 出现高质子电流像素，且 hBN 器件平均电流高于石墨烯（正文引用早期宏观约 50 倍）。但该文 **未** 在同一张图上按 **凸 / 凹曲率符号** 分解电流，配套 DFT 的 ripple / 应变–曲率算例针对 **石墨烯**，不是 hBN 褶皱原子模型。
2. **曲率符号分辨的质子第一性原理目前仅见于石墨烯（JPCL 2026）**：同一机械褶皱内逐环势垒显示 **凹曲率** 更强稳定吸附初态，最透过的环不必曲率最大；**没有** 2020–2026 同行评议论文在 **相同褶皱几何** 上对 hBN 做平行的逐环 / 凸–凹对照。
3. **「同几何」在力学与高温 AIMD 上有 hBN–石墨烯并列，但不闭合 SECCM 曲率符号题**：JPCC 2020 用热 / 力致 ripple 的 **相同 MD 流程** 比较两材料（hBN 起伏略大）；Science Advances 2026 在 **250°C** 对单层石墨烯与 BN 纳米片均观察到屈曲脊并做环面积 AIMD，但 **不是** 室温 SECCM，也 **未** 报告凸 / 凹符号图。多模态反演（M0/M1/M2）仍缺：**共配准形貌 κ 符号场 + hBN 与 graphene 并排 + 穿膜通量权重** 的可下载数据或联合拟合。

## 曲率符号与观测量（读文献时用）

| 约定 | 说明 |
|------|------|
| 仓库连续介质 | 峰顶 κ = ∂²w/∂x²：**向上凸起为负**（与部分论文 Gaussian 起伏图需配准后核对） |
| SECCM 观测量 | 稳态收集极电流像素（fA–pA），**不是**裸 ΔG‡；应用 **通量权重** 与激活模型并列报告 |
| 开路静电 | ΔV = φκ **未屏蔽**；与 SECCM 外加偏压、双电层屏蔽分层讨论，勿把 P = μ/R 与膜厚相乘当作二维默认 |
| 氢化 vs 穿膜 | Nat Commun 2025 石墨烯电化学氢化有凸 / 凹 DFT 分辨，**观测量不是穿膜 SECCM**（见 `literature/notes/A04-convex-concave.md`） |

## 纳入条目（≤8 篇，DOI 均可在出版页核对）

### 1. 实验：双材料、同器件类、应变 / 褶皱相关（无曲率符号分解）

**Amtsov et al., *Nature* 620, 782–786 (2023).**  
- DOI：https://doi.org/10.1038/s41586-023-06247-6  
- 相关性：SECCM + AFM 于 **机械剥离单层 graphene 与 hBN**；褶皱（h/L ≈ 0.06–0.18）与孔缘与高电流相关。hBN 图出现 ~10 pA 肩与 ~50 pA 褶皱峰，正文给出褶皱相对「无显式形貌区」约 **5 倍** 加速（分布模态经验比）。DFT：应变 + 曲率降低电子云密度、利于透过；Fig. 2g 为 **E/E₀** 相对势垒，算例为 **石墨烯** ripple（例 3.3% 双轴应变、h/L = 0.10）。  
- 对 A02：**有部分「同几何类」实验对照**，**无** 曲率符号 / hBN 褶皱 DFT 对照。  
- 本地：`literature/nature-2023-wahab.md`、`datasets/wahab_2023/`。

### 2. 第一性原理：曲率符号 + 穿膜质子（仅石墨烯）

**Wang, Wu & Hu, *J. Phys. Chem. Lett.* (2026).**  
- DOI：https://doi.org/10.1021/acs.jpclett.6c02778  
- 相关性：机械扭曲 **石墨烯** 单褶皱内 **逐环** 质子路径；**凹曲率** 特别稳定吸附初态；弱曲率环势垒可低于强曲率环。摘要 **无** hBN、无 SECCM。  
- 对 A02：提供 **曲率符号机制模板**，**不能** 外推 hBN 符号图未经计算。  
- 本地：`literature/jpcl-2026-wang-corrugated-graphene.md`。

### 3. 力学 MD：hBN 与 graphene 相同 ripple 协议（无质子）

**Thiemann et al., *J. Phys. Chem. C* (2020).**  
- DOI：https://doi.org/10.1021/acs.jpcc.0c05831  
- 相关性：hBN-GAP 与 graphene-GAP 并列；热 / 机械 ripple **η ≈ 0.85** 标度相近，hBN 因弯曲刚度更低 **面外起伏略大**；压缩 −0.25%～−0.5% 两材料均出现 soliton-like ripple 相变。正文展望 rippled 结构可作质子 DFT 起点，**本篇未算质子**。  
- 对 A02：**几何 ensemble 可对照**，**无** 曲率符号–质子观测量。  
- 本地：`literature/notes/A01-hbn-wrinkle-proton.md` 已引。

### 4. 高温：双材料屈曲脊 + AIMD 环扩张（非室温 SECCM、无符号图）

**He et al., *Sci. Adv.* (2026).**  
- DOI：https://doi.org/10.1126/sciadv.aea1569  
- 相关性：**250°C** 下单层 graphene 与 BN 纳米片出现 **buckling ridges**；AIMD 将环面积分布与穿纳米片速率常数联系，并引用 Nature 2023 SECCM 褶皱叙事。缺陷球磨与无缺陷模型偏差在正文讨论。  
- 对 A02：**材料并排 + 起伏**，但 **温度、堆叠膜、化学环境** 与 Wahab 悬挂膜 SECCM **不对齐**；**未** 做凸 / 凹分辨。  

### 5. 化学基线：平直膜 hBN vs graphene（非褶皱几何对照）

**Li et al., *ACS Nano* 20, 719–730 (2025).**  
- DOI：https://doi.org/10.1021/acsnano.5c15161  
- 相关性：大规模 **AIMD** 平直穿膜势垒 + ML 筛选；hBN 与 graphene 作实验化学对照，**不算** wrinkle 应变场或曲率符号。  
- 对 A02：解释 **宏观通透性差** 的材料本底，**不能** 替代「同几何曲率符号」分支。  
- 本地：`literature/acsnano-2025-aimd-proton-screening.md`。

### 6. 化学取代 vs 曲率：石墨烯格点上的 B/N（非同一物理褶皱）

**Neighbor-Atom Effects…, *J. Phys. Chem. C* (2026).**  
- DOI：https://doi.org/10.1021/acs.jpcc.6c01451  
- 相关性：在 **石墨烯六元环邻位** 换 B/N 调质子势垒；讨论邻键压缩 / 伸长，**不是** hBN 膜与 graphene 膜共享一条 wrinkle 几何。  
- 对 A02：与队列 **A08** 相邻；**不构成** A02 要求的「同几何 hBN–graphene 曲率符号」实验或计算。  
- 本地：`literature/jpcc-2026-neighbor-atoms.md`。

### 7. hBN 质子 DFT（平面 / 缺陷，无起伏曲率符号）

**Modulation of Proton Permeation through Defect Engineering in Hexagonal Boron Nitride, *J. Phys. Chem. C* (2024).**  
- DOI：https://doi.org/10.1021/acs.jpcc.4c03966  
- 相关性： pristine / 缺陷 **hBN** 隧穿与通量权重；**无** 褶皱应变或 κ 符号景观。  
- 对 A02：hBN 化学通道参数，与形貌正交。  

### 8. 相邻：同光滑弯曲剖面的跨材料静电（非质子 SECCM）

**Jia et al., *ACS Nano* (2026).**  
- DOI：https://doi.org/10.1021/acsnano.6c13111  
- 相关性：给定 **光滑弯曲剖面** 下 DFT 验证 **graphene 与 h-BN** 等七种二维材料的弯曲 flexoelectric 响应；极化来自张 / 压面电荷转移。**不是** 质子穿膜或 SECCM。  
- 对 A02：若 M2 纳入 **ΔV = φκ（未屏蔽）** 材料系数，这里有 **同剖面** 的 φ 对比线索，但 **尚未** 与 Wahab / JPCL 质子数据联合。  
- 本地：`literature/acsnano-2026-sublattice-flexoelectricity.md`。

## 未纳入（避免误当作 A02 已解决）

| 线索 | 原因 |
|------|------|
| *Mechanism of the electrochemical hydrogenation of graphene*, Nat. Commun. 2025, [10.1038/s41467-025-65771-3](https://doi.org/10.1038/s41467-025-65771-3) | 石墨烯 **凸 / 凹** DFT，观测量为 **氢化电流**，非 hBN，非穿膜 SECCM |
| *Nanoripples in graphene…*, Innov. Mater. 2024, [10.59717/j.xinn-mater.2024.100053](https://doi.org/10.59717/j.xinn-mater.2024.100053) | 述评；复述 Nature 2023，无新双材料符号对照 |
| Guo et al., h-BN flexoelectricity vs graphene, *Extrem. Mech. Lett.* 2022 | 弯曲 **φ** 对比，**无** 质子 / SECCM；可作为静电背景，本篇已满 8 条 |
| Kroes et al., *PCCP* 2017 | 早于 2020；含简化 buckled h-BN，非 2020–2026 窗口主证据 |

## 文献缺口（是否仍缺口：**是**）

**仍缺（本次检索未发现已发表工作）**

1. **同一褶皱几何**（或可共享的 Gaussian / MD 褶皱坐标）上，hBN 与 graphene **并排** 的 **逐环 / 逐点** 穿膜质子势垒，且按 **凸 / 凹 κ** 符号出图。  
2. **室温 SECCM + AFM 共配准** 上，对 **hBN 与 graphene 并列器件** 检验：高电流像素是否系统落在 **相同符号曲率** 或仅共同追随 **应变幅值**（Nature 2023 未做符号统计）。  
3. 将 JPCL 2026 **凹初态稳定** 机制迁移到 hBN 的 **第一性原理** 或 **与 SECCM 对齐的连续介质 + 通量权重** 联合反演（队列 E84、C39）。  

**已有、可写进反演叙事但不闭合 A02 的**

- 双材料 SECCM 褶皱–电流 **定性一致**（Nature 2023）。  
- 石墨烯 **曲率符号非单调** 穿膜景观（JPCL 2026）。  
- 双材料 **ripple / 屈曲** 力学或高温 AIMD **并排**（JPCC 2020；Sci. Adv. 2026）。  
- 同弯曲剖面 **flexoelectric** 材料对比（ACS Nano 2026），需与 **屏蔽电解质** 中的 SECCM 分层。

## 对仓库任务书的含义

- A02 **不是**「完全没有 hBN–graphene 对照」——Nature 2023 与部分力学 / 高温工作有 **并排** 叙事。  
- A02 **是**「**同几何 + 曲率符号 + 穿膜质子 / SECCM**」的 **专门空白**：计算侧缺 hBN 版 JPCL 2026；实验侧缺符号化 κ 与双材料统计检验。  
- 下一步检索建议：`corrugated hexagonal boron nitride proton` 预印本；Geim / Lozada-Hidalgo 组是否在 Extended Data 或后续稿放出 **hBN ripple DFT**；是否有人将 **邻居原子**（JPCC 2026）与 **褶皱曲率** 在同一 hBN 超胞中联合优化。