# F87：h/L + Springolo φ 的未屏蔽 ΔV 纸面关口

入口脚本：`computations/audit/h_over_L_springolo_gate.py`。

## 在算什么

- 几何：正弦 ripple `w = h cos(2πx/L)`，只通过 **h/L** 与横向锚点 **L_anchor** 进入；峰顶曲率 |κ| = h (2π/L)²。
- 电势：Springolo et al., PRL 2021 预印本**表 1 合计**开路 flexovoltage 系数 φ（石墨烯、hBN 各一组），见 `literature/prl-2021-springolo-flexovoltage.md`。
- 输出：**未屏蔽**开路电压 ΔV = φ κ（mV），CSV 到标准输出。

## 不是什么

- 不是质子势垒 ΔG‡，不能把 |ΔV| 直接当成 Wahab 电流增强的因果解释。
- 不是 SECCM 拟合，不是面积分位「90% 面积 ΔV < 50 meV」类判据。
- 不是电解液屏蔽后的界面势；Springolo φ 与 2026 电势传递结论仍脱节（见 `problems/breakthrough-scan.md`）。

## 参考带（非本仓库结论）

Wahab Extended Data 转述的 ripple **h/L ≈ 0.06–0.18** 在 CSV 列 `wahab_h_over_L_band` 中标记为 `yes`，仅便于制图对照，**不是**对本脚本的验证或机制裁决。

## 用法

```bash
python3 computations/audit/h_over_L_springolo_gate.py \
  --material hbn_springolo \
  --L-anchor-nm 30,50,100 \
  --ascii-plot
```

同一 h/L 下，ΔV ∝ 1/L_anchor（κ ∝ h/L² ∝ (h/L)/L）。固定 L 时 ΔV 与 h/L 近似线性（正弦剖面）。

全 (h, L) 网格扫描仍用 `dimensional_flexovoltage.py`。