# C39：SECCM / AFM 力学反演 / 多模态反问题中的参数可辨识性

检索区间：**2020–2026**（方法为主；生物学应用仅在可辨识性为核心时提及）。全文未逐篇打开的条目只写检索摘要里能核对的内容。未在页面上核对到的 DOI 不补写。

**与本仓库主线的对应**：`problems/README.md` 要求反演报告 Jacobian 奇异值与后验是否变窄；势垒代理里 Φ = φ κ 时 **b 与 c φ 退化**见 `computations/audit/identifiability.py`。本笔记为文献支撑，不是计算结果。

---

## 1. 检索口径与结论摘要

| 子领域 | 2020–2026 文献态势 | 对 M0/M1/M2 多模态反演的启示 |
|--------|-------------------|------------------------------|
| SECCM/SECM 定量成像 | FEM + Levenberg–Marquardt 拟合电流图/伏安曲线已成套路；**速率常数–几何–针尖距**强耦合，形状若仅从电化学图反推则误差大 | SECCM 似然不能默认“像素越多越可辨识”；需独立几何（AFM/SEM）或成对氧化/还原测量减歧义 |
| 质子 SECCM + 2D 膜 | Nature 2023 等为**机制/相关**论文，共配准 AFM 与 SECCM，**未做联合参数反演或可辨识性分析** | 共登记是前提，不能直接推出 φ、κ、应变系数可分开 |
| AFM 力学反演 | 薄膜模量–厚度退化、底效应；**Fisher 信息 / D-最优**用于力曲线实验设计（2022）；多谐 AFM 参数维度过高时不辨识 | “AFM-only 高度图”在鼓膜/褶皱文献里常被明确排除或需力谱/模态补充 |
| 2D 膜 FvK 反问题 | 鼓膜应力场：模态形状反演（2024）；可微模态/FvK（2025）强调**局部极小与多初值**；工程膜：伴随法识别预应力（2025） | 预应力 + 弯曲刚度 + 几何从单一静力形貌往往欠定；第二模态（共振、压痕、电流）有文献先例但少与 SECCM 合体 |
| 多模态贝叶斯 | 2024–2026 散射/复合材料/多物理场增强贝叶斯强调**信息增益**与共享/局域参数分解 | 与“共享几何 + 分模态观测算子”的 M0–M2 架构同型；质子 SECCM 贝叶斯反演仍属缺口 |

---

## 2. SECCM / SECM：电化学反问题与可辨识性

### 2.1 前向模型与快速反演

- **Anderson & Edwards, Anal. Chem. 95, 8258–8266 (2023)**  
  - 题名：Evaluating Analytical Expressions for Scanning Electrochemical Cell Microscopy (SECCM)  
  - URL：https://doi.org/10.1021/acs.analchem.3c00216  
  - 要点：一维球坐标近似给出稳态/瞬态、扩散控制及迁移下的电流与浓度解析式，与全几何数值解一致；用于**预期电流**与**电子转移速率常数**提取，降低每次实验重复建 FEM 的成本。  
  - 可辨识性：解析式隐含几何简化；将 **k₀、扩散系数、针尖半角/半径** 从单次 LSV 同时唯一确定需要额外约束（文中 2026 离子液体工作即要求电镜测半径等，见下）。

- **Edwards 组，Anal. Chem. (2026 在线)**  
  - 题名：Quantitative Electroanalysis in Ionic Liquids Using Scanning Electrochemical Cell Microscopy  
  - URL：https://doi.org/10.1021/acs.analchem.5c03671  
  - 要点：用上述解析式 + 统计多针尖直径，拟合 **D** 与 **k₀**；说明**可辨识参数集**依赖独立测定的针尖几何，而非仅从电流反推。

- **JPCL 15, 7371 (2024)**  
  - 题名：Modeling Scanning Electrochemical Cell Microscopy (SECCM) in Twisted Bilayer Graphene  
  - URL：https://pubs.acs.org/jpclcd/article/15/29/7371/359734/Modeling-Scanning-Electrochemical-Cell-Microscopy  
  - 要点：3D 纳米管 PNP + Marcus–Hush–Chidsey，讨论 **orifice 半径与扭转角** 对域分辨电流的极限；属于**灵敏度/分辨率**分析，不是全场参数反演，但展示 **外在几何旋钮** 如何改变可观测性。

### 2.2 图像/伏安拟合与参数退化

