# A03：SECCM + AFM 共配准公开数据检索（7930090 以外）

对应问题队列 **A03**（`problems/agent-queue-100.md`）。检索窗口 **2020–2026**，关键词：共址 / 共配准 SECCM、质子 ion-flux mapping、机械剥离或悬挂石墨烯 / hBN、形貌与电流图对齐。基准数据集为 Zenodo **7930090**（Wahab 2023 Nature 复制数据，见 `datasets/wahab_2023/`），本文刻意记录**该记录以外**仍与主题相关的来源。

## 检索结论（摘要）

在 2020–2026 公开文献与数据仓库中，**机械剥离石墨烯 / hBN 质子 SECCM 与 AFM 粘附/形貌在同一器件、同一视场做结构–活性对照**的实验叙事，实质上集中在 **Wahab et al., Nature 2023** 一条实验链（Warwick SECCM + Manchester 悬挂膜器件）；其机器可读复制数据目前仅见 **Zenodo 7930090**（且仓库 manifest 只覆盖主图 Fig.1–2 部分面板，Extended Data 中更多 SECCM/AFM 对尚未入库）。

**7930090 之外**没有找到第二套可下载的、同时含 **AFM 栅格（.asc/.txt 等）与 SECCM 电流栅格（xlsx）** 的石墨烯 / hBN 质子数据集。能找到的相邻来源包括：（i）**同作者 Zenodo 10042004**（氧化石墨烯 SECCM，无 AFM 共配准）；（ii）**Bentley et al. ACS Nano 2022**（CVD 石墨烯质子像素图 + SECCM 准形貌，非 AFM 粘附共址）；（iii）博士论文与综述中的图示复现，**无独立坐标化双模态存档**。

对本仓库的含义：`datasets/wahab_2023/README.md` 的提醒仍然成立——即便下载 7930090，也**不能**未经校验就假定 SECCM 与 AFM 已在统一坐标系配准；7930090 以外目前**没有**可替代的设备级共登记语料。

---

## 条目（最多 8 条，按与 A03 相关度排序）

### 1. Zenodo 复制数据（GO，非石墨烯 / hBN）

- **题名**：Replication Data for: Proton and molecular permeation through the basal plane of monolayer graphene oxide
- **出处**：Zenodo 记录，2023-10-25
- **DOI**：10.5281/zenodo.10042004
- **URL**：https://zenodo.org/records/10042004
- **与 A03 关系**：Wahab 参与的正文（Nat. Commun. 2023）在 **Fig. 3** 给出 monolayer GO 的 SECCM 稳态电流图；正文写明 **每个像素 100×100 nm**，数据说明指向本 Zenodo，文件为 **Fig.1–3 的 .xlsx**（曲线 / 直方图 / 图数据）。**未**提供 AFM 形貌栅格；正文明确 GO 的 SECCM 不均匀性**未能**像 pristine 石墨烯那样与形貌关联。属质子 SECCM 像素图，但**不是**石墨烯 / hBN，也**不是** AFM 共配准。

### 2. Nature Communications（GO 质子 SECCM 正文）

- **题名**：Proton and molecular permeation through the basal plane of monolayer graphene oxide
- **出处**：Nat. Commun.（2023-11-27 在线）
- **DOI**：10.1038/s41467-023-43637-w
- **URL**：https://www.nature.com/articles/s41467-023-43637-w
- **与 A03 关系**：SECCM 协议引用 Wahab 2023 Nature 同一悬挂膜 / Nafion 收集极构型；**Fig. 3b** 为空间分辨质子电流图（非缺陷岛状，而与 poor oxidation 暗区相关）。**Data availability** 指向 Zenodo 10042004。无机读 AFM 共址数据。

### 3. ACS Nano（CVD 石墨烯 | Nafion，离子通量成像）

- **题名**：High-Resolution Ion-Flux Imaging of Proton Transport through Graphene|Nafion Membranes
- **出处**：ACS Nano **16**, 5233–5244（2022）
- **DOI**：10.1021/acsnano.1c05872
- **URL**：https://pubs.acs.org/doi/10.1021/acsnano.1c05872
- **与 A03 关系**：首次系统使用 SECCM「电化学质子泵」模式绘制 **像素化** 质子穿透图（例：**100×100 μm²，51×51 像素，hop 2 μm**）。活性像素与 **SI 准形貌图（SECCM 同步高度）** 对照，正文强调活性点**不必**对应可见形貌特征，机制指向 **稀有缺陷**，而非褶皱应变。补充影像见 ACS Figshare（例如 https://acs.figshare.com/articles/media/High-Resolution_Ion-Flux_Imaging_of_Proton_Transport_through_Graphene_Nafion_Membranes/19358541）。**不是** hBN，**不是**共址 AFM 粘附图，膜为 **CVD 石墨烯平铺在 Nafion** 而非 SiNₓ 孔悬挂剥离膜。

