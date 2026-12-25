# literature

本目录按《发表文章的五步心法》存放已打开来源的文献笔记。心法页面见 Notion：<https://app.notion.com/p/9150758ad00a4f85b7efe5ef24228926>（2022-10-27，杭州；页面记录的最近编辑为 2022-11-05T14:42:00.000Z）。

## 当前阶段

原则 1（综述）和原则 2（至少 10 篇高相关一次文献精读）的笔记已写入本目录。原则 3（不少于 30 篇追踪）、原则 4（独立验证与关口计算）和原则 5（成文送审）尚未做。本轮没有新的数值计算，也没有 DFT。

仓库根目录 README 里“文献梳理已经完成”指的是更早的问题表述，不是本目录的完成声明。本目录只对下面实际落地的笔记负责。

## 怎么读

1. 先读 [`pinned-values.md`](pinned-values.md)。只把那里标成“已订”的数字当作本轮可用事实。标成“未订”或“未核验”的，不能写进结论。
2. 原则 1 在 [`reviews/`](reviews/)：五篇打开过全文或出版社长文的综述笔记、两张综述导图、领域问题导图、难度分级、依赖关系、重点文献列表、结论与展望。另有一篇 Deng & Berry 2016 只有元数据和摘要，全文未打开。
3. 原则 2 在 [`papers/`](papers/)：一次文献精读，以及方法、图件、创新点是否已被占据的归纳。归纳不是新的电场或势垒计算。

## 核验规则

- 笔记里的数字必须能指到本轮打开的摘要、正文、图或表，或者明确写成先前订死且本轮未重开。
- 打不开的来源标为未核验，不拿来当事实。
- 不写中科院分区。
- 不把已经占据的近例再写成新问题。尤其是 Xia 等，Phys. Rev. B，2026-11-30 接受，DOI [10.1103/cpmr-glk3](https://doi.org/10.1103/cpmr-glk3)：单层 MoS2 褶皱、挠曲电与能带排列。本轮只打开了接受稿页面上的摘要。

## 本轮实际打开情况

| 类别 | 篇数 | 说明 |
| --- | --- | --- |
| 综述，已读全文或长文 | 5 | 杨柳与吴梦昊 2024；Zhang 等 2025；Vizner Stern 等 2024 的预印本加出版社页；Xiong 等 2021；Kidambi 等 2021 |
| 综述，仅摘要 | 1 | Deng 与 Berry 2016，全文 PDF 未下载成功 |
| 一次文献精读 | 16 | 见 `papers/README.md`。其中若干篇打开的是与正式出版本文对应的预印本或作者公开 PDF，笔记里逐篇写明 |
| 摘要页，未下到全文 | 3 | Yang 等 Nat. Electron. 2023（摘要与图题）；He 等的 PRL 排版 PDF 未下到，打开的是 arXiv 全文加 PRL 摘要页；Xia 等仅接受稿摘要 |
| 本轮未能打开 | 见下 | Iyengar 等 Adv. Mater. 2026 PDF 返回 403；Wang–Wu–Hu 的 J. Phys. Chem. Lett. 篇目未定位到 |

核验日：2026-12-03（本轮打开原文的日期与仓库任务日一致）。
只记录已打开来源、能核对题名的笔记。全文没打开的，只写摘要里有的句子。页面上没有 DOI 的，不补 DOI。

已放入：

- `nature-2023-wahab.md`
- `nature-2024-tong.md`
- `jpcl-2026-wang-corrugated-graphene.md`
- `jpcc-2026-neighbor-atoms.md`
- `aplenergy-2026-substituted-graphene.md`
- `acsnano-2025-aimd-proton-screening.md`
- `natcommun-2025-hydrogenation.md`
- `natcommun-2026-twisted-bilayer.md`
- `natcommun-2026-potential-transmission.md`
- `prl-2021-springolo-flexovoltage.md`
- `acsnano-2026-sublattice-flexoelectricity.md`
- `advmat-2026-graphene-nanowrinkle.md`
- `acsami-2026-cri3-nonlinear.md`

审计脚本里的 φ 区间仍未与 Springolo 表对齐，见 `prl-2021-springolo-flexovoltage.md` 与队列项 D68。问题三的矫顽场实验值仍未放入。

代理检索笔记放在 `literature/notes/`（例如 `A04-convex-concave.md`、`E84-seccm-mechanics-joint.md`）。机构站 **页面日期勿信** 例见 `literature/notes/D67-ornl-date-warning.md`（JPCC 2017，`10.1021/acs.jpcc.7b08152`）。

突破口检索写在 `problems/breakthrough-scan.md`。那是文献缺口，不是计算结果。
