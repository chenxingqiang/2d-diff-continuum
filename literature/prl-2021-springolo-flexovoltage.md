# Springolo, Royo & Stengel，Phys. Rev. Lett. 2021

- 题名：Direct and converse flexoelectricity in two-dimensional materials
- 作者：Matteo Springolo, Miquel Royo, Massimiliano Stengel
- 出处：Physical Review Letters 127, 216801 (2021)
- DOI：10.1103/PhysRevLett.127.216801
- 预印本：https://arxiv.org/abs/2010.08470

这不是 2026 年的新论文。它定义二维开路 flexovoltage：ΔV = φ / R，领头阶与曲率半径成反比。

预印本表 1 的单位是 nV·m：

- 石墨烯：夹持离子项 −0.1134，晶格项 0，合计 −0.1134
- BN：夹持离子项 −0.0381，晶格项 −0.1628，合计 −0.2009

1 nV·m = 10 V·Å，所以上述合计分别约为 −1.134 V·Å 和 −2.009 V·Å。这是未屏蔽的开路电压系数，不是质子势垒。

`computations/audit/dimensional_flexovoltage.py` 与 F87 关口脚本 `h_over_L_springolo_gate.py` 的 φ 预设已按上表合计写入（未屏蔽开路系数）。实验 φ 与 Springolo 表的系统偏差仍待队列 B24 综述；**不等于**现场 SECCM 有效电势。
