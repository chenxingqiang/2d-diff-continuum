# A16：褶皱/应变几何上的 H/D 动力学同位素效应（KIE）

- 任务 ID：A16（`problems/agent-queue-100.md`）
- 检索范围：石墨烯、hBN 穿膜质子输运；同位素 H/D（及 T）；**非**仅平直膜或真空隧穿模型
- 检索日期：2025-12-21
- 说明：只登记能核对题名的来源。未打开全文的，仅依据摘要或已抓取页面句子；页面上没有的 DOI 不补。

---

## 结论（缺口优先）

**截至本次检索，未发现**在可与 AFM 褶皱共配准的 SECCM（或等效局域探测）上，分别成像 **H⁺ 与 D⁺** 通量、并报告 **褶皱区 vs 平坦区 KIE 是否不同** 的同行评议实验。Wahab et al.（Nature 2023）的褶皱–电流关联实验只用了盐酸质子源；同位素工作留在器件宏观电导/质谱尺度。

因此 A16 所要的「**褶皱几何上的 KIE 实验**」仍是空白，但存在三类可拼接的邻近证据：

1. **宏观实验**：Nafion|2D|Nafion 器件上 σ_H/σ_D ≈ 10（≈60 meV 等效 ΔE），对石墨烯与 hBN **与膜种无关**（Science 2016）。
2. **形貌 + 质子（无同位素）**：SECCM 显示褶皱/孔边应变区质子电流升高；DFT 给出应变+曲率降低**相对**势垒（Nature 2023；JPCL 2026 逐环竞争）。
3. **应变/曲率 + 同位素（计算/口头报告）**：Kuc 组 2026 会议摘要声称双轴拉伸与面外曲率会同时改变转移势垒与 H⁺/D⁺/T⁺ 分离度；**尚无**与 Wahab 器件几何对齐的发表全文。

本仓库反演主线不应默认：**低势垒褶皱区的 KIE 仍等于宏观 σ_H/σ_D≈10**；指数因子与初态 ZPE、局部应变对膜势垒的调制可能使 **ΔE 随位置变化**（待实验）。

---

## 与任务相关的文献表

| 几何 / 同位素 | 题名（简） | 材料 | 同位素 / KIE | 褶皱 / 应变 | 全文是否打开 |
|---------------|------------|------|--------------|-------------|--------------|
| 宏观平直器件 | Sieving hydrogen isotopes through two-dimensional crystals | graphene、hBN | σ_H/σ_D≈10±0.8；ΔE≈60±2 meV | 未区分形貌热点 | 摘要 + 抓取页 |
| 宏观 Arrhenius | A charge-transfer resistance model… graphene | graphene | E_act(H)≈0.50 eV，E_act(D)≈0.55 eV | 平直 | 抓取页 |
| 宏观 + 理论对照 | Perfect proton selectivity… 2D crystals | graphene、hBN | 引用 D 实验与 0.2 eV ZPE 修正 | 平直 | 摘要 |
| 溶剂化 + 散射 | Relevance of the Nuclear Quantum Effects… hBN and graphene | graphene、hBN | 模型 KIE：hBN 约 3–4，石墨烯约 20–30（隧穿率比） | **平直**碎片 | 摘要 + 部分正文 |
| 隧穿碎片 | Differential Permeability of Proton Isotopes… | 模型 graphene、h-BN | H⁺/D⁺ 隧穿率比约 12；SW 缺陷约 25 | **平直**环心路径 | 摘要 |
| 真空点电荷隧穿 | Theoretical description of quantum mechanical permeation… | graphene | 带电氢同位素贯穿（理论） | 平直 | 未打开 |
| 褶皱质子（无 D） | Proton transport through nanoscale corrugations… | graphene、hBN | 仅 H⁺ SECCM；背景引用 Science 2016 同位素 | **褶皱 / ripple DFT** | 仓库已有 `literature/nature-2023-wahab.md` |
| 褶皱质子 DFT | Competing Effects of Strain and Curvature… Corrugated Graphene | graphene | 摘要未提同位素 | **单褶皱逐环** | 仓库已有 `literature/jpcl-2026-wang-corrugated-graphene.md` |
| 应变 + 同位素（预印口头） | Tuning Proton Transfer and Hydrogen Isotope Selectivity…（Kuc） | graphene | 声称调节 H⁺/D⁺/T⁺ 选择性 | **双轴拉伸 + 局部曲率** | 仅会议摘要 PDF |
| 层间（非褶皱主线） | Transport of H isotopes through interlayer spacing… | hBN、MoS₂ | 进入势垒：D 低于 H（量子筛分） | vdW 隙，非起伏单膜 | 摘要 |

