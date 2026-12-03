# 原则 1 的图

心法要求至少两篇综述的思维导图，以及领域问题、难度分级和依赖关系。图只编码已经写进笔记的关系，不新增未核验数字。

## 综述导图一：滑移铁电三篇

杨柳与吴梦昊 (2024)、Zhang 等 (2025)、Vizner Stern 等 (2024)。

```mermaid
flowchart TD
  stack["层间堆叠打破对称"] --> polar["面外极化"]
  polar --> slide["垂直电场驱动层间滑移"]
  slide --> wall["畴界是部分位错条带"]
  wall --> pin["钉扎势垒决定动力学"]
  slide --> device["晶体管、疲劳、耐久"]
  device --> yang0036["一次文献: 3R-MoS2 开关场 0.036 V/nm"]
  device --> yasuda["一次文献: 双层 BN 实验 0.3 V/nm; 均匀切换预期 7.8 V/nm"]
  pin --> q3["问题三还要有缓褶皱上的内建场"]
  q3 --> missing["内建场 0.05 到 0.1 V/nm 未订"]
```

## 综述导图二：力学与质子膜

Xiong 等 (2021) 与 Kidambi 等 (2021)。Deng 与 Berry (2016) 只有摘要，不画进已读分支。

```mermaid
flowchart TD
  mech["Xiong: 缺陷、断裂、压电、挠曲电"] --> curv["曲率被写成面外极化的来源"]
  curv --> shi["引用 Shi 等 JPC Lett 2018; 全文未开"]
  mech --> kappa["弯曲刚度的实验定义仍散"]
  kappa --> hou["一次文献 Hou: 有效值 3 到 20 eV 与 25 到 35 eV"]
  kappa --> micro["一次文献: 微观 κ 约 1.5 eV"]
  proton["Kidambi: 完整晶格可过热质子"] --> early["综述转述早期势垒约 0.3 与 0.78 eV"]
  proton --> dispute["完整晶格还是缺陷: 综述保留分歧"]
  early --> wahab["一次文献 Wahab: 空间上电流跟着褶皱走"]
  wahab --> gap["缓褶皱上的局域电场仍无已核验数值"]
```

## 领域重点问题

三个问题保持仓库 `problems/README.md` 的表述，这里只画文献关系。

```mermaid
flowchart TD
  q1["问题一: 已发表 AFM 褶皱上的局域电场"] --> gate["关口: 较缓几何上的 E"]
  gate --> q3["问题三: 该内建场与实验矫顽场、钉扎"]
  q2["问题二: 微观 κ 与波长—预应力"] -.-> gate
  wahab["Wahab 几何 h/L 约 0.06 到 0.18"] --> q1
  tong["Tong 外加场约 1 V/nm"] --> q1
  flexo["Zhuang 与 Brennan 的 μ 不是 10 的 -10 次方 C/m"] --> q1
  ec["矫顽场按材料和机制分开"] --> q3
  xia["Xia 等已占据 MoS2 褶皱—挠曲电—能带排列"] --> q1
  xia --> q3
```

## 难度分级

难度按“要新测量或新计算才能闭合”，不是期刊档次。本轮不做计算。

```mermaid
flowchart LR
  subgraph hard [高]
    efield["缓褶皱局域电场: 输入 μ、h、ε 没有同时订死"]
    solvent["质子势垒的溶剂与自由能: 真空与显式水不能收成一个 0.5 eV"]
  end
  subgraph mid [中]
    kappa["κ: 两端已订, 差在有效刚度与微观刚度"]
    compare["与矫顽场比较: 场本身已按体系订死, 缺的是内建场"]
  end
  subgraph low [低, 只余核对]
    geom["Wahab 的 h、L、h/L 与约五倍电流"]
    ec2["Deb、Yang、Lin、Yasuda 的场"]
  end
```

## 依赖关系

```mermaid
flowchart TD
  dft["上游 DFT 或 MLIP 弛豫"] --> geom["褶皱几何"]
  geom --> kappa["κ 与预应力决定波长"]
  geom --> grad["应变梯度"]
  mu["材料专属的 μ"] --> p["极化"]
  grad --> p
  eps["法向 ε 与厚度"] --> v["电势差"]
  p --> v
  v --> e["局域电场"]
  strain["应变与曲率对势垒"] --> proton["质子电流是否被解释"]
  e --> proton
  e --> ferro["能否与畴壁场或均匀切换场比较"]
  pin["钉扎"] --> ferro
  solvent["溶剂中的势垒"] --> proton
```

问题二可以平行阅读，因为它提供几何所用的 κ，但不代替问题一的电场关口。问题三接在电场之后。连续介质求解不代替 DFT 弛豫。
