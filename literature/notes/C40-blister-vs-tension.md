# C40：张力主导褶皱 vs 脱层 blister——AFM 形貌判别文献及与 Wahab 2023 hBN 叙事的关系

检索日期：2026-12-21。对应队列 **C40**（`problems/agent-queue-100.md`）。关键词：`wrinkle`、`blister`、`nanobubble`、`buckle delamination`、`tension`、`AFM topography/adhesion`，二维石墨烯 / hBN / 悬挂膜。来源为可核对题名的公开页面与摘要；未打开全文的条目只写摘要级表述。

**与本仓库主线的对应**：力学反演须区分几何机制（面内预压/松弛褶皱 vs 界面脱层鼓包），不能把 Hencky 泡应变标度硬套到线性脊状起伏；Wahab 数据上的 SECCM–AFM 相关默认「褶皱 + 孔缘张应变」，本笔记梳理误判风险与文献判别量。

---

## 1. 结论摘要

| 问题 | 文献态势 | 对 Wahab / hBN 的含义 |
|------|----------|------------------------|
| AFM 能否单凭高度图区分褶皱与 blister？ | **部分可以**：周期正弦脊（wrinkle）vs 轴对称鼓帽（Hencky/球形帽 blister）vs **孤立**正弦峰+两侧凹陷（buckle **delamination**）三类剖面在多篇 2D/薄膜 AFM 工作中已有明确判据 | Wahab 报道的是 **数 nm 高、数十 nm 宽** 的 **线状脊**（h/L ≈ 0.06–0.18），与典型 **μm 级圆斑 nanobubble**（h/a ~0.05）不同量级与对称性 |
| 「张力主导」指什么？ | 对 **衬底支撑** 膜：面内拉伸可经 Poisson 横向失稳出脊（Nanoscale 2017）；对 **悬挂** 膜：孔缘/侧壁锚固产生张应变，Nafion 湿化后侧向松弛可**增皱**（Wahab Methods 自述） | hBN 与 graphene 共用 **SiNₓ 孔悬挂 + 背侧 Nafion** 构型；作者将热点归因为 **累积应变 + 曲率**，不是 trapped-gas blister 力学 |
| blister 与质子 SECCM 是否已有对照？ | **未见** 系统把「气/液泡 FvK」与 Wahab 式质子电流图共拟合的论文（见 `literature/notes/E84-seccm-mechanics-joint.md`） | 若少数形貌实为 **邻孔皱褶 + 纳米空腔水**（Wahab Fig. 2e / Ext. Data Fig. 6），机制接近 **湿周质子通道**，与理想「张应变褶皱」不同 |
| 误判后果 | 把 delamination 峰当褶皱会 **错误选用** FvK 褶皱本构或均匀压应变叙事；把褶皱当 blister 会 **高估** 等效内压、误用 h/a⁴ 粘附标度 | 多模态反演 M0/M1/M2 应在共登记像素上附带 **几何类标签** 与可辨识性报告，而非单一 κ(x) |

---

## 2. AFM 形貌上的三类出平面特征（判别要点）

### 2.1 共形褶皱（wrinkle，膜仍贴附基底）

- **平面形态**：细长条带、可成行或成网；可周期正弦截面。
- **剖面**：全波形拟合得振幅 **A** 与波长 **λ**（wrinkle-based metrology，Small 2023；Adv. Mater. Interfaces 2015 MoS₂/PDMS）。
- **力学含义**：面内压缩超过临界应变，膜 **未脱粘**；能量用弯曲 + 膜内拉伸分担。
- **与悬挂孔膜**：悬挂 graphene 在 SiNₓ 窗上可见 **静态纳米皱**（Nature Commun. 图注级 AFM 截面，ncomms9789），尺度与 Wahab 所述一致。

### 2.2 脱层 buckle delamination（局部脱粘 + 单向正弦峰）

