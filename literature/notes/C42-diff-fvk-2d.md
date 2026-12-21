# C42：可微 FvK / 板 / 膜反问题（二维材料与超薄膜，2024–2026）

检索日期：2026-12-21。对应队列任务 **C42**（`problems/agent-queue-100.md`）：在 2025–2026 文献中寻找 **自动微分/伴随/梯度反传** 与 **Föppl–von Kármán（FvK）或板–膜连续体** 相结合的 **二维材料或超薄膜** 反问题实例。

## 检索范围与排除

- **纳入**：FvK、von Kármán 板/膜、超薄膜鼓膜/鼓面、膨胀鼓包（bulge）、悬空单层/少层二维晶体；正问题或反问题；arXiv 以页面标注提交/版本日期为准，期刊以正式出版或在线发表日期为准。
- **排除为主**：三维块体 **有限应变超弹性** 的可微反演（仅在与板/膜单元或对比相关时简要列出）；纯 Helfrich/脂质膜几何模型（无面内 FvK 拉伸–弯曲耦合）；未打开全文时只转述摘要或检索摘要中的表述。

本次为关键词与引文链检索，**未穷尽** 全部期刊与会议。下文「未找到」表示本次检索未见，不表示文献中不存在。

## 针对 C42 的简要结论

| 要素 | 2025–2026 情况 |
|------|----------------|
| **二维材料器件 + FvK 反问题** | 有：**石墨烯鼓膜**非均匀预应力场（2024 正式发表；arXiv 2023），**迭代**而非 AD |
| **可微 FvK / 板 / 膜反问题** | 有：**JAX 模态 von Kármán 板**（2025）、**JAX 可微模态板参数估计**（2026 会议稿） |
| **二维材料 + 修改 FvK + 梯度类反演** | 有：**二维晶体 bulge 的 PINN + 修改 FvK**（2026 期刊）；摘要写明为逆分析打基础，全文未逐条核对是否已做材料参数反演实验 |
| **三者同时（可微 + FvK + 二维膜实验反演）** | **本次未找到** 已发表全文明确宣称的完整实例 |

对仓库主线（多模态反演 M0/M1/M2、预应力可辨识性）最直接的外部锚点是 **npj 2024 石墨烯鼓**：用 **多个模态形貌 + 本征频率** 反演 **空间变化的 σ<sub>rr</sub>, σ<sub>θθ</sub>**，并说明 **均匀预张力假设可高估 47% 以上**——与规则「单张 AFM 不能单独确定预应力」一致。可微框架多来自 **声学/结构声** 或 **宏观板**，需自行改边界条件与 **Et、κ、预应力** 量纲才能接到二维膜 NEMS。

---

## A. 二维材料 / 超薄膜 + FvK（或板–膜模型）反问题

### A1. 石墨烯鼓：模态成像反演非均匀应力（核心）

