# A05：溶剂化质子 ΔG‡ 穿过起伏 / corrugated 石墨烯（2020–2026）

- 队列：`problems/agent-queue-100.md` 任务 A05  
- 检索窗口：2020-01-01 至 2026-12-21  
- 检索日：2026-12-21  
- 范围：**溶剂化（显式水/电解质或恒定电势 EDL）** 下单层 **sp² 石墨烯** 经 **起伏、ripple、wrinkle、预置褶皱** 几何的 **穿膜活化自由能 ΔG‡**（或等价地：初态/过渡态溶剂化差一并计入的穿环势垒）。  
- **排除**：仅以 **双层/层间受限水** 的 AIMD 质子传递为主、且不报告起伏单膜穿膜 ΔG‡ 的工作（示例：*Chin. J. Struct. Chem.* 2025，DOI [10.1016/j.cjsc.2025.100596](https://doi.org/10.1016/j.cjsc.2025.100596)）。  
- **排除**：graphanol / graphamine **表面 Grotthuss**、氧化石墨烯 **纳米通道层间输运**、纯 **氢气/原子氢** 渗透（非 SECCM 质子穿膜主线），除非正文同时给出起伏单膜溶剂化穿质子 ΔG‡。  
- 说明：文献笔记，不是计算结果。未打开全文的条目仅写摘要或出版页可见语句；**不写势垒 eV，除非该数字出现在已核对摘要中**。

## 检索结论（先行）

**在 2020–2026 同行评议与预印本中，未找到把「起伏石墨烯几何」与「电解质中穿膜质子溶剂化活化自由能 ΔG‡（或含两侧水合初态/过渡态的同一自由能剖面）」在同一模型里系统给出的论文。**

现状是三条线程并行、界面断开：

1. **起伏 + 真空/气相路径势垒**（第一性原理沿环法线，无两侧 bulk 电解质）：实验 SECCM 在 **0.1 M 酸电解液** 中成像，DFT 解释却在 **无溶剂** 超胞里做应变–曲率（Wahab *Nature* 2023；Wang *J. Phys. Chem. Lett.* 2026）。摘要 **未** 报告溶剂化 ΔG‡。  
2. **溶剂 + 穿膜动力学，但几何非 AFM 褶皱或无可映射 ΔG‡(x)**：ReaxFF 在 **0.1 M HCl 体相** 中允许膜自发 ripple，讨论凹曲率捕获 H⁺ 与翻转机制（ACS Appl. Energy Mater. 2025），摘要给出 **电导率**（mS/cm），**未** 给出按环或按曲率分辨的 ΔG‡。平直石墨烯 + **CPCM** 溶剂模型有穿膜势垒（*Tech. Phys. Lett.* 2023），**不是**起伏几何。  
3. **高温膜堆 / 层间酸通道**（Science Advances 2026）：**through-nanosheet** 与 **层间 PA Grotthuss** 协同；AIMD 用 **热涨落 buckling** 与环面积统计联系透过速率常数，**不是** 悬挂单膜 SECCM + 水相 ΔG‡ 场。

因此对本仓库（M0/M1/M2，SECCM 共登记反演）：**仍不能把 JPCL/Wahab 真空相对势垒直接当作电解液中的局域 ΔG‡**；也不能用层间水 AIMD 顶替 **单面起伏 + 体相电解质** 的上游输入。见 `problems/breakthrough-scan.md` 第 4 条、`literature/notes/B22-flexo-screening-electrolyte.md`。

## 检索式（中英）

| 语言 | 关键词组合（2020–2026 数据库与网页） |
|------|--------------------------------------|
| EN | `solvated proton` / `hydrated proton` / `activation free energy` / `Gibbs` + `graphene` + (`corrugat*` OR `wrinkle` OR `ripple` OR `nanoscale morphology`) + (`permeat*` OR `transport` OR `SECCM`) −`interlayer` |
| EN | `explicit water` / `aqueous` / `electrolyte` + `proton permeation` + `strained graphene` / `curved graphene` |
| EN | `ReaxFF` / `constant potential` / `EDL` + `proton` + `graphene` + `ripple` |
| 中文 | 溶剂化 质子 / 水合质子 / 活化自由能 + 石墨烯 + 起伏 / 褶皱 / 波纹 + 穿膜 / 透过 |
| 中文 | 显式水 / 电解液 / 双电层 + 应变 石墨烯 质子 AIMD（排除 层间 限域水） |

## A. 起伏几何 + 穿膜质子（**无**完整溶剂化 ΔG‡）

| 文献 | 溶剂/电解质 | 形貌 | 与 A05 关系 |
|------|-------------|------|-------------|
| Wahab *et al.*, *Nature* **620**, 782–786 (2023), [10.1038/s41586-023-06247-6](https://doi.org/10.1038/s41586-023-06247-6)；仓库 `literature/nature-2023-wahab.md` | 实验：**SECCM + HCl 电解液**；DFT：**无显式电解质** | AFM wrinkles、ripple 叙事；DFT 用 ripple/应变模型 | **观测量最相关**；理论侧是气相路径 **E/E₀**，不是 ΔG‡_sol |
| Wang, Wu & Hu, *J. Phys. Chem. Lett.* (2026), [10.1021/acs.jpclett.6c02778](https://doi.org/10.1021/acs.jpclett.6c02778)；`literature/jpcl-2026-wang-corrugated-graphene.md` | 第一性原理；摘要未写溶剂 | **单道 corrugation** 逐环路径；凹曲率稳定吸附初态 | 细化起伏景观；**无溶剂化自由能** |
| Bahamon *et al.*, *APL Energy* **4**, 016102 (2026)；`literature/aplenergy-2026-substituted-graphene.md` | 真空 DFT；正文讨论实验溶剂与起伏因素 | **平直** / 化学取代 | 起伏仅作讨论，**非**溶剂化 ΔG‡ |
| *The Innovation Materials* 述评 (2024), [10.59717/j.xinn-mater.2024.100053](https://doi.org/10.59717/j.xinn-mater.2024.100053) | — | 复述 Wahab 机制 | 非独立 ΔG‡ 计算 |
| Soong *et al.*, *Nat. Commun.* (2025) 电化学氢化；`literature/natcommun-2025-hydrogenation.md` | 电解质实验 + DFT 吸附势 | **热循环起伏** 石墨烯 | **氢化/吸附**，不是穿膜 SECCM 电流；与 JPCL 初态物理相关但观测量不同 |

## B. 溶剂化 / 水相 + 石墨烯穿膜（**非**起伏或 **非** ΔG‡ 分辨）

| 文献 | 方法 | 形貌 | 与 A05 关系 |
|------|------|------|-------------|
| Shaharudin *et al.*, *ACS Appl. Energy Mater.* **8**, 16759–16771 (2025), [10.1021/acsaem.5c02702](https://doi.org/10.1021/acsaem.5c02702) | **ReaxFF-MD**，0.1 M HCl，外加高场驱动 | 300 K 松弛后 **自发 out-of-plane ripple**；热图关联凹曲率与电荷 | **最接近「水 + 起伏」**，但报 **电导率 / 机制**，非 ΔG‡(ε, κ)；电场与 SECCM 自然化学势不同 |
| Maslova *et al.*, *Tech. Phys. Lett.* (2023), [10.1134/S1063785022110049](https://link.springer.com/article/10.1134/S1063785022110049) | DFT + **CPCM**（ε=1–80.4） | **平直** 单层石墨烯 | 摘要写明穿石墨烯势垒 **1.63 eV**；介电常数对势垒 **不敏感**——**无起伏** |
| ACS AMI **4c11275** (2024), [10.1021/acsami.4c11275](https://doi.org/10.1021/acsami.4c11275) | ReaxFF，**纳米孔** 2D 材料 + 水 | 孔道，非 wrinkle | 水相 **穿透能垒** 与氢键网络；几何类别排除 |
| *Langmuir* **2c02773** (2022), [10.1021/acs.langmuir.2c02773](https://doi.org/10.1021/acs.langmuir.2c02773) | ReaxFF，GO 纳米通道 | **层间限域水** | 与本任务排除类相同 |
| Xue, Wang & Gao, *J. Phys. Chem. Lett.* **16**, 4572 (2025), [10.1021/acs.jpclett.5c00721](https://doi.org/10.1021/acs.jpclett.5c00721) | 恒定电势 **AIMD**，EDL 水合质子 | **平直** 电极–液体界面 | 近表面质子电导与预溶剂化；**无起伏穿膜** |
| JACS / ML 界面工作（2025，PMC [12080325](https://pmc.ncbi.nlm.nih.gov/articles/PMC12080325/)） | ML 势 + 第一性原理精度 | 石墨烯–**平坦**水界面 | H₃O⁺ 富集第一层水；**未** 耦合褶皱 ΔG‡ |
| Li *et al.*, *ACS Nano* **20**, 719 (2025)；`literature/acsnano-2025-aimd-proton-screening.md` | AIMD 高通量 + ML | **平直** 膜 | 标题 “screening” 为筛选含义；**无曲率** |

## C. 起伏 / 高温透过（**混合机制**，非 SECCM 水相 ΔG‡）

| 文献 | 内容 | 与 A05 边界 |
|------|------|-------------|
| Science Advances (2026), [10.1126/sciadv.aea1569](https://doi.org/10.1126/sciadv.aea1569) | 石墨烯/BN 纳米片 + **纳米限域 PA**；高温 **buckling ridges**；AIMD 环面积分布 → 加权透过速率常数量级提升 | **through-nanosheet** 与 Wahab 叙事对齐，但环境是 **无水高温酸膜**，不是 **酸电解液中单层悬挂膜**；势垒来自环面积–VASP 流程，**非**两侧水合 ΔG‡ |
| *Phys. Rev. B* / arXiv **2305.03628** (2023) 褶皱石墨烯 **H₂ 气渗透** | DFT，ripple 降低 **氢原子翻转** 等步骤 | **氢气渗透** 化学，不是溶剂化 H⁺ 穿 SECCM 膜 |

## D. 明确排除（检索易误入）

| 文献 | 排除理由 |
|------|----------|
| *Chin. J. Struct. Chem.* 2025, [10.1016/j.cjsc.2025.100596](https://doi.org/10.1016/j.cjsc.2025.100596) | **层间受限** 石墨烯 + 水结构 / 质子传递 AIMD |
| Hu *et al.*, *Nat. Nanotechnol.* (2018) 等同位素 **层间** 进入势垒 | vdW 隙，非起伏单膜（见 `literature/notes/A16-isotope-wrinkle-kie.md`） |
| Kroes *et al.*, *Phys. Chem. Chem. Phys.* 2017 | 显式水 AIMD/SMD + **平直** 膜；**早于** 2020 窗口，常被引为「水稳定初态抬高势垒」基准 |

## 窗口外但对 ΔG‡ 定义的提醒（不当作 A05 答案）

- Kroes / Hu 组 **BoO AIMD + SMD**（2017）：平直膜，水使初态稳定、有效势垒高于真空优化路径；结论为 **单层模型仍难闭合实验 E_a**。  
- Garashchuk 等 **H₂O–H⁺–膜–H₂O** 散射模型（OSTI [1427695](https://www.osti.gov/servlets/purl/1427695)）：强调水相稳定 H⁺ 通道；**平直** 碎片 + 器件 E_a 对照，**无** 褶皱。

## 多模态反演含义（M0 / M1 / M2）

1. **实验**：SECCM 在 **真实溶剂** 中给出 **局域电流**（与褶皱共登记），但文献 **几乎从不** 反演 **局域 ΔG‡_sol(x)**。  
2. **理论**：起伏降低的是 **真空路径** 上初态/过渡态相对能量（JPCL 2026 强调初态–过渡态 **竞争**）；**缺失** 的是：同一 (ε, κ) 点上 **两侧水合壳层重组** 对速率常数的贡献。  
3. **可拼接工作流（尚无一体化论文）**：Wang 逐环 **气相** 景观 + CμQMMD / 恒定电势 EDL（平直先例）+ ReaxFF 起伏构型 **或** metadynamics 求 **ΔG‡_sol**；需诚实标注 **未屏蔽 φκ** 与 **GCS** 分层（B22）。  
4. **勿用**：层间 AIMD 质子频率 **外推** 到 AFM wrinkle；**勿** 把 Shaharudin 的 **mS/cm** 与 **7.5 V/Å** 驱动直接等同 SECCM 化学势。

## 仍空白的具体问题（缺口清单）

| 缺口 | 说明 |
|------|------|
| **ΔG‡_sol(ε, κ) 场** | 起伏单膜、体相电解质（或 Nafion/酸对照）、逐环或共登记像素 |
| **初态溶剂化 vs 曲率** | JPCL：凹曲率稳定 **吸附初态**；水相是否 **放大或抵消** 尚未计算 |
| **EDL + 起伏同盒** | 褶皱峰处离子屏蔽是否改变 **穿膜** 路径，而非仅界面 Grotthuss |
| **与 device E_a 对齐** | 宏观 Arrhenius（~0.5–0.8 eV 量级文献）与 **纳米起伏子域** 的分解 |
| **同位素** | 溶剂化路径上 **KIE** 是否随褶皱变化（A16 交叉） |

## 链接索引

- Nature 2023 起伏 SECCM：[https://www.nature.com/articles/s41586-023-06247-6](https://www.nature.com/articles/s41586-023-06247-6)  
- JPCL 2026 corrugated：[https://doi.org/10.1021/acs.jpclett.6c02778](https://doi.org/10.1021/acs.jpclett.6c02778)  
- ACS AEM 2025 ReaxFF ripple：[https://doi.org/10.1021/acsaem.5c02702](https://doi.org/10.1021/acsaem.5c02702)  
- Sci. Adv. 2026 GBP 膜：[https://doi.org/10.1126/sciadv.aea1569](https://doi.org/10.1126/sciadv.aea1569)  
- 仓库：`literature/notes/B22-flexo-screening-electrolyte.md`，`literature/notes/A06-mlip-wrinkle-proton.md`