# B22：电解液中 flexoelectric 电势屏蔽与石墨烯/二维电化学界面质子输运

- 任务队列：B22（Gouy-Chapman–Stern + flexo 在 2D 膜上的计算）
- 检索日期：2026-12-21
- 时间窗：2020-01-01 至 2026-12-21（含方法论文献中仍被 2020 后工作引用的真空 flexovoltage 定义）
- 检索方式：题名/摘要级网页检索；仓库内已有 `literature/*.md` 交叉核对

本笔记是文献缺口梳理，不是计算结果。未打开全文的条目只写摘要或出版页可见语句。不编造势垒 eV、不补未核对的分区。

---

## 1. 核心结论（先行）

1. **2020–2026 年未见**把「褶皱二维晶体的弯曲 flexovoltage（Springolo 意义上的开路 φ/R）」与「同一几何下的 Gouy–Chapman–Stern 电解液屏蔽」放在**同一第一性原理或恒定电势 QM/MD 盒子**里联合求解、并输出**穿膜质子 ΔG‡** 的论文。这与 `problems/breakthrough-scan.md` 第 3 条一致。
2. 文献分成**四条可拼接的计算线程**，但目前彼此**断在界面处**：
   - **弯曲极化 / φ**：真空或周期胞 DFT/DFPT（石墨烯、hBN、多材料）。
   - **双电层屏蔽**：平直带电石墨烯 + 水溶液，CμQMMD / DFT-MD，讨论 screening factor、overscreening、电势剖面。
   - **质子穿膜**：真空路径 DFT，应变与曲率改变初态/过渡态（Wahab 2023；JPCL 2026 Wang）。
   - **电解液侧质子动力学**：恒定电势 AIMD 的 EDL 中水合质子迁移（JPCL 2025 Xue），以及石墨烯–水界面质子富集（2025 MLMD）。
3. **与质子的概念衔接**：仓库主线要求把开路 ΔV = φ κ 标为**未屏蔽**；质子电流应对 **初态/过渡态上的局域势、极化与溶剂化之差** 建模，不能把裸 mV 直接当 ΔG‡ 的 eΔV。电解液线程说明：**界面电势与屏蔽由离子布局与电极量子电容共同决定**；形貌线程说明：**曲率最大处不一定势垒最低**。两者尚未在同一褶皱 + 电解质模型中闭合。

---

## 2. 物理分层：GCS 屏蔽 vs 未屏蔽 flexovoltage

### 2.1 二维开路 flexovoltage（无电解液）

Springolo et al.（PRL 2021）在弯曲度量下写泊松方程，定义开路 flexovoltage 系数 φ，ΔV = φ/R；强调金属性二维材料中存在夹持离子与晶格项的**近完全抵消**，得到的是**未经历电解液离子屏蔽**的开路电压。详见仓库 `literature/prl-2021-springolo-flexovoltage.md`。

2020 后延续工作包括：大量单胞 DFT 弯电系数（Nanoscale 2021，五十余种单层）；面内弯电（arXiv:2303.18124，2023）；ACS Nano 2026 子晶格位移弯曲框架（含石墨烯、hBN，仍属**极化/本构**而非电化学界面）。**这些计算均不在显式电解质环境中讨论 Stern 层。**

### 2.2 Gouy–Chapman–Stern 在膜/电极上的计算先例

**石墨烯 + aqueous 盐（平直电极）**

