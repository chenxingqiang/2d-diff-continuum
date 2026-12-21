# D67：ORNL 出版物页「页面日期」勿信（JPCC 2017 / DOI `10.1021/acs.jpcc.7b08152`）

**任务 ID**：D67（`problems/agent-queue-100.md`）  
**核对日期**：2025-12-21  
**说明**：队列文案写「neighbor 论文」易与 `literature/jpcc-2026-neighbor-atoms.md`（DOI `10.1021/acs.jpcc.6c01451`，*J. Phys. Chem. C* **2026**）混淆。本项核对的是 **2017** 年 ORNL 相关工作：**核量子效应 / H·D 同位素透过 hBN 与石墨烯**，与邻位原子取代势垒那篇 **不是同一 DOI**。

---

## 正确书目信息（以 DOI 为准）

| 字段 | 值 |
|------|-----|
| 题名 | *Relevance of the Nuclear Quantum Effects on the Proton/Deuteron Transmission through Hexagonal Boron Nitride and Graphene Monolayers* |
| 期刊 | *The Journal of Physical Chemistry C* |
| **DOI** | **10.1021/acs.jpcc.7b08152** |
| CrossRef `published-print` | 2017-11-02 |
| 卷·期·页 | 121 (43), 24335–24344（ORNL 正文与 impact.ornl.gov 一致） |
| 作者（CrossRef） | Ekanayake, Huang, Jakowski, Sumpter, Garashchuk |

---

## 误标现象：`www.ornl.gov` 元数据为 2026，正文仍为 2017

**ORNL 主站条目**（抓取于 2025-12-21）  
- URL：https://www.ornl.gov/publications/relevance-of-the-nuclear-quantum-effects-on-the-proton-deuteron-transmission-through-hexagonal-boron-nitride-and-graphene-monolayers/

HTML `<meta>` / JSON-LD 把 **CMS 录入或改版时间** 当成出版时间，例如：

- `meta name="published-date" content="2026-09-23"`
- `schema.org` `datePublished`: `2026-09-23T17:05:24-04:00`
- `dateModified`: `2026-10-14…`（亦不等于期刊年）

同一 HTML 正文里 **书目块** 仍写 **Publication Date: November 2017**，DOI 指向 `7b08152`，页码 24335–24344。

**ORNL impact 镜像**（较可靠）  
- URL：https://impact.ornl.gov/en/publications/relevance-of-the-nuclear-quantum-effects-on-the-protondeuteron-tr/  
- 表内：**Published - Nov 2 2017**；DOI 同上。

---

## 仓库使用规则（勿编造年份）

1. **不要**用 `www.ornl.gov` 的 `published-date` / OpenGraph / JSON-LD `datePublished` 当期刊发表年。  
2. **优先**：DOI 解析（CrossRef）或 ACS 出版页；机构页仅作辅助，且以正文 **Publication Date** 或 impact.ornl.gov 表字段为准。  
3. 与本 DOI 同主题的笔记见 `literature/notes/A16-isotope-wrinkle-kie.md`（已加一行交叉引用本警告）。  
4. 真正的 **2026 邻位原子** 工作保持 `literature/jpcc-2026-neighbor-atoms.md`，**勿**与 `7b08152` 混 DOI。

---

## 其它 ORNL 页（同款元数据，未逐条改仓库）

同站其它出版物页也在 `<meta published-date>` 出现 **2026-09-xx** 一类日期，而正文 **Publication Date** 为更早年份（例如抓取时可见 **April 2022** 的石墨烯 CVD 质子文，`doi.org/10.1039/D2TA01737G`）。模式相同：**元数据年 ≠ 期刊年**。除非为某篇单独开笔记，本仓库不在此罗列更多篇目。

---

## 探测命令（可复现）

```bash
curl -sL "https://api.crossref.org/works/10.1021/acs.jpcc.7b08152" | python3 -c "import sys,json; m=json.load(sys.stdin)['message']; print(m['title'], m.get('published-print'))"
curl -sL "https://www.ornl.gov/publications/relevance-of-the-nuclear-quantum-effects-on-the-proton-deuteron-transmission-through-hexagonal-boron-nitride-and-graphene-monolayers/" | grep -E 'published-date|November 2017|datePublished'
```