- **题名**：Quantifying stress distribution in ultra-large graphene drums through mode shape imaging  
- **出处**：npj 2D Materials and Applications **8**, 45（2024-07-15）  
- **链接**：[Nature 全文](https://www.nature.com/articles/s41699-024-00485-6) · [arXiv:2311.00443](https://arxiv.org/abs/2311.00443) · [DOI](https://doi.org/10.1038/s41699-024-00485-6)  
- **方法要点（摘要与 arXiv 正文）**：LDV 测量共振频率与模态形貌；在圆板几何下采用 **FvK 板模型**；用 **迭代程序** 求解 **反问题** 得到鼓内应力分布；直径至约 1000 μm。  
- **与可微的关系**：优化/反演表述为 **固定点式迭代**（模态匹配、必要时后屈曲修正），**不是** JAX/PyTorch 穿过非线性平衡方程的 AD。  
- **局限（作者自述）**：显著褶皱、偏离轴对称抛物线静挠度的器件不适用；仅四台「褶皱可忽略」鼓做了完整反演与模态重建验证。  
- **仓库关联**：C36（褶皱鼓是否适用）、C39（共振模态相对 AFM-only 的信息增量）。

### A2. 剪切褶皱：从波长–应变标度反推弯曲刚度 κ（非全场应力）

- **题名**：Tuning instability in suspended monolayer 2D materials  
- **出处**：Nature Communications（2024-05-13）  
- **链接**：[全文](https://www.nature.com/articles/s41467-024-48345-7)  
- **方法要点**：悬空单层石墨烯 / MoS₂ 等；原位剪切；用 **膜–板失稳标度** 将 **可测波长 λ、剪切应变 γ** 与 **弯曲刚度 D（κ）**、预应变联系（文中给出 σ<sub>ω</sub><sup>cr</sup> ∝ π²D/(λ²t) + …）。  
- **与反演的关系**：属于 **少量全局参数**（κ、预张力水平）与实验曲线拟合，**不是** FvK 意义下的空间应力场反演；**不可微**表述为主。  
- **仓库关联**：C37（λ–κ 可辨识性先例，但无梯度反传实现）。

### A3. MoS₂ 鼓：模态空间成像 + 膜标度求平均张力

- **题名**：Electromechanical mode imaging of MoS2 drum resonators  
- **出处**：Materials Research Express（2025-07-01）  
- **链接**：[DOI 全文](https://doi.org/10.1088/2053-1591/adec40)  
- **要点（摘要）**：射频扫描 **光学响应** 映射模态；模态频率–模数曲线显示 **膜行为**；用膜公式得到 **平均张力 T ≈ 0.342 GPa**（取 MoS₂ 密度）。**非** FvK 全场反演。  

### A4. 探针–悬空膜共振：预应力与面外剪切模量

- **题名**：Probe–suspended membrane resonance model for obtaining out-of-plane shear modulus and prestress in graphene  
- **出处**：Applied Physics Letters（页面标注 2026-08-03）  
- **链接**：[DOI](https://doi.org/10.1063/5.0338752)  
- **要点（摘要）**：探针–膜接触共振；数值拟合得到 **立方负荷–挠度关系** 与 **频率方程**；多层石墨烯 **G<sub>out</sub> ≈ 4.16 GPa** 与 **随厚度变化的预应力**。**连续体膜模型**，非 FvK 空间应力反演。  

### A5. 超薄膜博士学位论文（Delft 线）

- **题名**：Nonlinear Mechanics of Suspended Ultra-thin Membranes  
- **出处**：TU Delft，2025-04-17  
- **链接**：[DOI](https://doi.org/10.4233/uuid:339d56a5-1d83-474d-b591-641391f366fb)  
- **备注**：延伸鼓膜非线性力学与 npj 应力不均匀性讨论；**未逐页核对** 是否实现可微反演。  

### A6. 二维晶体 bulge：修改 FvK + PINN（正问题为主，逆分析展望）

- **题名**：Physics-informed neural networks for bulge test modeling of general anisotropic two-dimensional crystalline materials with decoupled elasticity  
- **出处**：Extreme Mechanics Letters **83**, 102457（2026；SSRN 2025-10-22）  
- **链接**：[DOI](https://doi.org/10.1016/j.eml.2026.102457) · [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5641157) · [代码](https://github.com/YanChen32/PINNs_bulge_tests)  
- **要点（摘要）**：**修改 Föppl–von Kármán** + 能量损失；各向异性二维晶体（石墨烯、黑磷、Mn₂S₂ 等）鼓包几何；摘要末句写明为 **inverse analysis** 奠基。训练 PINN 时对网络参数使用反向传播，**不等于** 对 FvK 材料张量做端到端 AD 有限元，但属于 **可梯度调参的 FvK 二维材料** 最近工作。  
- **仓库关联**：bulge + 分体面内/面外刚度与仓库 **Et、κ** 分解一致；是否与 SECCM 联立未见。

---

## B. 可微 FvK / 板 / 膜反问题（对象多为宏观板、膜或软传感器）

### B1. JAX 模态：von Kármán 板 + Berger 膜 + 弦

- **题名**：Fast Differentiable Modal Simulation of Non-linear Strings, Membranes, and Plates  
- **出处**：arXiv:2505.05940（2025-05-09，v2 2025-05-26）  
- **链接**：[摘要页](https://arxiv.org/abs/2505.05940) · [HTML](https://arxiv.org/html/2505.05940v1) · [jaxdiffmodal](https://github.com/rodrigodzf/jaxdiffmodal)  
- **要点（摘要）**：JAX GPU 模态框架；**von Kármán 非线性板**、张力调制膜（Berger）；**梯度反传** 恢复张力、刚度、几何；von Kármán **耦合张量 H** 亦可优化。实验验证含 **RealImpact 锤击厚板**（非二维材料）。  
- **对二维膜的迁移**：模态标度与鼓膜 NEMS 同族，但默认 **各向同性板参数化**；接到石墨烯需换 **Et、κ** 与边界夹持。

### B2. DAFx 2026：可微模态板冲激响应参数估计

- **题名**：Transformer-Based Plate Parameter Estimation with Differentiable and Particle-Swarm Refinement  
- **出处**：arXiv:2610.28100（2026-10-20）；DAFx-26 论文集  
- **链接**：[arXiv](https://arxiv.org/abs/2610.28100) · [挑战稿 PDF（另一队伍）](https://dafx.de/paper-archive/2026/papers/DAFx26_challenge_77.pdf)  
- **要点**：**JAX 可微模态板合成** + 波形 L1 / 多尺度谱损失；六个 **等效板参数**（含面密度等）。合成数据上 refinement 误差降三个数量级。**合成板混响**，非晶体膜。

### B3. von Kármán 膜：PINN 反源 + 体系参数识别

- **题名**：Neural Inverse Source Problems  
- **出处**：arXiv:2411.01665（2024-11-03）  
- **链接**：[arXiv](https://arxiv.org/abs/2411.01665)  
- **要点**：软气泡 **膜传感器**； governing 方程为 **Von Kármán 大挠度板–膜**（四阶双调和 + 面内平衡）；PINN 同时识别 **接触压力分布（源项）** 与状态；附录含 **膜参数**（厚度 0.45 mm 量级）识别讨论。对象 **不是** 二维材料，但是 **FvK + 逆问题 + 可自动微分训练** 的接近范例。

### B4. 工程膜结构：伴随法识别刚度张量与预应力

- **题名**：Adjoint-based Stress Identification via Material Tensor Reconstruction in Membrane Structures using Displacement or Strain Measurements  
- **出处**：Proceedings of Structural Membranes 2025（页面 ID `membranes.2025.015`）  
- **链接**：[全文入口](https://doi.org/10.23967/membranes.2025.015) · [会议条目](https://structuralmembranes2025.cimne.com/event/contribution/6ae4ccea-f2a5-11ef-b602-000c29ddfc0c)  
- **要点（摘要）**：**伴随梯度** 识别正交各向异性 **E、ν、G** 与 **初始预应力**；相对误差 <3%（数值例）。**张拉结构膜**，非原子薄二维晶体。

### B5. 膜 / 板逆有限元（解析全局刚度，非 AD）

- **题名**：A Combined Approach of Experimental Testing and Inverse FE Modelling for Determining Homogenized Elastic Properties of Membranes and Plates  
- **出处**：Engineering Proceedings（2025-02-23）  
- **链接**：[DOI](https://doi.org/10.3390/engproc2025085027)  
- **要点**：膜或 **板有限元** + 解析全局刚度；力–位移实验解 **非线性方程组** 求各向异性弹性矩阵。**无 FvK 非线性**，**无 AD**。

### B6. 二维 **线性** 弹性逆问题（DEM，非 FvK）

- **题名**：Energy-based methods for solving forward and inverse linear elasticity problems in 2D structures  
- **出处**：Computers & Structures **316**, 107899（2025）  
- **链接**：[DOI](https://doi.org/10.1016/j.compstruc.2025.107899)  
- **要点（摘要）**：t-DEM / EMM 做 **平面应力线弹性** 正逆问题（含带孔板）。与 **FvK 几何非线性膜** 不同层级；可作为 **PINN/DEM 逆问题** 方法对照，不能替代 FvK。

---

## C. FvK 理论、正问题与数值（2024–2026，二维材料相关）

| 题名 | 链接 | 备注 |
|------|------|------|
| Modified Föppl-von Karman plate theory of graphene incorporating next-nearest-neighbor atom interactions | [DOI](https://doi.org/10.1016/j.physb.2025.417233) | 石墨烯 **四独立刚度** 的连续能密度；**正问题** 理论 |
| On the Föppl-von Kármán theory for elastic prestrained films with varying thickness | [arXiv:2411.02777](https://arxiv.org/abs/2411.02777) | Γ 极限 **变厚度预应变膜**；平衡方程，非反演 |
| Kinematically incompatible Föppl-von Kármán plates: analysis and numerics | [arXiv:2501.15959](https://arxiv.org/abs/2501.15959) | **楔位错 / 石墨烯** 提及；存在性与数值 |
| Numerical simulation of a fine-tunable Föppl-von Kármán model for foldable and bilayer plates | [arXiv:2502.17185](https://arxiv.org/abs/2502.17185) | P1 + DKT **FvK 双层板** 梯度流极小化 |
| Curvature Potential Formulation for Thin Elastic Sheets | [arXiv:2512.03270](https://arxiv.org/abs/2512.03270) · [PRL 2026](https://doi.org/10.1103/kmfj-zd9v) | 摘要写明 **graphene** 到生物膜；推广 FvK 几何；**有限元验证**，非逆问题 |
| A variationally consistent membrane wrinkling model based on tension-compression decomposition | [arXiv:2403.13746](https://arxiv.org/abs/2403.13746) | FvK 型褶皱膜；**正问题** |

---

## D. 可微壳 / 膜工具（非 FvK 或尺度宏观，仅供方法对照）

| 题名 | 链接 | 与 C42 关系 |
|------|------|-------------|
| JAX-SSO: Differentiable FEA … | [arXiv:2407.20026](https://arxiv.org/abs/2407.20026) | **MITC-4 壳** 形状/厚度优化；建筑尺度，非 von Kármán 二维膜 |
| JAX-FEM | [arXiv:2212.00964](https://arxiv.org/abs/2212.00964) | 含 **薄板超弹性拓扑优化**；块体本构，非 FvK 反演 |
| triangulax | [arXiv:2610.02566](https://arxiv.org/abs/2610.02566) | 三角网格 **Helfrich / 膜弯曲** + JAX 反演；**无 FvK 面内拉伸律** |
| Implicit differentiation … finite-element-based differentiable physics | [arXiv HTML 2505.12646](https://arxiv.org/html/2505.12646) | 隐式微分 **逆问题** 基准；未专门针对二维晶体膜 |

---

## E. 文献缺口（本次检索）

1. **published 2025–2026**：**端到端 AD** 穿过 **FvK 平衡** + **悬空二维材料实验**（多模态或 bulge）联合识别 **σ(x)、Et、κ** 的论文——**未见**。  
2. **SECCM + FvK 联合拟合**（队列 E84）——**未见**。  
3. **褶皱石墨烯** 上复用 npj 2024 **抛物线静挠度假设** 的误差分析——**未见** 专门 Follow-up；适用边界见 `literature/notes/C36-sarafraz-wrinkle-inverse.md`（C36 done）。  
4. 将 **jaxdiffmodal** 或 **EML 2026 PINN-FvK** 直接用于 **本仓库 Wahab 类形貌** 的验证文献——**未见**。

---

## F. 对本仓库的实现提示（非文献结论）

- **优先对齐的实验反演范式**：npj 2024 的 **多模态 + FvK + 非均匀预应力**；均匀 σ₀ 与反演均值的 **系统偏差** 应在 M1/M2 比较中显式报告。  
- **可微实现路径**：短期可嫁接 **B1（模态 JAX）** 或 **B6/PINN-FvK（A6）** 做合成数据梯度检查；长期需 **分岔/褶皱** 时不能沿用 npj 抛物线假设。  
- **不要混入**：块体 **hyperelastic NIM / JAX-FEM 3D** 逆问题作为二维膜默认判据（与 `.cursor/rules` 一致）。

---

## 参考文献速查（按链接）

1. https://www.nature.com/articles/s41699-024-00485-6  
2. https://arxiv.org/abs/2505.05940  
3. https://doi.org/10.1016/j.eml.2026.102457  
4. https://arxiv.org/abs/2610.28100  
5. https://arxiv.org/abs/2411.01665  
6. https://doi.org/10.23967/membranes.2025.015  
7. https://www.nature.com/articles/s41467-024-48345-7  
8. https://doi.org/10.1088/2053-1591/adec40  
9. https://doi.org/10.1016/j.physb.2025.417233  
10. https://arxiv.org/abs/2411.02777  
11. https://doi.org/10.1016/j.compstruc.2025.107899  