# B21：缓褶皱（曲率半径 R>10 nm）二维膜上 KPFM 功函数与 AFM 形貌共测文献

- 任务队列：**B21**（`problems/agent-queue-100.md`）
- 检索日期：2026-12-21
- 时间窗：**2020-01-01 至 2026-12-21**（边界先例可向前引用至 2016，仅在与 2020 后工作对话时）
- 材料范围：**二维晶体膜**（石墨烯、hBN、TMD 等单层/少层），含衬底支撑或悬挂构型；**排除块体**与纯金属箔上 turbostratic 薄膜（仅作对照一句）
- 检索方式：题名/摘要/公开全文片段；仓库 `literature/*.md` 与 `literature/notes/A03-seccm-afm-coregister.md` 交叉核对

本笔记是文献地图，不是测量结果。未打开全文的条目只写出版页或摘要可见语句。**不编造**功函数 eV、曲率半径或分区。

---

## 1. 尺度约定（与 Nature 2023 质子褶皱对齐）

**缓褶皱（本任务）**：顶点等效曲率半径 **R ≳ 10 nm**，对应低频、FvK/连续介质语境下的褶皱脊，而非亚纳米尖端曲率。

| 几何量 | 质子悬挂膜典型量级（实验叙事） | 与 R 的粗算关系 |
|--------|-------------------------------|-----------------|
| 褶皱高度 *h* | 数 nm（AFM 可辨褶皱） | 抛物线脊：\(R \sim L^2/(8h)\) |
| 褶皱宽度 *L* | 数十 nm | Wahab 给出 **h/L ≈ 0.06–0.18** |
| 例：*h*=3 nm，*L*=40 nm | — | \(R \sim 40^2/(8\times3)\approx 67\) nm **> 10 nm** |

**对标文献**：Wahab et al., *Nature* 620, 782–786 (2023)（仓库 `literature/nature-2023-wahab.md`）用 **AFM 黏附/形貌 + SECCM**，**未做 KPFM**；其褶皱几何属于本笔记的缓褶皱带。

**显式排除（尺度对话用，非 B21 主文献）**：Iyengar et al., *Adv. Mater.* 2026（仓库 `literature/advmat-2026-graphene-nanowrinkle.md`）AFM 去卷积顶点 **R ~ 1–2 nm**、高度 6–8 nm，属**亚纳米曲率 / 量子轨道 flexo** 平台（队列 **B25**），**不能**用 \(\Delta V=\phi/R\) 的缓褶皱标度直接与 Wahab 宽度数十纳米的脊_substitute_。

---

## 2. 核心结论（先行）

1. **2020–2026 年**：在 **R ≳ 10 nm** 的二维膜褶皱上，**同步 AFM 形貌 + KPFM（CPD/功函数）** 的同行评议工作**多条存在**，但几乎都落在 **SiO₂ / 金属 / hBN 衬底支撑** 或 **CVD 转移膜** 上；机制解释常见 **脱离衬底、应变掺杂、褶皱折叠几何**，而非单独报告「未屏蔽 Springolo flexovoltage」。
2. **与质子 SECCM 同几何的悬挂 SiNₓ 孔膜**（Wahab 器件类）：**有 SECCM + AFM，无 KPFM**；本次检索**未见**在同一悬挂剥离膜、同一视场、缓褶皱尺度上 **KPFM ‖ SECCM** 的发表先例。
3. **KPFM + SECCM 同扫描区域**：质子线 **无**；一般石墨烯电化学 **SECCM + AFM/Raman 同区** 有（Unwin 组等），**KPFM 未与 SECCM 合体**于同一篇悬挂膜质子实验。全固体 SECCM 可在 **~20 nm 高、~80 nm 宽** 褶皱上做连续电化学扫描（**R 量级可 >10 nm**），但样品为 **ITO 上石墨烯**且**无 KPFM**（见 §4.3）。
4. **对仓库 M0/M1/M2**：缓褶皱 KPFM 文献支持「形貌–局域 CPD 可共图」，但**不能**替代质子 SECCM 似然；亦**不能**把 KPFM 的 meV–几百 meV 对比直接写成穿膜 \(\Delta G^\ddagger\) 的 e\(\Delta V\)（须标未屏蔽/屏蔽分层，见 `literature/notes/B22-flexo-screening-electrolyte.md`）。

