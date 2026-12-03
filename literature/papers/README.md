# 原则 2：一次文献

心法要求不少于 10 篇高相关文献的精读、方法归纳、图的做法、0–1 与 1–100 的区分，以及对创新点是否已有人做过的回查。数学上的关口验算本轮不做：任务禁止新的数值计算和 DFT。下面不给替代的 ΔV。

## 精读篇目

已按“打开了全文或与之对应的预印本/作者 PDF”计数的有 16 篇。Yang 等的 Nature Electronics 全文 PDF 未下到，只打开摘要与图题，单独标明，不计入这 16 篇。Iyengar 等本轮未打开。

| 文件 | 论文 | 打开的载体 |
| --- | --- | --- |
| [01-deb-2024.md](01-deb-2024.md) | Deb 等, Nat. Commun. 2024 | 出版 PDF |
| [02-lin-2025.md](02-lin-2025.md) | Lin 等, Nat. Commun. 2025 | 出版 PDF |
| [03-yasuda-2024.md](03-yasuda-2024.md) | Yasuda 等, Science 2024 | 投稿手稿 PDF |
| [04-he-2025.md](04-he-2025.md) | He 等, PRL 2025 | arXiv 全文 + PRL 摘要页 |
| [05-zhuang-2019.md](05-zhuang-2019.md) | Zhuang 等, PRB 2019 | 作者公开的出版 PDF |
| [06-brennan-2017.md](06-brennan-2017.md) | Brennan 等, Nano Lett. 2017 | 作者网站 PDF 文本 |
| [07-laturia-2018.md](07-laturia-2018.md) | Laturia 等, npj 2D Mater. Appl. 2018 | 出版 PDF |
| [08-kroes-2017.md](08-kroes-2017.md) | Kroes 等, PCCP 2017 | arXiv:1702.03813v1 |
| [09-wahab-2023.md](09-wahab-2023.md) | Wahab 等, Nature 2023 | 出版 PDF |
| [10-ekanayake-2017.md](10-ekanayake-2017.md) | Ekanayake 等, J. Phys. Chem. C 2017 | DOE 手稿 |
| [11-hou-2024.md](11-hou-2024.md) | Hou 等, Nat. Commun. 2024 | 出版 PDF |
| [12-tomterud-2025.md](12-tomterud-2025.md) | Tømterud 等, Carbon 2025 | arXiv:2210.17250v2 |
| [13-tong-2024.md](13-tong-2024.md) | Tong 等, Nature 2024 | 出版 PDF |
| [14-aseginolaza-2024.md](14-aseginolaza-2024.md) | Aseginolaza 等, Nat. Phys. 2024 | arXiv:2005.12047v3 |
| [15-rougemaille-2023.md](15-rougemaille-2023.md) | Rougemaille 与 Coraux, PRB 2023 | arXiv:2311.16790 |
| [16-jiang-2026.md](16-jiang-2026.md) | Jiang 等, npj Comput. Mater. 2026 | 出版 PDF |
| [17-yang-2023-abstract.md](17-yang-2023-abstract.md) | Yang 等, Nat. Electron. 2023 | 仅摘要与图题 |
| [18-xia-2026-abstract.md](18-xia-2026-abstract.md) | Xia 等, PRB 接受稿 | 仅接受页摘要 |
| [19-iyengar-2026-unopened.md](19-iyengar-2026-unopened.md) | Iyengar 等, Adv. Mater. 2026 | 未打开 |

## 方法

一次文献里反复出现、且和三个问题直接相关的做法是：

- 滑移铁电的场：用栅压或 P–E 回线读开关，再除以厚度得到 V/nm。Deb 用反射对比看三层样品的分步开关；Lin 用输运曲线的转折当矫顽场，并指向补充图 S8；Yasuda 区分畴壁成核长大和均匀切换。
- 挠曲电系数：Zhuang 用电荷–偶极模型加指定弯曲，把压电贡献从协议里拿掉，再对曲率做线性拟合。Brennan 用 PFM 和矢量背景扣除，把面外响应当成有效逆挠曲电。两个 μ 不是同一个定义。
- 质子势垒：Kroes 用静态能量曲线、CI-NEB 和带 88 个水分子的 SMD。Wahab 用 SECCM 画电流，并用 DFT 扫平直应变和指定 h/L。Ekanayake 用关联电子结构加少量水分子和量子散射。Tong 用双栅把 E 和载流子密度拆开。
- 弯曲刚度：Hou 从剪切下褶皱的波长反解有效弯曲刚度。Tømterud 用氦原子散射的 ZA 声子。Aseginolaza 用保持转动不变的连续膜模型。三者给出的不是同一个 κ。

## 图怎么做

值得以后模仿的不是新图，而是已有图的信息结构：

- Wahab Fig. 2 把 AFM 形貌和 SECCM 电流画在同一块膜上，并用 h/L 标记 DFT 点。
- Hou Fig. 2f 用同一种拟合把六个样品的弯曲刚度并排，而不是只给一个平均值。
- Zhuang Fig. 4 是极化对曲率的线性拟合，系数来自斜率。
- Laturia 把法向和面内分成两列，避免一个 ε_r。
- Yasuda 在同一段里并列 7.8 V/nm 和 0.3 V/nm，并写明前者是预期、后者是实验。

## 创新点：哪些已有人做过

0–1 指现象或机制尚未被写成论文；1–100 指在已有机制上把几何、定义或对比做清楚。

- 滑移铁电、畴壁场远小于均匀切换场、剪切变换 3R-MoS2 的低开关场：已有一次文献，属于不能再申报的 0–1。
- 弯曲引起滑移铁电畴壁，且出版摘要写它不同于常规挠曲电：He 等已占据。预印本自造的 “sliding flexoelectricity” 不以出版摘要为准。
- 单层 MoS2 褶皱上的挠曲电极化以及能带排列随压缩从 II 型变为 I 型：Xia 等摘要已占据。全文未开，不能再说“无人把褶皱和能带放在一起”。
- 微观 κ 不随波长发散，约 1.5 eV：Aseginolaza 与 Tømterud 已给出这一端。Hou 给出更高的有效刚度并归因于初始凸起。问题二若成立，只能是 1–100：把这两种定义放进同一条波长—预应力曲线，而不是再发现“石墨烯会弯”。
- 缓 AFM 褶皱上、可与约 1 V nm⁻¹ 外加场比较的局域电场：已打开的论文里没有这个数。它也还不是可以写进论文的新机制，因为 μ、厚度和法向介电常数没有同时订死，本轮又禁止新计算。在算出来之前，不能判断它是 0–1 还是对 Xia、Iyengar 的 1–100 延伸。
- 统一断裂准则和机器学习势的方法约束分别由 Jiang 等、以及先前列出的 Zhang 与 Espinosa 等占据。本轮未重开后者。

## 本轮不做的验证

心法原则 2 还要求对创新点做公式推导。本轮只核对已发表公式的出处：Zhuang 的 Eq. (10)、Brennan 正文里由 d、Y、t 估计 μ_eff* 的关系、Laturia 的介电张量分量和 Wahab 的势垒定义。不把这些公式重新数值化，也不发布新的 ΔV。
