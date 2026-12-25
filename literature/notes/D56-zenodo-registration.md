# D56：Wahab 2023 Zenodo 复制数据与 AFM/SECCM 空间配准可获知性

**记录**：Zenodo [7930090](https://zenodo.org/records/7930090)，DOI `10.5281/zenodo.7930090`  
**本仓库清单**：`datasets/wahab_2023/zenodo_manifest.json`（仅文件名、字节大小、md5；无本地数据本体）  
**探测日期**：2025-12-21（未下载 manifest 中多 MB 级 `.txt` / 大体积 `.asc` / `Fig1a_AFMTopography.xlsx` 全文）

## 探测方法（可复现、体量小）

1. `curl -sL https://zenodo.org/api/records/7930090`：记录级元数据与 19 个文件的 API `content` URL。  
2. 对若干 **&lt;30 KB** 的 `*_SECCM_ImageData.xlsx` 做完整下载；对 `.asc` 用 HTTP `Range: bytes=0-4095` 只读 Gwyddion 文本头。  
3. 用 unzip + 解析 `sharedStrings.xml` / `sheet1.xml` 读取表头与坐标列数值范围（未依赖 Excel）。

Zenodo 官方描述仅说明：曲线/直方图为 `.xlsx`，AFM 为 `.txt` 与 SPIP 兼容 `.asc`，**文件名对应正文图号**；**未声明**跨模态已配准或提供变换矩阵。

## 在不下载 11 MB 级主体文件时，能确定什么

### SECCM 成像表（`*_SECCM_ImageData.xlsx`）

多个文件（已完整下载并解析：`Fig1d`、`Fig2a`、`Fig2b`、`Fig2e`）均含 **微米制平面坐标** 与电流列，例如：

| 文件 | 表头（列名略有差异） | 行数（数据区） | X (µm) | Y (µm) |
|------|----------------------|----------------|--------|--------|
| Fig1d | S/N, X/Y Coordinate (µm), Current (pA) | 336 | 0–3.0 | 0–4.0 |
| Fig2a | Pixel, Current (pA), X/Y (µm) — **列顺序与 Fig2b 不同** | 289 | 0–3.2 | 0–3.2 |
| Fig2b | Pixel, X/Y (µm), Current (pA) | 272 | 0–3.2 | 0–3.0 |
| Fig2e | Pixel, X/Y (µm), Current (pA) | 665 | ≈0–3.401 | 0–1.8 |

可知：SECCM 归档是 **带 (x,y) 的散点/栅格采样点** 与电流，不是无空间信息的曲线。栅格步长在 Fig2b 样例中 X 方向约 0.2 µm（由前几行数值可见）；**未**在元数据中看到探针半径、采样顺序约定或与世界坐标系的说明。

非成像类 xlsx（抽样：`Fig1e` 为 Time vs Current；`Fig1f` 为直方图轴；`Fig2g` 为应变–相对势垒理论点）**不含**用于配准的 x/y 像元坐标。

### AFM 粘附图 / 形貌（`.asc` 头；`.txt` 前 2 KB）

Gwyddion ASCII 头（Range 读入，以 `Fig2c`/`Fig2d`/`Fig2f` 及 `Fig1a_AFMTopography.asc` 为例）一致给出：

- `x-pixels`, `y-pixels`
- `x-length`, `y-length`（与 `x-offset`/`y-offset` 常为 0）
- `Bit2nm = 1.0`
- 粘附图含 `z-unit = N`；形貌样例头中 **未**在截取段落里出现 `z-unit` 行

**观测到的扫场尺寸（头文件数值，单位按 Gwyddion 惯例常解释为 nm，故 ÷1000 得 µm 仅作读数对照，非论文 Methods 复述）：**

| 关联图件（文件名） | 像素 | x-length / y-length（头文件） | 若按 nm→µm 换算的边长 |
|--------------------|------|-------------------------------|------------------------|
| Fig2c/d 粘附 | 512×512 | ≈4000 | ≈4 µm |
| Fig2f 粘附、Fig1a 形貌 `.asc` | 1024×1024 | ≈3200 | ≈3.2 µm |

`Fig1a_AFMTopography.asc` 头中 `Original file:` 指向 **`Fig2f_AFM.spm`**（作者导出路径字符串），提示 **Fig1a 形貌与 Fig2f 粘附图可能来自同一 SPM 导出链路**；这 **不能** 替代实验上 SECCM 与 AFM 是否同区域、同一次定位的陈述。

`.txt` 粘附文件前 2 KB **无** 类似 `.asc` 的扫场元数据，仅为制表符分隔的矩阵数值；**不配准假设时**应优先用 `.asc` 头或_methods/全文下载后再处理 `.txt`。

## 不能从上述轻量探测得出的结论（避免假定性）

1. **AFM 与 SECCM 是否已配准到同一坐标系**：归档中未见对齐变换、共同原点、旋转角、或 “同一 scan session” 标识；`datasets/wahab_2023/README.md` 已写明不能因同时存在两类文件而假定已配准。  
2. **不同 Fig 子图是否同一器件/同一物理区域**：仅文件名与论文图号对应；Fig2e SECCM 的 Y 向仅约 1.8 µm，与 Fig2a/b 的 ~3 µm 方屏不一致，说明 **不能** 用单一 SECCM 栅格元数据覆盖全记录。  
3. **`x-length` 的正式物理单位与 z 标定**：头文件未像 SECCM 表那样写明 µm；需对照原文 Methods、SPM 软件导出设置或读入完整栅格后再用于反演。  
4. **全分辨率联合反演**：`Fig1a_AFMTopography.txt`（约 12 MB）等大文件 **未** 在本笔记探测中下载；像素级曲率/应变与 SECCM 点云的联合分析 **尚未** 在本仓库验证。  
5. **器件划分与留出验证**：Zenodo 包未提供器件掩膜、训练/测试 split；是否足以做留出器件反演 **未知**，需下载并按原文实验叙述另行标注。

## 与本项目相关的含义（保守）

- **可获知**：公开包在格式层面 **具备** SECCM 的显式 (µm) 坐标与 AFM 栅格的像素/扫场尺寸元数据；轻量下载即可核对表头与扫场量级是否与论文图范围同属 µm 尺度。  
- **不可及（当前）**：在不下载大文件、且无作者额外配准文件的前提下，**不能** 声称已具备可用于多模态联合反演的已配准数据集；任何 AFM–SECCM 叠图需自行定义变换并报告可辨识性/不确定性。  
- **建议下一步（超出本笔记）**：将 `raw/` 按需下载（gitignore）、校验 md5、统一 SECCM 列顺序、用 `.asc` 头建立 AFM 像素坐标到物理长度的映射，再与原文图或通讯作者确认配准流程。

## 参考链接

- Zenodo 记录 API：`https://zenodo.org/api/records/7930090`  
- 论文 DOI（Zenodo `related_identifiers`）：`10.1038/s41586-023-06247-6`  
- 仓库笔记：`literature/nature-2023-wahab.md`，`datasets/wahab_2023/README.md`