- **平面形态**：孤立亮条 / 暗线（光学）或 **单峰** 截面，两侧有小凹陷；**非** 周期重复（除非多条并行 delamination）。
- **剖面**：用 **单个** cos 型峰拟合高度 **δ** 与宽度 **λ**，再接 LEFM 或薄膜公式估 **粘附能 Γ**（Small 2023；MoS₂–PDMS，Adv. Mater. Interfaces 2015）。
- **与褶皱区别**：同一视场内 delamination **振幅常显著大于** 邻近褶皱；厚膜 / 弱界面更易 delamination 而非 wrinkle（聚合物膜综述，Soft Matter 2017 链路）。
- **2D 疲劳语境**：石墨烯–PDMS 循环载荷下，先 **共形皱**，卸载压缩增大后出现 **buckle delamination** 与折叠（Science Advances 类工作，Jiang 等）。

### 2.3 气泡 / blister（轴对称或近轴对称鼓包）

- **平面形态**：圆形或准圆形斑；多边形容器上可在顶点 **长出放射皱**（Extremes Mech. Lett. 2016）。
- **剖面**：
  - **受压膜 / 鼓包测试**：Hencky 型或球形帽；**h 与半径 a** 联立，**h/a 近似常数**（graphene–SiO₂ 自发 nanoblisters，PNAS 2018；腔体石墨烯 blister，Nano Lett./arXiv Dunn）。
  - **Trapped 流体**：液体泡 h/a 与 **γ（粘附）** 标度相关（Khestanova *et al.*, PRL 121, 266101 (2018)；Rostami 数值 FvK，APL 2020 / JCP 153, 024702 (2020)）。
- **时间维度**：气填泡数小时–天瘪掉；液体 nanoblisters 数月高度仅降 20–30%（PNAS 2018 摘要级）——**静态 AFM 单帧无法单独证气体 vs 液体**，需时效或受控泄压实验。

### 2.4 辅助通道（Wahab 已用、文献普遍推荐）

| 通道 | 能区分的对象 | 局限 |
|------|--------------|------|
| **PeakForce / 黏附力图** | Wahab 用 **adhesion force map** 勾画皱脊；低黏附常与起伏相关 | 悬挂膜上黏附语义与衬底支撑膜不同；未单独给出皱 vs 泡的定量阈值 |
| **Topography 高度剖面** | Ext. Data Fig. 4c,f,i 给出多条皱 **h、L** | AFM 针尖展宽使 **数 nm ripple** 的曲率欠分辨（仓库 `literature/nature-2023-wahab.md`） |
| **光学 + AFM 联用** | delamination 条在光学下高对比 | Wahab 器件尺度 ~2 μm 孔，多靠 AFM/SECCM |
| **Raman / TERS 应变** | nanobubble 上 **FvK 反算应变**（JCP 2020） | Wahab 未做空间 Raman 应变图 |

---

## 3. 张力 / 压缩主导的褶皱文献（与 blister 机制对照）

### 3.1 衬底支撑石墨烯：张力亦可起皱

- **Androulidakis *et al.*, Nanoscale 9, 18180–18188 (2017)**  
  - DOI：https://doi.org/10.1039/C7NR06441K  
  - 要点：简支石墨烯在 **单轴拉伸** 下 AFM 直接看到 **平行拉伸轴** 的周期皱；临界应变 **<1%**。说明「张力主导」在支撑膜上指 **Poisson 横向失稳**，不是只有压缩起皱。

### 3.2 支撑膜上皱与 blister 共存

- **M书写的共存相图类工作**, *Extremes Mech. Lett.* (2016)  
  - DOI：https://doi.org/10.1016/j.eml.2016.11.006  
  - 要点：气体 trapped blister 可从准球过渡到多边形，顶点 **放射皱**；压缩应变与 trapped 质量共同决定形貌。**皱与泡可同场出现**，单靠一条脊不能排除邻近 blister。

### 3.3 vdW 与起皱

- **Van der Waals interaction affects wrinkle formation in two-dimensional materials**（PMC，2021）  
  - URL：https://pmc.ncbi.nlm.nih.gov/articles/PMC8040643/  
  - 要点：动态 AFM 下径向皱与 **膜内压** 相关叙述（摘要级）；强调界面相互作用调制皱形态。

---

## 4. Wahab 2023 数据叙事：石墨烯与 hBN