---

## 分条笔记

### 1. 宏观 H/D 分离（实验基石，非褶皱分辨）

**Lozada-Hidalgo, M. et al., Science 351, 68–70 (2016)**  
- DOI：10.1126/science.aac9726  
- URL：https://www.science.org/doi/10.1126/science.aac9726  

室温下单层 hBN、双层 hBN、单层石墨烯及 Pt 活化膜：**氘通量电导始终约为质子的 1/10**。作者用 Arrhenius 近似写 σ_H/σ_D = exp(ΔE/k_B T)，统计得 **ΔE ≈ 60±2 meV**，且 **与 2D 势垒高低（材料）无关**。机制解释放在 Nafion 中 O–H / O–D 零点能差（约 0.2 eV vs 0.14 eV），在穿膜前形成氢键束缚初态；**不是**把 ΔE 归因于石墨烯晶格局域应变。

对 A16 的含义：任何褶皱实验若只复现「整体器件 ≈10」，并不能区分「褶皱改膜势垒」还是「只放大相同 ΔE 下的质子通量」。

**Giovannetti, M. J. & Wipf, D. O., Electrochimica Acta 295, 979–987 (2019)**（抓取题名与数据；DOI：10.1016/j.electacta.2018.11.005）  
可变温度 Nafion|graphene|Nafion 泵浦：**质子 E_act ≈ 0.50 eV，氘 ≈ 0.55 eV**，差约 5 kJ/mol，与 O–H/O–D ZPE 一致；预因子 H、D 不同。仍是 **膜面积平均**，无褶皱制图。

**Nature Communications 质子选择性文（2019）**  
- URL：https://www.nature.com/articles/s41467-019-12314-2  
摘要做实验–理论对照时引用：氘实验表明入射质子因零点振动态抬高约 **0.2 eV**，修正后总势垒约 **hBN 0.5 eV、石墨烯 1.0 eV**。未涉及 SECCM 形貌。

---

### 2. 褶皱 / 应变质子（无同位素分量）

**Wahab, O. M. et al., Nature 620, 782–786 (2023)**  
见 `literature/nature-2023-wahab.md`。SECCM（0.1 M **HCl**）+ AFM：褶皱与孔边应变区质子电流升高；PBE+D2 给出约 5% 拉伸势垒约降 20%，加曲率示例约 0.75 E₀。引言回顾 Science 2016 的 0.2 eV 质子 ZPE，**本文无 D-SECCM**。

**Wang, Wu & Hu, J. Phys. Chem. Lett. (2026)**  
见 `literature/jpcl-2026-wang-corrugated-graphene.md`。褶皱内逐环势垒竞争：过渡态可因面内压缩部分释放而降低，初态随曲率（尤其凹曲率）稳定；**摘要未报告 H/D**。若未来做同位素，需逐环算 ΔE_H − ΔE_D，不能假设宏观 60 meV 不变。

---

### 3. 理论同位素（多属平直 / 隧穿，与实验 10 不一致处要标明）

**Ekanayake, N. et al., J. Phys. Chem. C (2017)**  
- DOI：10.1021/acs.jpcc.7b08152  
- **页面日期勿信**：`www.ornl.gov` 元数据可出现 **2026** 年，期刊实为 **2017**；以 DOI/CrossRef 或正文 Publication Date 为准，见 `literature/notes/D67-ornl-date-warning.md`。

模型：**H₂O–H(D)⁺–材料–H₂O**，相关电子结构 + 量子散射。热速率 **KIE：hBN 约 3–4，石墨烯约 20–30**（与实验 σ_H/σ_D≈10 不同量级）。讨论强调水环境、多势垒与 NQE；**未引入机械褶皱**。

**Zhang, Q. et al., J. Phys. Chem. Lett. 7, 3395–3400 (2016)**  
- DOI：10.1021/acs.jpclett.6b01507  

