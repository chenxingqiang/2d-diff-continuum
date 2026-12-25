# A01：hBN 褶皱 / ripple / 起伏上的质子输运（DFT / MD / AIMD，2020–2026）

检索日期：2026-12-21。关键词包括 `hexagonal boron nitride`、`hBN`、`wrinkle`、`ripple`、`corrugation`、`buckling`，与 `proton transport / permeation`，并限定计算论文（DFT、MD、AIMD）。来源为公开页面与摘要，未打开全文的条目只写摘要或图示说明里能核对的内容。检索未穷尽全部数据库。

## 结论（简短）

**在 2020–2026 年间，几乎找不到把「单层 hBN 的褶皱 / ripple / 曲率起伏几何」与「穿膜质子势垒或 AIMD 路径」在同一篇计算工作里系统做完的论文。** 最常见局面是：（i）实验 + SECCM 在 hBN 上对照褶皱与电流；（ii）第一性原理只算**平直或石墨烯 ripple 模型**的相对势垒；（iii）hBN 的 ripple **力学** MD，正文未算质子；（iv）hBN 质子 DFT/AIMD 针对**平直膜或缺陷**，不是 wrinkles。对仓库关心的**多模态反演（形貌 + 电流 + 模型 M0/M1/M2）**，上述文献大多**留缺口**：缺 hBN 褶皱上的逐点/逐环势垒场、缺与 AFM 同尺度的可辨识性讨论、缺溶剂化与屏蔽的一一体计算。

## 纳入条目（按与题干的贴合度排序，最多 8 篇）

1. **Proton transport through nanoscale corrugations in two-dimensional crystals**（2023）  
   - DOI：https://doi.org/10.1038/s41586-023-06247-6  
   - 相关性：SECCM + AFM 在**单层 hBN**上把质子电流与 wrinkles、孔缘及无显式形貌区（归因于 nanoripples）对照；附 DFT 说明应变与曲率降低**电子云密度**从而利于质子透过。Extended Data 中质子穿透势垒的波纹/应变算例针对**石墨烯**几何，不是 hBN 褶皱原子模型。  
   - 多模态反演缺口：**有**——实验侧有 hBN 形貌–电流共配准，计算侧未给出 hBN 褶皱上的局域势垒图或环分辨场，无法直接喂给 M1/M2 形变分解。

2. **Proton-shuttling nanosheet membranes enable high-power-density protonic fuel cells**（2026）  
   - DOI：https://doi.org/10.1126/sciadv.aea1569  
   - URL：https://www.science.org/doi/10.1126/sciadv.aea1569  
   - 相关性：高温下 **BN 纳米片**与石墨烯一样出现 buckling ridges；**AIMD** 用环面积分布与温度联系穿纳米片质子透过（正文将热畸变与 Nature 2023 的 wrinkles/strain 叙述并提）。模型是统计环扩张，不是 AFM 尺度的单条 wrinkle 几何。  
   - 多模态反演缺口：**有**——缺空间分辨褶皱几何与局域通量的联合反演输入；与球磨缺陷的偏差在正文有讨论。

3. **Machine Learning−Accelerated Discovery of Proton-Conducting 2D Materials for Proton Exchange Membranes**（2025）  
   - DOI：https://doi.org/10.1021/acsnano.5c15161  
   - 相关性：大规模 **AIMD** 得到多种二维材料（含 hBN）的**平直**穿膜质子势垒，用于机器学习筛选；石墨烯/hBN 作实验对照，**不算** ripple 或 wrinkle 应变场。  
   - 多模态反演缺口：**有**——化学组成维度的先验，不能替代「hBN 起伏形貌 → 局域 ΔG‡」分支。

4. **Modulation of Proton Permeation through Defect Engineering in Hexagonal Boron Nitride**（2024）  
   - DOI：https://doi.org/10.1021/acs.jpcc.4c03966  
   - 相关性：**DFT** 势垒 + 一维隧穿模型研究** pristine / 缺陷 hBN** 的质子透过与通量权重；对象为平面或点缺陷，不是褶皱诱导应变。  
   - 多模态反演缺口：**有**——缺陷工程与形貌应变是正交自由度，未与 wrinkles 耦合。

5. **Neighbor-Atom Effects on Proton Transport through Two-Dimensional Lattices**（2026）  
   - DOI：https://doi.org/10.1021/acs.jpcc.6c01451  
   - 相关性：第一性原理扫描**石墨烯六元环邻位** B/N 取代的质子势垒，摘要强调过渡态邻键压缩/伸长；涉及 hBN 化学环境但**非**起伏几何。  
   - 多模态反演缺口：**有**——仓库 `problems/breakthrough-scan.md` 已记：可能与 JPCL 2026 褶皱曲率结论叠加，但未见与 hBN wrinkle 共算。

6. **Machine Learning Potential for Hexagonal Boron Nitride Applied to Thermally and Mechanically Induced Rippling**（2020）  
   - DOI：https://doi.org/10.1021/acs.jpcc.0c05831  
   - URL：https://arxiv.org/abs/2007.11448  
   - 相关性：**GAP + MD** 再现 hBN 热/力致 **rippling** 与石墨烯对照；结论为 hBN 弯曲刚度更低、起伏幅度略大。正文展望用 rippled 结构作**质子转移** DFT 的起点，**本篇未算质子**。  
   - 多模态反演缺口：**有**——有力学波纹 ensemble，缺质子可观测量。

## 未纳入但检索中常见（避免误判为「已算 hBN 褶皱质子」）

| 题名线索 | 年份 | 原因 |
| --- | --- | --- |
| *Competing Effects of Strain and Curvature on Proton Transport through Corrugated Graphene*（JPCL，DOI 10.1021/acs.jpclett.6c02778） | 2026 | 褶皱质子 **逐环 DFT** 针对**石墨烯**，不是 hBN。 |
| *Computationally guided design of graphene-like 2D-membranes…*（APL Energy 2026，仓库 `aplenergy-2026-substituted-graphene.md`） | 2026 | 化学取代筛选；起伏仅作实验因素讨论，非 hBN wrinkle 计算。 |
| *Nanoripples in graphene: A remarkable structure for proton mass transport*（The Innovation Materials，DOI 10.59717/j.xinn-mater.2024.100053） | 2024 | **述评**，复述 Nature 2023；非独立 DFT/MD。 |
| Kroes *et al.* 平直/褶皱 h-BN 质子 DFT（*Phys. Chem. Chem. Phys.* 2017） | 2017 | **早于** 2020 窗口；含 buckled h-BN 简化模型，常被 2023 文引用。 |

## 对 A01 任务书的含义

- **不是**「文献空白」——hBN 褶皱上的**实验**电流不均匀性已有 Nature 2023；2026 Science Advances 给出 BN 片高温起伏与 AIMD 统计机制。  
- **是**「计算–几何–反演」空白：仍缺 **hBN 专用**、**褶皱分辨**、可与 SECCM/AFM 同图对齐的 DFT/AIMD 势垒或通量权重场，用于多模态模型比较与可辨识性报告。  
- 若下一 步检索，宜追踪：Lozada-Hidalgo / Geim 组 2026 高温 BN 工作的 Supporting AIMD 细节；以及是否出现把 JPCL 2026 石墨烯「应变–曲率–逐环」框架移植到 hBN 的预印本（本次检索**未**核对到已发表版本）。