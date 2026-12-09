# audit

未屏蔽开路 flexovoltage 的量纲扫描：ΔV = φ κ。

这不是质子势垒，不是面积分位判据，也不是 SECCM 拟合。曲率按剖面解析给出：

- `sinusoid`：w = h cos(2πx/L)，波峰 |κ| = h (2π/L)^2
- `gaussian_fwhm`：半高宽 L，波峰 |κ| = 8 ln 2 · h / L^2
- `circular_arc`：弦长 L、矢高 h，R = L^2/(8h) + h/2

φ 使用评估转述的 V·Å 量级（graphene 约 −0.8 至 −0.96，hBN 约 −1.46 至 −1.74），换算为 V·m。在 `literature/` 钉到论文之前，这些数只用于量纲，不写成材料常数。

```bash
python3 computations/audit/dimensional_flexovoltage.py --phi graphene_quoted_hi
```

标准输出是 CSV。不要把该表抄进 `results/` 当作测量。