| 文献 | 方法 | 与 GCS 的对话 |
|------|------|----------------|
| Di Pasquale et al., *J. Chem. Phys.* **158**, 134714 (2023); DOI [10.1063/5.0138267](https://doi.org/10.1063/5.0138267)；预印本 [arXiv:2212.03990](https://arxiv.org/abs/2212.03990) | **CμQMMD**（恒定化学势 MD + SCC-DFTB 可极化石墨烯） | 定义离子 screening factor f(z)，低浓度下随距离趋近 1 的行为与 **Gouy–Chapman** 定性一致；高浓度出现 **overscreening**；给出电势剖面与积分双电层电容 |
| QM/MD 离子诱导石墨烯极化（J. Chem. Phys. 相关，2020）；[arXiv:2003.11841](https://arxiv.org/abs/2003.11841) | DFTB + 经典 MD | 中性/带电平直石墨烯 + NaCl 溶液；离子在界面偏好吸附 |
| 石墨烯–离子液体 DFT-MD（2020）；[arXiv:2003.12142](https://arxiv.org/abs/2003.12142) | CP2k DFT-MD | 双电层压降分解、Thomas–Fermi 屏蔽长度、overscreening 因子 |

共同特征：**平面或刚性冻结的石墨烯电极**、**显式电解液**、**外加或恒化学势充电**；**没有**随褶皱曲率变化的 φ(x) 与 **H⁺ 过渡态** 同算。

**曲率 + 非线性 Poisson–Boltzmann（生物膜，非石墨烯）**

Codony et al., *Soft Matter* **18**, 2597 (2022)；DOI [10.1039/D1SM01665B](https://doi.org/10.1039/D1SM01665B)；[arXiv:2201.05257](https://arxiv.org/abs/2201.05257)：球形脂双层在 **电荷调控** 下，用 **DH 与全 PB** 研究**曲率–电荷耦合**、非线性 flexoelectric 自由能项。这是 **GCS/PB + 曲率** 的连续介质先例，几何与化学与缺陷无关的石墨烯褶皱不同，但说明 **曲率会改变双层上的有效电势与电荷分布**。

**flexo + 离子扩散方程（软电解质，非 2D 晶体）**

Kou et al., *J. Appl. Mech.* **91**, 041001 (2024)；DOI 链接见 [ASME](https://asmedigitalcollection.asme.org/appliedmechanics/article/91/4/041001/1169715/An-Electro-Chemo-Mechanical-Theory-With)：将 **flexoelectricity** 与 **Poisson–Boltzmann–Nernst–Planck** 耦合，讨论软固体电解质离子电导率随膜厚的标度。**方法上最接近 B22 的「GCS + flexo」连续理论模板**，但不是石墨烯/质子穿膜。

### 2.3 实验对「屏蔽/not 开路」的侧证（非 flexo 专用）

Nature Commun. 2026 电势传递（仓库 `literature/natcommun-2026-potential-transmission.md`）：单层石墨烯两侧电解液电势**不能视为完全隔离**。这支持把 SECCM/Wahab 场景里的 **界面势** 与 Springolo **开路 φ/R** 分开，但**不是** flexo 屏蔽的分解计算。

Nature 2024 双栅质子（`literature/nature-2024-tong.md`）：~1 V nm⁻¹ 外场与载流子密度解耦质子输运与氢化；外场作用于**入射势能曲线**，不能与褶皱内建 mV 直接代数相减。

---

## 3. 质子输运计算（形貌 vs 溶剂）

### 3.1 真空/无溶剂：应变与曲率对穿膜势垒

| 文献 | 要点 | 与 flexo/屏蔽 |
|------|------|----------------|
| Wahab et al., *Nature* **623**, (2023)；[s41586-023-06247-6](https://www.nature.com/articles/s41586-023-06247-6) | SECCM + **DFT**；褶皱/ripple 上应变+曲率降低质子势垒 | **无_explicit 电解液 EDL**；与 Springolo φ 未在同一模型耦合 |
| Wang, Wu & Hu, *J. Phys. Chem. Lett.* (2026)；DOI [10.1021/acs.jpclett.6c02778](https://pubs.acs.org/doi/10.1021/acs.jpclett.6c02778)；仓库 `literature/jpcl-2026-wang-corrugated-graphene.md` | 逐环 **第一性原理**；曲率最大处**不一定**最易透过；凹曲率稳定吸附初态 | 摘要未给 eV 数值；**未讨论离子屏蔽** |
| Li et al., *ACS Nano* **20**, 719–730 (2025)；`literature/acsnano-2025-aimd-proton-screening.md` | 488 种材料 AIMD **平直**膜质子势垒筛选 | 非褶皱形貌；标题 “screening” 指高通量筛选，**非 EDL 静电屏蔽** |

### 3.2 电解液中质子（界面 EDL，非穿褶皱膜）

| 文献 | 要点 |
|------|------|
| Xue, Wang & Gao, *J. Phys. Chem. Lett.* **16**, 4572–4578 (2025)；[10.1021/acs.jpclett.5c00721](https://doi.org/10.1021/acs.jpclett.5c00721) | **恒定电势 + AIMD** 固体–液体 EDL 中水合质子预溶剂化；负电位改变氢键网络、Eigen/ pentamer 壳层，**抑制近表面质子电导** |
| 石墨烯–水界面质子富集（*J. Am. Chem. Soc.* 相关，2025）；PMC [12080325](https://pmc.ncbi.nlm.nih.gov/articles/PMC12080325/) | **ML 势 + 第一性原理精度**；H₃O⁺ 倾向第一接触水层 | 改变对界面酸碱性的解释；**未与弯曲 flexovoltage 联立** |
| 层间受限水 AIMD（*Chin. J. Struct. Chem.* 2025）；[10.1016/j.cjsc.2025.100596](https://doi.org/10.1016/j.cjsc.2025.100596) | 石墨烯层间距对质子传递频率与氢键网络 | 限域水，**不是** SECCM 单面褶皱 + 体相电解液 |

Electrochim. Acta 2026 综述类条目 “Understanding the hydrated proton at the electrode–electrolyte interface”（DOI [10.1016/j.electacta.2026.148475](https://doi.org/10.1016/j.electacta.2026.148475)）引用上述 EDL-AIMD 线；**未单独覆盖 flexoelectric 褶皱**（仅出版元数据级核对）。

---

## 4. flexo 与离子输运「协同」的邻近计算（GO / 纳米流体，非本征石墨烯）

以下工作把**应变梯度诱导的极化**与**电解质中离子迁移**写进同一建模故事，但材料是 **氧化石墨烯多层纳米通道** 或 **复合柔性结构**，不是 Wahab 式缺陷无关单晶褶皱：

| 文献 | 摘要级内容 |
|------|------------|
| *Faraday Discuss.* (2026)；DOI [10.1039/d5fd00134j](https://doi.org/10.1039/d5fd00134j) | 弯曲 **GO** 纳米流体通道：应变梯度驱动**跨层水合离子**运动，产生 flexoelectric 输出 |
| Yan et al., *Sci. Adv.* (2026)；[10.1126/sciadv.aec6370](https://www.science.org/doi/10.1126/sciadv.aec6370) | 弯电极化随时间变化 → **EDL 弛豫** → 用 **Debye–Falkenhagen** 类方程算扩散+迁移电流（宏观多孔块+梁模型） |

**对 B22 的启示**：电解液里 **flexo 感生电势必须走离子再分布** 才能形成可观势场；与本仓库「φ/R 未屏蔽」标签正交。GO 通道≠石墨烯晶格质子穿膜，但提供了 **flexo → EDL → 离子流** 的最少耦合范例。

---

## 5. 面向仓库多模态反演（M0/M1/M2）的拼接假设（文献支撑与缺口）

```mermaid
flowchart LR
  subgraph vacuum["真空/周期胞 DFT"]
    phi["弯曲 φ, 极化 ρ(κ)"]
    dG["穿膜 ΔG‡(ε,κ) 真空路径"]
  end
  subgraph ely["电解液 QM/MD"]
    EDL["CμQMMD: f(z), ψ(z)"]
    H3O["EDL-AIMD: 水合 H⁺ 动力学"]
  end
  subgraph exp["实验语境"]
    SECCM["Wahab/JPCL: 形貌-电流"]
    TG["Tong: 外场 E, n"]
    PT["Nat Commun 2026: 跨膜电势传递"]
  end
  phi -.->|"未见联合发表"| EDL
  dG -.->|"溶剂化未并入 JPCL/Wahab 主算"| H3O
  phi --> SECCM
  EDL --> TG
  EDL --> PT
```

- **M0（静电/Flexo 模块）**：可取 Springolo φ 与 ACS Nano 2026 弯曲极化作为 **κ 空间分布的源项**；在电解液侧用 PB 或 CμQMMD 的 ψ(z) **重新求和** 界面与双电层项，而不是把 ΔV 直接乘到质子势垒上。
- **M1（质子模块）**：JPCL 2026 + Wahab 给出 **局域 ε, κ 对 ΔG‡ 的非单调竞争**；Xue 2025 提醒 **EDL 电位对近表面质子导电的抑制**——若褶皱峰处同时有强局域曲率与强 EDL 电场，符号需按初态/过渡态分解，不能单参数外推。
- **M2（模型比较）**：若联合模型相对「真空 dG + 裸 φ」不能在留出器件上稳定缩小后验，应按 `problems/README.md` 将 flexoelectric 降为可排除机制。

**标度提示（文献内公式，非本仓库拟合）**：CμQMMD 在低盐浓度下 screening 在 ~2 nm 尺度趋近完全屏蔽；Springolo φ/R 在 R ~ 10 nm 缓褶皱上给出 mV 量级开路（未屏蔽）。**B28（Debye 长度 vs 曲率半径）** 需分：**λ_D**（盐浓度）与 **量子/ Stern 长度**（电极充电）与 **褶皱宽度** 三者不要混成一个比值。本次检索**未见**已发表的「λ_D / R」与 flexo 质子增益的系统性 DFT 扫描。

---

## 6. 2020–2026 计算论文简表（按主题）

| 主题 | 年份 | 代表文献 | 是否与「flexo + 电解液 + 石墨烯质子」重合 |
|------|------|----------|------------------------------------------|
| 2D flexovoltage / 弯曲极化 | 2021–2026 | PRL 2021 Springolo；ACS Nano 2026 子晶格 | 否（无电解液） |
| 石墨烯 EDL 屏蔽 | 2020–2023 | arXiv:2003.11841；JCP 158, 134714 (2023) | 否（平直电极；无 H⁺ 穿膜） |
| 褶皱质子 DFT | 2023–2026 | Nature 2023 Wahab；JPCL 2026 Wang | 否（无 EDL） |
| EDL 水合质子 AIMD | 2025–2026 | JPCL 2025 Xue；Electrochim. Acta 2026 综述 | 否（无曲率 flexo） |
| 曲率 + PB 脂膜 | 2022 | Soft Matter 18, 2597 | 否（脂双层；方法参考） |
| flexo–离子协同 | 2026 | Sci. Adv. aec6370；Faraday Discuss. d5fd00134j (GO) | 部分（无晶格质子穿膜） |

---

## 7. 建议的下一篇「真 B22」计算应满足（文献启发，非任务承诺）

1. **几何**：来自 JPCL 2026 / Wahab 的同一褶皱剖面（或参数化 R, ε）。
2. **电化学**：一侧（或两侧）显式水+盐，**恒定电势或恒定电荷** 边界；极化石墨烯电极（CμQMMD 或等价）。
3. **质子**：约束反应坐标或 metadynamics 的 **穿膜路径**，报告初态/过渡态在**屏蔽后局域势**下的能量；与真空路径对比。
4. **输出**：κ 空间图上的 **ψ_ion(x)**、**ΔG‡_sol(x)**，用于与 SECCM 电流热点共登记（仓库目前无此数据）。

---

## 8. 仓库内交叉引用

- `literature/prl-2021-springolo-flexovoltage.md`
- `literature/jpcl-2026-wang-corrugated-graphene.md`
- `literature/natcommun-2026-potential-transmission.md`
- `literature/nature-2024-tong.md`
- `literature/acsnano-2026-sublattice-flexoelectricity.md`
- `problems/breakthrough-scan.md` §缺口 3
- `problems/agent-queue-100.md` B22、B28、B35

---

## 9. 检索局限

- 未系统检索中文数据库与专利；未穷尽 MDPI/Elsevier 全库。
- 若干出版页未打开全文；表中方法细节以摘要、预印本摘要或仓库已有笔记为准。
- 「没有找到」仅表示本次检索未见，不表示文献绝对不存在。