MP2 小碎片环心隧穿：**H⁺/D⁺ 率比约 12**，Stone–Wales 缺陷势垒降低、率比约 **25**。**平直/缺陷碎片**，非 Wahab 式纳米褶皱连续介质。

**Mazzuca, J. W. & Haut, N. K., J. Chem. Phys. 148, 224301 (2018)**  
带电氢同位素量子贯穿石墨烯（真空侧图像）。属 **隧穿理论线**，未与 Nafion 初态 ZPE 叙事合并，也未耦合应变。

仓库规则提醒：**不要把宏观 60 meV 直接等同于局域 ΔG‡**；隧穿理论的 KIE 也不能未经换算就写成褶皱区的实验预言。

---

### 4. 应变 / 曲率与同位素选择性（计算进展，非 A16 实验）

**Kuc, A.（报告摘要，TU Dresden RTG 会议，2026-10-06）**  
- URL：https://rtg2861-pcl.chm.tu-dresden.de/events/akuc-abstract-oct2026.pdf  

题目：*Tuning Proton Transfer and Hydrogen Isotope Selectivity in Graphene*。摘要写明：在 **双轴拉伸** 与 **局部面外曲率** 下，碳骨架变化会改变转移势垒及 **H⁺、D⁺、T⁺ 同位素选择性**；并讨论电场与 B/N 取代。这是目前检索到的 **唯一明确把「曲率 + 同位素」写在一起的石墨烯工作**，但 **不是** 同行评议全文，也 **不是** hBN 褶皱器件。

**说明**：D5CP 2025 应变调控纳米孔量子筛分（如 10.1039/d5cp02413g）面向 **孔道几何**，与无孔起伏单膜褶皱不同，仅作边界参考，不纳入主结论。

---

### 5. 层间输运（易混淆，非本任务主几何）

**Hu, S. et al., Nat. Nanotechnol. (2018)** — vdW 层间氢同位素：面内扩散类经典 √(m_D/m_H)；**边缘进入**势垒质子高于氘（量子筛分）。机制与 **悬挂单膜的褶皱应变** 不是同一几何；列入表以免检索时误引。

---

## 对反演与模型比较的提示（本仓库语境）

1. **M0/M1/M2 比较**：宏观 KIE 接近常数（≈60 meV）支持「膜势垒调制主导通量、同位素来自电解质初态」叙事，但 **不约束褶皱热点是否改变 ΔE**。
2. **通量权重**：褶皱降低 E 时，H 与 D 通量均可指数放大；若 ΔE 随应变略变，**平坦区与褶皱区的 σ_H/σ_D 可能分裂**。应用激活输运时应对 H、D 分别报告 **F_flux**，勿用单一 ΔV 判死机制。
3. **可做的实验签名（文献尚未做）**：同一器件 SECCM 切换 HCl / DCl（或同活度 D₂O 电解质），AFM 共配准；比较褶皱像素与平坦像素的 **局部 σ_H/σ_D** 及温度依赖性。hBN 与 graphene 并列（Wahab 已有 hBN 质子图）可检验材料无关 ΔE 是否在 **纳米尺度** 仍成立。
4. **计算对接**：优先跟踪 Kuc 全文是否发表、是否含 hBN 曲率；JPCL 2026 褶皱逐环路径 + Ekanayake/Zhang 式同位素散射是否有人合并。

---

## 检索式与漏检风险

使用组合：`(proton OR hydron) (deuteron OR isotope OR KIE) (graphene OR hBN OR boron nitride) (wrinkle OR corrugat* OR strain OR ripple)`，以及 `SECCM deuterium`、`Lozada-Hidalgo sieving`、`Kuc isotope curvature graphene`。

可能漏检：2024–2026 预印本、学位论文章节（曼大质子输运相关 thesis 提及褶皱但未搜到 D-SECCM）、中文数据库。若后续发现局域 H/D 制图论文，应在本文件顶部 **改写结论段** 并补表行。

---

## 相关仓库文件

- `literature/nature-2023-wahab.md`
- `literature/jpcl-2026-wang-corrugated-graphene.md`
- `problems/breakthrough-scan.md`（褶皱质子缺口；本次未单独增条，同位素–褶皱交叉见本文）