### 4. Warwick 博士论文（Nature 2023 前身章节）

- **题名**：Single entity electrochemical imaging of materials for green energy
- **作者**：Oluwasegun Joseph Wahab
- **出处**：PhD thesis, University of Warwick, 2022
- **URL**：https://wrap.warwick.ac.uk/id/eprint/175770/1/WRAP_THESIS_Wahab_2022.pdf
- **与 A03 关系**：第 7 章描述 **co-located SECCM 质子图 + AFM 粘附图**（石墨烯与 hBN），为 Nature 2023 预备稿；图示对齐方法与 **7930090 / Nature** 同源。全文 PDF **无**与 Zenodo 同结构的独立数据包 DOI。

### 5. Current Opinion in Electrochemistry（方法综述）

- **题名**：Correlative co-located electrochemical multi-microscopy
- **作者**：Martín-Yerga, Unwin, Valavanis, Xu
- **出处**：Curr. Opin. Electrochem. **42**, 101405（2023-12）
- **DOI**：10.1016/j.coelec.2023.101405
- **URL**：https://doi.org/10.1016/j.coelec.2023.101405
- **与 A03 关系**：以 **Wahab 2023** 为 2D 膜范例，示意图再现 **SECCM 电流图（上）+ AFM 力图（下）** 的共址解读框架（含石墨烯与 hBN 褶皱 / 孔缘应变）。综述**不产生**新坐标数据。

### 6. 2D Materials（SEPM 综述）

- **题名**：Scanning electrochemical probe microscopy investigation of two-dimensional materials
- **出处**：2D Mater. **11**, 032001（2024）
- **DOI**：10.1088/2053-1583/ad4e45
- **URL**：https://doi.org/10.1088/2053-1583/ad4e45
- **与 A03 关系**：§3.2.2 串联 **Bentley 2022**（缺陷岛）与 **Wahab 2023**（无缺陷膜上褶皱–电流相关），配图引用 Nature 主图。**无**附加数据仓库。

### 7. Faraday Discussions（Spiers 讲座稿）

- **题名**：New horizons in nanoelectrochemistry
- **出处**：Faraday Discuss.（2024 在线；DOI 页标注 2024-10-15）
- **DOI**：10.1039/d4fd00159a
- **URL**：https://doi.org/10.1039/d4fd00159a
- **与 A03 关系**：Unwin 以 **Fig. 3** 复述 **石墨烯 / hBN** 共相关 SECCM–AFM 结果（悬挂膜、褶皱与孔缘高导）。讲义性质，**无**可下载双模态栅格。

### 8. Manchester 博士论文（后续 SECCM，非新共配准包）

- **题名**：Investigating Factors Affecting Proton Transport Through Graphene
- **作者**：Benhao Xin
- **出处**：PhD thesis, University of Manchester，授奖 2024-11-12
- **URL**：https://research.manchester.ac.uk/en/studentTheses/investigating-factors-affecting-proton-transport-through-graphene/
- **与 A03 关系**：摘要强调 **SECCM** 下褶皱 / 应变增强质子电导、**非缺陷**机制，并扩展到 Wien 效应、光致电质子等 **同一石墨烯质子电极平台**；Xin 为 Nature 2023 **共同作者**与器件制备方。公开页面仅提供 **PDF 论文**，**未**列出与 7930090 并列的 AFM+SECCM 机器可读存档。

---

## 未列入上限、但与检索相关的备忘

- **Zenodo 7930090**（排除在「以外」清单外，仍是唯一确认的石墨烯 / hBN AFM+.asc + SECCM `.xlsx` 组合）：https://zenodo.org/records/7930090 ；Nature 2023 **Data availability** 同链。
- **Nature 2023 正文 Methods**：SECCM hopping 模式；图注称像素尺度与纳米 pipette / hop 间距相关，**每像素约 200 nm 直径**量级；Extended Data Fig. 4 含更多 SECCM/AFM 对，但 **7930090 manifest 未包含**对应文件（见 `datasets/wahab_2023/zenodo_manifest.json`）。
- **Zenodo 关键词泛搜**（SECCM + graphene / proton）：未再命中 2020–2026 内第二套 hBN/石墨烯共配准数据集；其余 SECCM Zenodo 记录多为 **催化 / 晶界 EBSD / Li 存储** 等其它化学体系。

---

*撰写：2026-12-21。仅收录检索时能够打开并核对题名 / DOI / 数据说明页面的来源；未编造 URL。*