---

## 3. 符合「缓褶皱 + KPFM + 形貌」的二维膜文献（2020–2026 为主）

### 3.1 衬底支撑石墨烯褶皱（R 多 ≫ 10 nm）

| 文献 | 构型 | 褶皱 / 曲率尺度 | KPFM + 形貌 | 要点（仅文内可见表述） |
|------|------|-----------------|-------------|------------------------|
| Pugno et al., *ACS Appl. Mater. Interfaces*（2021）；QMRO PDF [handle/123456789/75029](https://qmro.qmul.ac.uk/xmlui/bitstream/handle/123456789/75029/Pugno%20Structural%20Defects%20Modulate%20Electronic%20and%20Nanomechanical%20Properties%20of%202D%20Materials%202021%20Accepted.pdf) | ME/CVD 石墨烯 / MoS₂ on **SiO₂** | SC 褶皱高度至 **~4.5 nm**；TFW 宽 **~600 nm**、高 **~2 nm**（Fig. S4） | **是**（Fig. S9 CPD 图 + AFM） | 折叠型褶皱 **CPD/WF  broader 降低**；归因 **几何与衬底耦合** 改变载流子浓度；引用 Long 等 KPFM |
| Dimitropoulos et al., *Nanotechnology* **34**, 025601 (2023)；DOI [10.1088/1361-6528/ac98d0](https://doi.org/10.1088/1361-6528/ac98d0) | **CVD 石墨烯/h-BN** 异质结构 | 褶皱高度 ~**1.8 nm** 量级，异质褶皱高纵横比（Fig. 3–6） | **PF-KPFM + 形貌**（Fig. 6） | 褶皱上 **表面势降低** → WF 降；**压缩应变 + 脱离衬底** 与 CVD 掺杂并列，**非悬挂膜** |
| Li et al., *Mater. Today Nano*（2025）；DOI [10.1016/j.mtnano.2025.100575](https://doi.org/10.1016/j.mtnano.2025.100575) | **CVD 石墨烯**（摘要级） | 褶皱：**AFM 电学模态**与共形貌 | **KPFM + 形貌**（摘要） | 褶皱 WF **随应变梯度与衬底分离** 变化；**竖直电导** 增强；全文本次未打开 |
| Kundu et al., *J. Appl. Phys.*（2021）；arXiv [2105.00308](https://arxiv.org/abs/2105.00308) | **石墨烯/Ni 箔** turbostratic | 褶皱高 **150–250 nm**（金属衬底） | **KPFM + 形貌** | **褶皱与平坦区 WF 几乎不变**（~4.85 eV）；电导增强归 **漂移速度/能带**，**非面电荷** — 作「褶皱≠必有 KPFM 对比」反例 |

### 3.2 悬挂 / 部分悬挂二维膜（功函数–形貌，褶皱解析弱）

| 文献 | 构型 | 与缓褶皱关系 | KPFM + 形貌 | 要点 |
|------|------|--------------|-------------|------|
| Meng et al., *Adv. Mater. Interfaces* **8**, 2100662 (2021)；DOI [10.1002/admi.202100662](https://doi.org/10.1002/admi.202100662) | **悬挂 SLG** 覆盖 ~500 nm 腔，**0.1 M NaOH** | 主文是 **下垂/润湿形貌**，非褶皱分辨 flexo | **是**（双程 AM-KPFM） | 悬挂 vs 金支撑 **ΔCPD ~30 mV**；形貌随电位/润湿变化 — **operando 界面势**，**非褶皱 CPD 制图** |
| Christodoulides et al., *Appl. Phys. Lett.* **110**, 193101 (2017) | **真空**悬挂石墨烯（阱阵列） | 可控 **双轴应变**，非褶皱脊 | **KPFM + 形貌** | **1% 应变 → WF 变 62±2 meV**；**应力–WF 线性** — 提供「纯应变」量级，**非曲率 flexo** |
| arXiv:2509.00912（2025，hBN 缺陷/悬挂） | **悬挂 hBN** 区 vs 支撑区 | 褶皱为 **转移副产物**，非缓褶皱标定 | **KPFM** | 植入后 **悬挂/支撑表面势差 ~41 mV 至 −44 mV**；**植入前无显著差** — 变形驱动，**非褶皱逐脊 CPD** |

### 3.3 hBN 褶皱 KPFM（支撑为主，通道尺度大）

| 文献 | 尺度 | KPFM 角色 |
|------|------|-----------|
| arXiv:2510.26370（2025，自组装 hBN 褶皱流体通道） | 褶皱高 **20–60 nm**（**R ≫ 10 nm**） | **KPFM / dC/dz** 证褶皱内液体保留；主信号为 **介电对比**，不是 flexovoltage 分解 |

### 3.4 moiré / 小域曲率（周期 ~nm，**常 R ≪ 10 nm**）

| 文献 | 说明 |
|------|------|
| Ji et al., *Nanoscale* **14**, 15869–15874 (2022)；DOI [10.1039/D2NR04817E](https://doi.org/10.1039/D2NR04817E) | 石墨烯/**块体 h-BN** moiré；由形貌推 **曲率 ~10⁷ m⁻¹**、**flexo 势 ~10 mV**（**LFM**，非 KPFM）。**标度上属尖曲率域**，与 B21 缓褶皱带相邻 |

---

## 4. 边界与负结果（避免误引）

### 4.1 质子悬挂膜标杆：只有 SECCM + AFM

| 文献 | 二维膜 | 缓褶皱 | KPFM |
|------|--------|--------|------|
| Wahab et al., *Nature* 620, 782–786 (2023) | 悬挂 **石墨烯、hBN** | **是**（h 数 nm，L 数十 nm） | **否**（AFM **黏附力** + SECCM） |

共配准数据语料见 `literature/notes/A03-seccm-afm-coregister.md`；**不包含 KPFM 通道**。

### 4.2 亚纳米曲率 KPFM（非 B21，但与 φ/R 实验最近）

| 文献 | R 量级 | 备注 |
|------|--------|------|
| Iyengar et al., *Adv. Mater.* 2026（`literature/advmat-2026-graphene-nanowrinkle.md`） | **~1–2 nm**（AFM 去卷积） | **KPFM + AFM + c-AFM**；**MoS₂/SiO₂ 上 GNWr**，**非悬挂质子器件** |

### 4.3 SECCM 见褶皱、但无 KPFM

| 文献 | 褶皱尺度（文内） | 与 KPFM 关系 |
|------|------------------|--------------|
| Yu et al., 全固体 SECCM，*Anal. Chem.* 相关；PMC [PMC11197576](https://pmc.ncbi.nlm.nih.gov/articles/PMC11197576/) | SEM：**高 ~20 nm、宽 ~80 nm**（**缓褶皱带**） | **同步 SECCM 形貌 + 氧化电流**；**无 KPFM**；**ITO 支撑** 少层石墨烯，**非** SiNₓ 悬挂质子膜 |
| Bentley et al., *ACS Nano* **16**, 5233 (2022) | 缺陷 / 泵浦模式 | SECCM **准形貌**，**无 AFM KPFM**（见 A03） |

### 4.4 早期高分辨 KPFM（2016，对话 Pugno 2021）

Samaddar et al., *Nanoscale* **8**, 15162 (2016)；DOI [10.1039/C6NR04606A](https://doi.org/10.1039/C6NR04606A)：**脱离衬底褶皱**上 **KPFM+STS** 同区，WF 阶跃 **~270±60 mV**；**空间分辨率 <10 nm** — 主流解释为 **与衬底距离 / 掺杂**，不是命题市穿膜势垒。

---

## 5. KPFM 与 SECCM「同扫描区域」共登记：有无先例？

**问题表述**：同一物理器件、同一视场（或可追溯配准）下，**SECCM（或 hopping 质子泵）电流图** 与 **KPFM CPD/功函数图** 是否已有发表？

| 模态组合 | 二维膜 / 褶皱 | 2020–2026 检索结论 |
|----------|---------------|-------------------|
| **SECCM + AFM 形貌/黏附** | 悬挂石墨烯、hBN **缓褶皱** | **有**：Wahab 2023（及 `literature/notes/A03`、`E84`） |
| **SECCM + KPFM** | 任意 **2D 悬挂膜** | **未发现**同行评议全文明确同一质子器件、同一区域双模态制图 |
| **SECCM + AFM（非 KPFM）** | 石墨烯台阶/褶皱电化学 | **有**：液体/全固体 SECCM 文献（§4.3；Unwin 综述链） |
| **operando KPFM + 电解液** | 悬挂 SLG | **有**（Admi 2021），但 **非 SECCM 像素电流**，**非褶皱分辨** |

**直接回答（供队列 F94 预留）**：

- **SECCM 与 AFM 共登记**（质子悬挂膜缓褶皱）：**有先例**（Nature 2023 为主）。
- **SECCM 与 KPFM 共登记**（同区、同器件）：**本次检索无先例**；可做多模态增广（`literature/notes/C39-identifiability-seccm.md` 中 Raman/KPFM 信息增益叙事），但**不能**声称文献已做过 **SECCM–KPFM–AFM 三模态** 于 Wahab 几何。

---

## 6. 与 Springolo 未屏蔽 flexovoltage 的对话（文献层面，非拟合）

Springolo et al., *Phys. Rev. Lett.* **127**, 216801 (2021)（`literature/prl-2021-springolo-flexovoltage.md`）给出开路 **ΔV = φ/R**（**未屏蔽**）。

- 对 **R ~ 50–100 nm** 缓褶皱脊，φ 取表量级时 **ΔV 为 mV 级** — 与部分 **KPFM CPD 几十–几百 meV** 变形诱变更同一数量级，但文献**几乎从不**把 CPD 图反算为 φ，也**未**在 **0.1 M HCl SECCM** 电解液中检验屏蔽（B22 缺口）。
- **Adv. Mater. 2026** 在 **R ~ 1 nm** 看到更强 CPD/c-AFM 阈值（~1 V 级 c-AFM ）；说明 **曲率尺度分隔** 后机制叙事可能从「古典 flexo」过渡到「轨道/带偏移」 — 对应 **B25**，**不应**与 Wahab 缓脊单曲线外推。

---

## 7. 文献空白（对本仓库）

1. **悬挂 SiNₓ 孔膜 + 缓褶皱（R>10 nm）+ 同区 KPFM + 曲率/应变从 AFM 导出** — **未见**系统发表（Wahab 缺 KPFM）。
2. **上述器件上再叠 SECCM 质子图的三模态配准** — **未见**。
3. **hBN 悬挂膜缓褶皱 KPFM**（非 moiré、非 20–60 nm 流体褶皱工程）— **弱**；电子学多 **支撑 hBN** 或 **扭转铁电 KPFM**（非本任务主线）。
4. 将 **KPFM CPD** 作为 M2 **φκ 代理** 的 **器件级留出验证** — 无竞品（与 C51、E84 一致）。

---

## 8. 检索词与可能漏检

使用组合：`(Kelvin OR KPFM OR SKPFM) (wrinkle OR buckl* OR corrugat*) (graphene OR hBN OR "2D") (topography OR AFM)`；`suspended membrane KPFM work function`；`flexoelectric wrinkle graphene KPFM`。

可能漏检：中文数据库、2026 预印本、学位论文 AFM 附图、厂商白皮书（Park Systems 等 **CVD 褶皱 ~0.5–2 nm 高** KPFM 演示，**非**同行评议）。

---

## 9. 仓库交叉索引

| 主题 | 笔记 / 文件 |
|------|----------------|
| SECCM–AFM 共配准 | `literature/notes/A03-seccm-afm-coregister.md` |
| 亚纳米曲率 KPFM | `literature/advmat-2026-graphene-nanowrinkle.md` |
| 质子褶皱几何 | `literature/nature-2023-wahab.md` |
| 屏蔽 / GCS | `literature/notes/B22-flexo-screening-electrolyte.md` |
| 多模态可辨识性 | `literature/notes/C39-identifiability-seccm.md` |

---

**B21 状态**：done（2026-12-21）