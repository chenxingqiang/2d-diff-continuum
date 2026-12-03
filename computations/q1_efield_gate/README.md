# q1_efield_gate

这是问题一电场关口的脚本骨架，不是可运行的生产流程。

`run_gate.py` 只保留接口占位：

- 从文件路径读取 AFM 褫袋形貌 / 几何
- 构建供 DFT 使用的二维超胞 / 真空胞
- VASP 与 Quantum ESPRESSO 的输入及调用链占位（INCAR / POSCAR 或 QE 输入，另有作业提交钩子）
- 质子路径 / NEB 搜索接口
- 电场评估钩子

通过 / 不通过看的是实际、较缓褫袋几何上的局域电场强度。骨架不假定某台机器或某个集群上已经安装特定二进制，也不写出数值结果。占位函数会抛出 `NotImplementedError`。

`requirements.txt` 不列出第三方包。运行骨架只需要 Python 3 标准库。
