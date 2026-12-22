# 新闻与执行佐证 · 07 跳跃机器人动力学与减振

> 关联立项书：[cases/07-Hopping-Dynamics-Damping.md](../cases/07-Hopping-Dynamics-Damping.md)

---

## 执行线进展（2026-12-22，收线批次）

### N-07-01 C-HD1 可调减振 trade-off 首次量化：slack 15 mm 零效率代价换 12–16% 鲁棒
- **日期**：2026-12-22
- **来源**：[hop-damping-sweep](https://github.com/YIMENGLAOSHI/hop-damping-sweep) `tools/hop_damping_sweep.py`
- **一句话事实**：slack=15 mm + c=100/200 组合标称每跳能量损失 <1e-9 J、受扰压缩降 12.0/16.3%；同 c 全程介入（slack=0）直接 NO_TAKEOFF（跳不起来）——Sci Rep 2023「鲁棒性-效率 trade-off」的 1D 量化复现
- **等级**：E4（仿真）
- **对应主张**：brief 第 3 节 tunable damping 主张——量化成立

### N-07-02 20g 冲击谱开源：无阻尼放大 27.5 g，ζ=0.3 降至 21.5 g
- **日期**：2026-12-22
- **来源**：hop-damping-sweep `tools/hop_damping_sweep.py --shock`
- **一句话事实**：SDOF 教科书冲击谱给出传感器安装设计输入；「20g 对 LiDAR 失效阈值」厂商规格缺失（E0），留实物首测建阈
- **等级**：E4 + E0（阈值待测）
- **对应主张**：缺口 G1（冲击阈值）——测量工具就绪

### N-07-03 过阻尼物理边界发现：c=100/200 + slack=0 → NO_TAKEOFF
- **日期**：2026-12-22
- **来源**：hop-damping-sweep `docs/审计方法.md`
- **一句话事实**：全程阻尼在大 c 下杀死跳跃能力（重力下垂无法回位）——固定阻尼在效率和生存间二选一，slack 机制解耦两者；C-HD2 实物验证（~0.5–0.85 万元）就绪
- **等级**：E4
- **对应主张**：方法学输入（01/00 弹性腿设计）