- **Fitting kinetics from SECM images of finite circular features, Anal. Chem. (2022)**  
  - DOI：https://doi.org/10.1021/acs.analchem.2c02681  
  - 方法：COMSOL FEM + L–M，从 SECM 图像拟合 **圆斑半径 r、log k、针尖–基底距离 z**。  
  - 可辨识性（原文明确）：代价函数存在 **local minima**；不同初值可导致 r、k 系统偏差（表 1：dark blue 情形 r 低估 4.9%、k 高估 47.6%）。采样过粗可能**人为制造**局部极小。适用条件：圆斑、z ≤ 电极半径、r ≥ 0.9a 等。  
  - 对本仓库：与“同一张图像素堆砌不能解除退化”同型——电化学像素多 ≠ 参数唯一。

- **General method for fitting kinetics from SECM images of reactive sites on flat surfaces, Anal. Chem. 96, 10877–10885 (2024)**  
  - URL：https://pmc.ncbi.nlm.nih.gov/articles/PMC11238733/  
  - 要点：任意形状反应位点；**若形状仅从 SECM 图阈值/反卷积估计**，表面速率常数中位相对误差 **>50%**；用光学/SEM 等给出真实形状时误差 **<10%**。  
  - 可辨识性结论：**几何–动力学强耦合**；第二模态必须是**独立成像**而非从电流反演形状。

- **Automated fitting of Butler–Volmer parameters from SECM images (ECS 摘要, 2025)**  
  - URL：https://doi.org/10.1149/ma2025-01502505mtgabs  
  - 要点：用**氧化与还原成对 SECM 图像**联合非线性最小二乘拟合 **k₀ 与 η**，针对多介质混合时单幅图歧义——直接对应“成对观测解开耦合”的设计。

- **Nanoscale visualization of electrochemical activity at ITO electrodes, Anal. Chem. 94, 4729 (2022)**  
  - URL：https://doi.org/10.1021/acs.analchem.1c05168（Warwick 全文：https://wrap.warwick.ac.uk/id/eprint/190208/）  
  - 方法：轴对称 FEM 建立 **E₁/₂、ΔE → (k₀, α)** 工作面，像素级映射。  
  - 可辨识性（原文）：**k₀ ≥ 1 cm/s 与完全可逆不可区分**；**α 的准确测定不适合**此类伏安分析；log k₀ 与 α 存在趋势耦合（小 k₀ 倾向大 α）。  
  - 对本仓库：伏安特征数少于动力学参数时，宜报告 **可行集/后验带宽**，而非单点 MLE。

- **Quantitative interpretation of PDP curves at high scan rates in SECCM, Anal. Chem. (2024)**  
  - DOI：https://doi.org/10.1021/acs.analchem.4c01476  
  - 要点：高扫速极化曲线需 **high-field 模型** 数值拟合，而非 Tafel 外推——说明**观测协议**决定哪些动力学参数进入可辨识子空间。

### 2.3 AFM–SECM 联合与 SECCM 形貌通道

- **Numerical correction of in situ AFM-SECM measurements, Anal. Chem. (2021)**  
  - DOI：https://doi.org/10.1021/acs.analchem.1c00770  
  - 要点：2D COMSOL 拟合逼近曲线中的 **绝缘层厚度、RG、k₀、针尖长宽比**；加权残差最小二乘。属于**双模态（力学位置 + 电化学电流）**校准，但不是 2D 膜本构反演。

- **Topography mapping with SECCM, Anal. Chem. 94, 5248 (2022)**  
  - DOI：https://doi.org/10.1021/acs.analchem.1c04692  
  - 要点：跳变模式 SECCM 同步形貌与 HER 活性；形貌分辨率受弯月面尺寸限制（文中 ~65 nm 线宽）。**结构–活性相关**方法学，无膜力学参数反演。

- **Xu, PhD thesis, Warwick (2024)**  
  - URL：https://wrap.warwick.ac.uk/id/eprint/188519/  
  - 要点：讨论 SECCM 与 EC-AFM 在**共地形/共电化学**上的互补；SECCM 足迹与针尖口径不必相等（与 C51 设备级 metrology 相关）。

### 2.4 质子输运 SECCM（仅方法相关句）

- **Wahab et al., Nature 620, 782–786 (2023)** — 仓库已有 `literature/nature-2023-wahab.md`。  
  - 方法：AFM 与 SECCM **空间相关**；机制与 DFT 势垒代理属于材料科学叙事。  
  - 可辨识性：**未**联合拟合连续介质 **(ε, κ, φ)** 或报告 Fisher/Jacobian；不能当作 M2 已辨识 flexoelectric 的依据。

- **Byrne et al., ACS Nano 16, 5233 (2022)** — 质子泵 SECCM + 等效电路纳米孔径估计。缺陷位点统计，不是褶皱连续介质反演。

---

## 3. AFM 力学反演：薄膜、粘弹性与实验设计

### 3.1 厚度–模量退化与底效应

