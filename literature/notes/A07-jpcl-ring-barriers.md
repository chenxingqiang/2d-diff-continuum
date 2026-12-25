# A07：Wang Wu Hu JPCL 2026 逐环势垒表与补充数据是否公开

- 队列：`problems/agent-queue-100.md` 任务 A07
- 文献卡片：`literature/jpcl-2026-wang-corrugated-graphene.md`
- 检索日：2026-12-21
- 说明：只写可核对事实。本笔记**不是**计算结果；**未**在正文中抄写势垒 eV 数值。

## 文献标识（Crossref / PubMed 一致）

| 字段 | 值 |
|------|-----|
| 题名 | Competing Effects of Strain and Curvature on Proton Transport through Corrugated Graphene |
| 期刊 | *J. Phys. Chem. Lett.*，2026，卷 17，期 43，页 12265–12272 |
| 文章 DOI | [10.1021/acs.jpclett.6c02778](https://doi.org/10.1021/acs.jpclett.6c02778) |
| 出版页 URL | https://pubs.acs.org/doi/10.1021/acs.jpclett.6c02778 |
| PubMed | [42954852](https://pubmed.ncbi.nlm.nih.gov/42954852/) |

## 摘要能核对到什么程度（无全文）

PubMed / 各索引摘要一致表述：第一性原理在**机械畸变石墨烯**上分辨**逐个六元环**的质子透过路径；单道褶皱内不同环的势垒随局域应变与曲率显著不同；曲率最大处**不一定**最易透过；势垒起伏与过渡态可及性、吸附初态曲率稳定有关。**摘要未给出各环势垒的 eV 数值或表号**（与仓库 `literature/jpcl-2026-wang-corrugated-graphene.md` 一致）。

## Supporting Information（Crossref 登记 → 可核对链接）

Crossref 将 **一条** `type: component` 记录标为上述文章的补充材料（检索 API：`https://api.crossref.org/works/10.1021/acs.jpclett.6c02778.s001`）：

| 字段 | 值 |
|------|-----|
| 组件 DOI | [10.1021/acs.jpclett.6c02778.s001](https://doi.org/10.1021/acs.jpclett.6c02778.s001) |
| Crossref 描述 | `Supplemental Information for 10.1021/acs.jpclett.6c02778` |
| 与正文关系 | `is-component-of` → `10.1021/acs.jpclett.6c02778` |
| 主资源 URL（Crossref `resource.primary.URL`） | https://pubs.acs.org/doi/suppl/10.1021/acs.jpclett.6c02778/suppl_file/jz6c02778_si_001.pdf |
| 文件名 | `jz6c02778_si_001.pdf` |
| Crossref 登记日期 | 2026-10-29 |

OpenAlex 对正文记录的 `child_works_count: 1`（`https://api.openalex.org/works/https://doi.org/10.1021/acs.jpclett.6c02778`），与上述单一 SI 组件一致。

### 本环境下载探测（事实，不是出版政策）

对 `https://doi.org/10.1021/acs.jpclett.6c02778.s001` 与上述 `suppl_file` PDF URL 做 `curl` 跟随重定向：**HTTP 403**，响应为 ACS / Cloudflare「Performing security verification」页面（非 PDF 字节流）。Headless Chrome 同样停留在验证页。**因此本任务未能打开 PDF，不能核对 SI 目录、图号或是否含逐环势垒表。**

### 「是否公开」在元数据层面的结论

- **有公开 DOI 与固定 PDF 路径**：Crossref 已登记 SI 组件及 `jz6c02778_si_001.pdf` 的 ACS `suppl_file` URL；OpenAlex 无机构仓储全文副本（`open_access.any_repository_has_fulltext: false`）。
- **是否在无订阅情况下由 ACS 提供该 PDF**：本笔记**未**引用 ACS 版权页原文；仅记录元数据链接存在，以及自动化抓取被 Cloudflare 拦截。
- **Europe PMC**：对 PMID 42954852，`hasSuppl: N`、`hasPDF: N`——**未**在 PMC 托管该文 SI（不否定 ACS 站上的 SI）。

## 除 ACS SI 外的补充数据 / 仓库

| 来源 | 检索结果 |
|------|----------|
| Unpaywall（`10.1021/acs.jpclett.6c02778`） | `is_oa: false`，`oa_locations: []`，`has_repository_copy: false` |
| Zenodo / OSTI / 预印本 | 未在本次 Crossref + Unpaywall 路径中发现与本文 DOI 绑定的独立数据集 DOI |
| ACS Figshare | 同作者 JPCC 2026（`10.1021/acs.jpcc.6c01451`）有 Figshare 合集惯例；对 **`10.1021/acs.jpclett.6c02778` 未发现** Crossref 登记的 Figshare 镜像（仅 SI 组件 DOI） |

## 任务 A07 的直接回答（在「未打开 PDF」前提下）

| 问题 | 可核对结论 |
|------|------------|
| 是否有官方 SI 下载链接？ | **是**（Crossref）：组件 DOI 与 `jz6c02778_si_001.pdf` 的 ACS `suppl_file` URL 见上表。 |
| 摘要 / 索引是否公开「逐环势垒表」数值？ | **否**（摘要级）：仅定性描述环间势垒差异，无 eV 表。 |
| SI 内是否含逐环势垒表或机器可读数据？ | **本次未验证**：PDF 未成功下载；不能断言表 S*、环编号–ΔG‡ 列表或 VASP 输入包是否在 SI 中。需人工经 DOI 或出版页在浏览器中打开 SI。 |
| 是否有 7930090 式独立 Zenodo？ | **未发现**与本文 DOI 绑定的仓库；仅 ACS SI 组件。 |

## 对本仓库的含义（不引入新数字）

- 多模态反演若需要 **环分辨 ΔG‡ 场**，摘要不足以约束 M1/M2；下一步依赖 **全文 + SI** 是否提供可提取的环–势垒对应关系（图或表），或作者是否另发结构文件。
- 在 SI 内容未核对前，继续把 Wang 2026 与 Wahab 2023 Extended Data 一样视为 **「有 DFT 叙事、数值需从补充材料抓取」**，不在 `literature/` 以外发明势垒。

## 链接索引

- 文章：https://doi.org/10.1021/acs.jpclett.6c02778
- SI 组件 DOI：https://doi.org/10.1021/acs.jpclett.6c02778.s001
- SI PDF（Crossref 主资源）：https://pubs.acs.org/doi/suppl/10.1021/acs.jpclett.6c02778/suppl_file/jz6c02778_si_001.pdf
- Crossref 文章 API：https://api.crossref.org/works/10.1021/acs.jpclett.6c02778
- Crossref SI API：https://api.crossref.org/works/10.1021/acs.jpclett.6c02778.s001