仓库主笔记：`literature/nature-2023-wahab.md`。以下复述与 C40 相关的 **可核对** 表述。

### 4.1 器件与成像

- **几何**：机械剥离 **单层** graphene / hBN 悬浮于 **2 μm** SiNₓ 孔；背侧 Nafion，正面 SECCM（0.1 M HCl）。
- **AFM**：Bruker Dimension Icon，**PeakForce**；**黏附力 + 地形**；皱脊 **h ~ 数 nm，L ~ 数十 nm**，**h/L ≈ 0.06–0.18**（与 TEM ripple 文献同量级）。
- **全局应变**：膜心迹线约 **0.5%** 双轴张应变；孔缘与皱旁 **数 %**（Methods「AFM and scanning electron microscopy characterization」）。

### 4.2 皱的成因（作者机制，非 blister）

- 初始膜贴孔侧壁受拉，常 **无皱**；**Nafion 沉积 + 水** 使侧壁黏附消失（引 Nature 2016 液体黏附切换），膜 **松弛**，再加 **Nafion 多孔表面共形** → 皱与 ripple。
- 论点：皱 **不** 对应晶格穿孔（无 D 峰、He 不漏、电解质对照等）。

### 4.3 SECCM 与形貌相关

- **Graphene**：皱位置与 **高质子电流像素** 对齐（Fig. 2a–d；Ext. Data Fig. 4）。
- **hBN**（Fig. 2e,f；Ext. Data Fig. 6）：
  - **单层** 相对 **四层** 更粗糙、质子活动更高；四层 **平整区几乎不透**（与早期 hBN 层数依赖一致）。
  - 电流 **log-normal**；作者称 **~10 pA 肩** 对应 **无明显 AFM 皱** 的区（归因 **亚 AFM 分辨 nanoripples**），皱相关群体 **~50 pA** → **分布模态上约 5 倍**（经验比，**非**逐点通量定律）。
  - **特殊热点**：图外左上角高电流来自 **邻孔伸出的皱**，皱下 **hBN 与衬底间 nanocavity 可含水**——形态仍称 **wrinkle**，但 **输运路径含界面水**，介于理想 suspended 皱与平面 blister 之间。

### 4.4 与 blister 叙事的对照表（针对 Wahab 图像）

| 判据 | Wahab 主皱脊 | 典型 graphene–SiO₂ nanoblister（PNAS 2018） |
|------|----------------|-----------------------------------------------|
| 平面对称性 | 线状，可跨孔 | 圆斑，h/a ~0.05 |
| 尺度 | h 数 nm，L 数十 nm | 半径常 **数百 nm–μm** |
| 基底 | **孔上悬挂** + 背胶 Nafion | 整片贴 SiO₂ |
| 力学解释 | 松弛 + 共形 → **张应变集中** |  trapped 流体 **内压 + Γ** |
| 作者分类 | 全文称 **wrinkles**，非 blisters | — |

**检索结论**：Wahab 正文 **未** 用 blister / nanobubble 术语描述主图特征；将 hBN **5×** 叙事建立在 **皱 + 孔缘 + 隐式 ripple** 的 **应变–曲率** 上。若用 Rostami 式 nanobubble FvK 反演全场，**默认不成立**，除非逐像素重新分类。

---

## 5. 文献条目（力学 / AFM 判别，2020 窗口外经典仍列）