- **Bimodal AFM bottom-effect correction, ACS Nano (2021)**  
  - DOI：https://doi.org/10.1021/acsnano.1c09178  
  - 要点：1–15 nm 薄膜 **杨氏模量** 可因刚性基底严重高估；校正后宽模量范围可映射。说明 **AFM 幅频观测对“等效模量”非单值**。

- **Passaris et al., arXiv:2002.09302 (2021, AtomicJ)** — 任意厚度层 AFM 力–距离曲线近似公式。方法工具，用于减少 **模量–厚度** 反演的系统偏差。

### 3.2 先验可辨识性与 I-index（薄膜压痕，可迁移到膜反演设计）

- **Simultaneous extraction of elastic-plastic properties of thin film and substrate from identifiability-based design of nanoindentation, J. Mech. Phys. Solids 157, 104860 (2022)**  
  - DOI：https://doi.org/10.1016/j.jmps.2022.104860  
  - 要点：**先验 I-index** 设计压痕深度与针尖形状；FEMU 识别薄膜 **E, σ_y, H_p** 与基底 **σ_ys**。强调 **a posteriori I-index 不能证明全局唯一**，但多初值收敛一致时可论证唯一性。  
  - 对本仓库：与 `problems/README.md` 中 Jacobian/后验变窄报告一致的方法论模板。

### 3.3 Fisher 信息与多模态 AFM（C39 队列项直接先例）

- **Optimizing viscoelastic characterization with AFM force–distance experiments, arXiv:2210.00617 (2022)**  
  - URL：https://arxiv.org/abs/2210.00617  
  - 要点：对 **极大似然** 使用 **Observed Fisher 信息矩阵** 与 **D-最优（det J）** 比较时域 vs 频域力曲线，量化不同实验协议对黏弹性参数的信息量；平坦似然面 ⇒ 数据对参数无信息。  
  - 对本仓库：最接近“AFM-only vs AFM+力曲线(压痕类) vs 频域”**三模态 Fisher 设计**的同行先例；对象为黏弹性块体/薄膜接触，不是 suspended 2D 褶皱膜，但指标可照搬。

- **Sensitivity of viscoelastic characterization in multi-harmonic AFM, Soft Matter 18, 8748 (2022)**  
  - URL：https://pubs.rsc.org/sm/article/18/46/8748  
  - 要点：多谐/多可观测量优化时 **梯度消失、非凸**；剔除表面依赖后可降低歧义。警示 **盲目增加 AFM 模态** 不保证可辨识。

- **Bimodal AFM inverse for adhesion + SLS viscoelasticity, Nanoscale (2021)**  
  - DOI：https://doi.org/10.1039/d1nr03437e  
  - 双模态（两本征模）反演材料图——**多可观测量 → 多参数** 的像素级反演范例，非 2D 晶体膜。

### 3.2 2D 材料 AFM 力学（非反演可辨识性中心则简记）

- **MoNI/ÅI modulated nanoindentation on 2D materials, Small Methods (2023)**  
  - DOI：https://doi.org/10.1002/smtd.202301043  
  - 要点：Å 级调制压痕削弱基底贡献——属于 **第二模态（动态压痕）** 改善参数解释，未给出渔量矩阵分析。

---

## 4. 二维膜 / FvK：静力形貌 vs 模态 vs 可微反演

### 4.1 仅形貌或仅 AFM 的局限

- **npj 2D Mater. Appl. (2024)** — Quantifying stress distribution in ultra-large graphene drums through mode shape imaging  
  - URL：https://www.nature.com/articles/s41699-024-00485-6  
  - 方法：**激光多普勒振型** + FvK 板反演 **非均匀预应力**；非 SECCM。  
  - 可辨识性（原文）：反演假设 **抛物线横向位移**；**显著褶皱鼓**不适用；均匀预张力假设可高估平均应力 **>47%**。  
  - 对本仓库：支持“单张 AFM 高度图不能单独定预应力”；**共振模态** 是解开应力场的第二模态先例（与 C47 相关）。

- **Modeling graphene–polymer MEMS membranes with FvK, ACS Appl. Mater. Interfaces 15, 9853 (2023)**  
  - URL：https://doi.org/10.1021/acsami.2c21096  
  - 要点：FvK 拟合 AFM 鼓包剖面；参数来自层合规则 + 控制压强，**非**从单一 AFM 图反演全部本构。

### 4.2 2025–2026 可微 / 伴随反演（膜结构）

- **Fast differentiable modal simulation of nonlinear strings, membranes, and plates, arXiv:2505.05940 (2025)**  
  - URL：https://arxiv.org/abs/2505.05940  
  - 要点：JAX 可微 **von Kármán 板**；BPTT 反演 **D、耦合张量** 等，**损失景观多局部极小**，需多随机初值 + 频谱损失加权。  
  - 对本仓库：可微 FvK 前向一旦接入，应预期 **identifiability ≠ 可优化**。

