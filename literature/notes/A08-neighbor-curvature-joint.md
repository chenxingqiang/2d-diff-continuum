# A08：邻位原子效应与局部曲率/褶皱质子是否已有联合论文

- 队列：`problems/agent-queue-100.md` 任务 A08  
- 检索窗口：**2020-01-01 — 2026-12-31**（必要时记入窗口外对照，不作为 A08 正面结论）  
- 检索日：2026-12-21  
- 范围：二维晶格**穿膜质子**（经六元环等 basal 路径的势垒或实验电流），不是 graphamine 表面 Grotthuss、不是 HER 电催化主路径。  
- 说明：这不是计算结果。只归纳能核对题名的公开摘要/出版页；全文未打开的条目不补势垒 eV。

## 问题（联合判据）

本次要的是**同一篇**同行评议论文（或预印本，若单独标明）在同一工作里同时满足：

1. **邻位原子通道**：与 `literature/jpcc-2026-neighbor-atoms.md` 同类的机制——透过环**外围邻近原子**的化学环境（如 B/N 取代、BxCyNz Lattice、过渡态邻键伸缩）系统改变穿膜势垒，而不是仅讨论「整个材料是 hBN」的固有 B–N 骨架。  
2. **局部曲率/褶皱通道**：与 `literature/jpcl-2026-wang-corrugated-graphene.md` / Nature 2023 同类——**非平面**机械起伏、ripple、或显式曲率/应变场下的质子透过（逐环或共配准形貌–电流），而不是平直超胞上的均匀双轴应变 alone。

缺一即视为**单轴**文献，不算 A08 的「联合」。

## 检索结论（一句话）

**2020–2026 间未发现**同时完成上述两条的已发表论文。最接近的是厦门大学 **Wang / Wu / Hu** 组在 2026 年拆成的两篇第一性原理工作（邻位化学 **vs** 褶皱几何），以及若干只覆盖**化学取代**或只覆盖**形貌**的论文；**没有任何一篇在褶皱/逐环几何上计算 BxCyNz 邻位取代对穿膜势垒的叠加**。

对本仓库：M0/M1/M2 若只套 JPCL 的 κ–应变景观，可能漏掉 JPCC 的邻键协同；两者目前需**手工拼接**或等新联合论文/同组后续工作，不能引用现成「联合」文献。

## A. 两条单轴主轴（2026，同组但非同一篇）