| 题名（简） | 出处 | DOI / URL | 与 C40 关系 |
|------------|------|-----------|-------------|
| Coexistence of wrinkles and blisters in supported graphene | *Extremes Mech. Lett.* (2016) | https://doi.org/10.1016/j.eml.2016.11.006 | 皱–泡相图；顶点皱 |
| Mechanics of spontaneously formed nanoblisters… | *PNAS* (2018) | https://doi.org/10.1073/pnas.1801551115 | AFM h、a；液体泡粘附标度 |
| Interface-Governed Deformation of Nanobubbles and Nanotents… | *Phys. Rev. Lett.* **121**, 266101 (2018) | https://doi.org/10.1103/PhysRevLett.121.266101 | 2D 泡/profile 普适律 |
| Facile and quantitative estimation of strain in nanobubbles… | *J. Chem. Phys.* **153**, 024702 (2020) | https://doi.org/10.1063/5.0014680 | AFM + FvK 应变张量；github.com/T1618/Nanobubble-Strain-Tensor-Calc |
| Rostami *et al.*, nanobubble strain from AFM | *Appl. Phys. Lett.* **117**, 021902 (2020) | https://doi.org/10.1063/5.0012817 | 同上链；E84 已引 |
| Wrinkling formation in simply-supported graphenes under tension and compression | *Nanoscale* **9**, 18180 (2017) | https://doi.org/10.1039/C7NR06441K | **张力** 侧向皱 AFM |
| Interface Adhesion… Measured by Buckle Delaminations | *Adv. Mater. Interfaces* (2015) | Wiley 2015 链路 | 皱 vs **delamination** 剖面拟合 |
| Defect Engineering of Graphene for Dynamic Reliability | *Small* (2023) | https://doi.org/10.1002/smll.202302145 | 皱周期波 vs 单峰 buckle |
| Proton transport through nanoscale corrugations… | *Nature* **620**, 782–786 (2023) | https://doi.org/10.1038/s41586-023-06247-6 | **基准数据叙事**；hBN Fig. 2 |
| Ultrastiff graphene（光学锻造大皱） | *npj 2D Mater. Appl.* (2021) | https://doi.org/10.1038/s41699-021-00232-1 | 悬挂膜 **delamination from rim** 的对比案例 |

---

## 6. 对本仓库多模态反演（M0 / M1 / M2）的建议

1. **几何分类器（先于本构）**：在共登记栅格上，用剖面形态（周期正弦 / 单峰 delamination / 轴对称鼓帽）打标签；**nanocavity 皱**（Wahab Ext. Data Fig. 6）单独一类。
2. **模型分工**：
   - 确认皱：**褶皱 FvK + 面内应变**（与 DFT 高斯 ripple 对齐时注意 **不能只靠弯曲**——Wahab Methods 引述同观点）。
   - 确认泡：Rostami/Khestanova **bubble FvK**；**不要**与 Springolo 直线 ΔV = φ κ 混用同一像素而不屏蔽讨论。
3. **hBN 5×**：保持为 **分布模态比**；平直区 10 pA 肩若含未分辨 ripple + 可能轻微泡，**不会**被单阈值 ΔV < 50 meV 判死机制（仓库规则）；应报告 **通量权重** 与几何类后验。
4. **可辨识性**：单张 AFM 高度图 **不能** 单独确定预应力 **或** 内压 **或** Γ（与 C39、C42 一致）；皱–泡混淆会 **加宽** 后验，应在 Jacobian / 奇异值报告中当作 **结构化 aliasing** 披露。
5. **第二模态**：文献先例包括 **共振鼓膜反演**（npj 2024，C42）、**buckle 粘附计量**（需成对皱+delamination 剖面）、**时效 AFM**（气泡瘪陷）。**未见** hBN SECCM 专用方案。

---

## 7. 检索边界与开放点

- 未穷尽中文库与 Wahab 组学位论文中全部 AFM 附录图。
- **Zenodo 7930090** 多数为图数据导出，**不一定**含完整黏附图或 3D 剖面（`datasets/wahab_2023/README.md`）；判别宜回原文 Extended Data，不能仅凭复制包。
- **未找到** 同行评议文明确质疑 Wahab 皱实为 blister；C40 价值在 **预防性分类** 与 **反演诚实验告**，而非推翻 Nature 2023 机制叙述。
- 若未来对 7930090 像素做自动曲率 + 对称性分类，可与本文第 2 节判据对照并更新结论段。

---

## 8. 相关仓库文件

- `literature/nature-2023-wahab.md`
- `literature/notes/A01-hbn-wrinkle-proton.md`
- `literature/notes/E84-seccm-mechanics-joint.md`
- `literature/notes/C39-identifiability-seccm.md`
- `literature/notes/C42-diff-fvk-2d.md`
- `problems/agent-queue-100.md`（C40）