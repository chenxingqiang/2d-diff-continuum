# audit

未屏蔽开路 flexovoltage 的量纲扫描：ΔV = φ κ。

这不是质子势垒，不是面积分位判据，也不是 SECCM 拟合。曲率按剖面解析给出：

- `sinusoid`：w = h cos(2πx/L)，波峰 |κ| = h (2π/L)^2
- `gaussian_fwhm`：半高宽 L，波峰 |κ| = 8 ln 2 · h / L^2
- `circular_arc`：弦长 L、矢高 h，R = L^2/(8h) + h/2

φ 预设对齐 `literature/prl-2021-springolo-flexovoltage.md` 预印本表 1 合计（石墨烯约 −1.134 V·Å、hBN 约 −2.009 V·Å），换算为 V·m。这是**未屏蔽**开路系数，不是质子势垒，也不代表现场 SECCM 下的有效电势。

```bash
python3 computations/audit/dimensional_flexovoltage.py --phi graphene_springolo
```

**F87 纸面关口**（仅 h/L + Springolo φ，不写机制结论）：`h_over_L_springolo_gate.py` 在固定横向锚点 `L_anchor` 上扫 h/L，φ 取自 Springolo 表 1（未屏蔽开路系数）。说明片段见 `problems/F87-h-over-L-springolo-delta-v-gate.md`。

```bash
python3 computations/audit/h_over_L_springolo_gate.py --material graphene_springolo --ascii-plot
```

标准输出是 CSV。不要把该表抄进 `results/` 当作测量。扫描会先把高度和横向尺度收成元组，避免生成器在内层循环被耗尽。

峰顶曲率的符号约定是 κ = ∂²w/∂x²。向上凸起为负。`sweep` 仍输出曲率的绝对值，便于和半径对照。有符号值用 `*_signed_peak_curvature`。

`identifiability.py` 说明：若电势严格等于 φκ，势垒里的曲率系数和电势系数不能分开。独立的电势观测才能把这两列拉开。