| 轴 | 文献 | 几何 | 化学/邻位 | 与 A08 关系 |
|----|------|------|-----------|-------------|
| 邻位 | Wang, Wu & Hu, *J. Phys. Chem. C* **2026**, DOI [10.1021/acs.jpcc.6c01451](https://doi.org/10.1021/acs.jpcc.6c01451) | 摘要：**平直**衍生晶格，六元环**邻位** B/N 取代的 BxCyNz；几何参数拟合势垒 | 强邻位；**无**机械褶皱/逐环曲率 | 仓库 `literature/jpcc-2026-neighbor-atoms.md` |
| 曲率 | Wang, Wu & Hu, *J. Phys. Chem. Lett.* **2026**, DOI [10.1021/acs.jpclett.6c02778](https://doi.org/10.1021/acs.jpclett.6c02778) | **单道褶皱**石墨烯，逐环应变+曲率；**纯碳**环 | 无邻位取代扫描 | 仓库 `literature/jpcl-2026-wang-corrugated-graphene.md` |

出版页显示两篇作者重叠（Xuanyu Wang, Anan Wu\*, Sheng Hu\*），主题为质子透过，但**题名与摘要均未把「邻位取代扫描」与「褶皱逐环场」放在同一套结果里**。因此它们是**互补拆分**，不是 A08 所问的联合论文。

## B. 形貌轴：褶皱/曲率 + 质子（无 JPCC 式邻位模型）

| 文献 | 年份 | 摘要级内容 | 缺什么 |
|------|------|------------|--------|
| Wahab *et al.*, *Nature* 620, 782–786, [10.1038/s41586-023-06247-6](https://doi.org/10.1038/s41586-023-06247-6) | 2023 | SECCM+AFM：wrinkles 与质子电流相关；DFT：**石墨烯 ripple** + 应变降低势垒 | DFT 为** pristine C** ripple；实验含 hBN 但无「邻位取代×褶皱」共算 |
| Wang *et al.*, JPCL 2026（上表） | 2026 | 褶皱内逐环穿膜竞争 | 无 B/N 邻位取代 |
| Li *et al.*, *The Innovation Materials* [10.59717/j.xinn-mater.2024.100053](https://doi.org/10.59717/j.xinn-mater.2024.100053) | 2024 | 述评纳米 ripple 与质子；复述 Nature 2023 | 无联合邻位模型 |
| Shaharudin *et al.*, *ACS Appl. Energy Mater.* 2025（A06 笔记收录） | 2025 | ReaxFF：允许 ripple 形成，讨论曲率与穿环 | **非**邻位 B/N 系统扫描；非 MLIP/DFT 邻键模型 |

## C. 化学/邻位轴：取代或邻环境 + 质子（无褶皱几何）

| 文献 | 年份 | 摘要级内容 | 缺什么 |
|------|------|------------|--------|
| Bahamon *et al.*, *APL Energy* 4, 016102 (2026) | 2026 | ~120 种 **平直** 取代石墨烯 DFT；正文将**纳米起伏**列为缩小理论–实验差距的因素之一 | 计算几何**非**褶皱；非 JPCC 的「环邻位」专用图景（见 `literature/aplenergy-2026-substituted-graphene.md`） |
| Wang *et al.*, JPCC 2026（上表） | 2026 | 邻位 B/N + 几何参数模型 R²≈0.88 | **平直**晶格 |
| Li *et al.*, *ACS Nano* 20, 719–730 (2025), [10.1021/acsnano.5c15161](https://doi.org/10.1021/acsnano.5c15161) | 2025 | AIMD+ML 高通量，**平直** 2D | 无曲率输入 |
| Zarghami & Pulicharla, *RSC Adv.* 12, 3883 (2022), [10.1039/D1RA07587K](https://doi.org/10.1039/D1RA07587K) | 2022 | B/N **掺杂纳米片** DFT 势垒与同位素 | 分子片/平面模型；**无**机械褶皱或逐环曲率 |

## D. 易混淆、但不计为 A08「联合」

| 条目 | 原因 |
|------|------|
| Nature 2023 实验 **hBN** 褶皱电流 ↑ | hBN 固有 B/N 骨架 ≠ JPCC「环**邻位**取代」模型；配套 DFT 为石墨烯 ripple，非褶皱 hBN 逐环 |
| *Role of Curvature in Stabilizing Boron-Doped Nanocorrugated Graphene*, *ACS Appl. Mater. Interfaces* (2023) | **B 掺杂 + 纳米起伏** 稳定性与腐蚀；观测量不是穿膜质子势垒 |
| Nat Commun 2025 电化学氢化 + 褶皱 DFT | 表面吸附/氢化电流；不是穿膜 SECCM 通道；无邻位取代矩阵 |
| Kroes *et al.*, *Phys. Chem. Chem. Phys.* 19, 5813 (2017) | 摘要列出 **surface curvature** 等因素；早于窗口且未与 JPCC 邻位模型对接 |

## E. 检索动作（未穷尽）

公开数据库与页面：Crossref 题名检索、`Neighbor-Atom` / `corrugated graphene` / `BxCyNz` 组合、仓库内 `literature/` 卡片与 A04/A06 笔记交叉、ACS 出版页摘要。OpenAlex 宽词检索噪声较大，未单独采信。Semantic Scholar 一度 429，未作批量引用链展开。

组合式检索示例（无命中联合题名）：

- `neighbor proton transport corrugated graphene`  
- `boron substituted wrinkled graphene proton permeation`  
- `BxCyNz curvature proton`

## F. 对仓库主线的含义

- `problems/breakthrough-scan.md` 条目 5 仍成立：邻位与褶皱**同场并存**时如何叠加，**没有**现成论文可直接引用。  
- 同组 2026 两篇是第一性原理上最自然的拼接素材，但**不是** A08 意义上的联合发表；反演或模型比较应标明「曲率项 + 邻位项」为**假设性叠加**，并留 D64（neighbor-atoms 全文图表）与 A07（JPCL 势垒表是否公开）后续核验。  
- 不开新题目：不必再发一篇仅复述「褶皱增强质子」而不区分邻位 vs 曲率符号的工作（与 breakthrough-scan「不作为突破口」一致）。

## 引用简表

| 短名 | 参考 |
|------|------|
| Neighbor 2026 | *J. Phys. Chem. C* **130**, 5707–5712; 10.1021/acs.jpcc.6c01451 |
| Wang JPCL 2026 | *J. Phys. Chem. Lett.* **17** (43), 12265–12272; 10.1021/acs.jpclett.6c02778 |
| Wahab 2023 | *Nature* 620, 782–786; 10.1038/s41586-023-06247-6 |
| Bahamon 2026 | *APL Energy* 4, 016102 (2026); 仓库笔记 |
| Zarghami 2022 | *RSC Adv.* 12, 3883; 10.1039/D1RA07587K |