- **Adjoint-based stress identification in membrane structures, membranes (2025)**  
  - URL：https://doi.org/10.23967/membranes.2025.015  
  - 要点：正交各向异性 **E、ν、G、双轴预应力** 从位移传感器伴随反演；数值例相对误差 <3%。传感器布局 = 观测几何设计。

---

## 5. 多模态贝叶斯与“信息增益”框架（非 SECCM 专属）

- **Multi-physics-enhanced Bayesian inverse analysis, arXiv:2510.11095 (2025)**  
  - 要点：即使前向是单物理场，**附加物理场数据** 可量化 **先验→后验信息增益**；弱耦合场仍有增益。与 M0/M1/M2 **增加 Raman/KPFM/共振** 的设计逻辑一致。

- **Probabilistic identification via multimodal fusion (strain field + stress–strain), Compos. Sci. Technol. (2026)**  
  - URL：https://www.sciencedirect.com/science/article/abs/pii/S1359835X26003970  
  - 要点：联合似然 + MCMC；**共享参数 + 模态特有参数**；代理加速贝叶斯。架构上接近目标 **AFM 几何 + SECCM 电流** 联合后验，但领域为 CMC。

- **Compositional flow matching for multimodal X-ray/neutron reflectometry, arXiv:2610.29362 (2026)**  
  - 要点：**共享厚度/粗糙度、探针特有 SLD** 的异构后验组合；说明多模态深度学习方法如何处理 **非唯一性**（模块化 late fusion）。

- **Gaussian mixture Kalman inversion (Fisher–Rao flows), 2024** — 大规模反问题 **多模态后验** 采样；无 SECCM。

- **Observation geometry for Hamiltonian inference (multimodal neutron), 2026** — **观测几何** 显式量化微观相互作用可辨识性 + 自适应实验设计。方法论可借用，物理不同。

---

## 6. 电化学一般结构可辨识性（类比，非 SECCM 专用）

下列文献不在 2020–2026，但常被引作 **先验结构可辨识性** 规范；列入以备方法 DESIGN，不当作质子 SECCM 已解决问题：

- Li-ion ECM 结构可辨识性（Energy 2017 等）：电路拓扑不辨识则参数估计无意义。  
- Couto et al., 2022 — 阻抗下电解质动力学子集可辨识、对称电池局限。  
- PyBaMM-EIS / 全秩 Jacobian（2025 IOP）：频率域参数化依赖 **运行点处 Jacobian 满秩**。

对本仓库的类比：**M2 势垒列空间** 在缺少独立 Φ 观测时秩亏，与 ECM 不可辨识同型，而非数值优化能单独修复。

---

## 7. 文献缺口（相对本仓库 M0–M2）

1. **质子 SECCM 电流 + 共配准 AFM 高度/应变/曲率** 的联合反演或贝叶斯后验（2020–2026 未检到；Nature 2023 为相关成像 + DFT 解释）。  
2. **flexovoltage/open-circuit φ** 与 **曲率 κ** 在屏蔽电解质中进入 SECCM 似然的可辨识性分析（Springolo 未屏蔽系数与实验电解质脱节，见 `literature/prl-2021-springolo-flexovoltage.md`）。  
3. **设备级留出**（非像素随机划分）的 SECCM 模型比较先例（队列 C51/C52）。  
4. **identifiability-aware** 作为关键词的系统综述在 SECCM 领域仍缺位（队列 C55）。  
5. 将 **Fisher / I-index / 结构可辨识性** 从电池 EIS、纳米压痕、黏弹性 AFM **移植到 2D 褶皱膜 + SECCM** 的计算工作仍待本仓库 `computations/` 实现。

---

## 8. 建议阅读的优先次序（方法实施）

1. SECM/SECCM 图像拟合与几何耦合：Anal. Chem. **2022** `2c02681`、**2024** PMC11238733、**2023** `3c00216`。  
2. 动力学参数退化：Anal. Chem. **2022** ITO 像素 k₀–α 工作面。  
3. AFM 信息论实验设计：arXiv **2210.00617**。  
4. 膜应力第二模态：npj **2024** 鼓膜振型反演。  
5. 多模态贝叶斯信息增益：arXiv **2510.11095**。

---

## 9. 检索记录

- 工具：WebSearch（parallel-cli 未安装）。  
- 日期：2026-12-21。  
- 未打开全文 PDF 的条目仅依据摘要、PMC 开放段落或仓库已有笔记交叉核对。