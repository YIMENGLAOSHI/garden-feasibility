# 02 · OFDR 光纤形状传感

> 编号：02 · 技术：OFDR 光纤形状传感 · 领域：光纤传感 · 形状重建
> 日期：2026-12-16 · 尽调人：战略规划研究员

---

## 1. 问题

地下测绘、洞穴机器人、软机器人、手术机器人都需要一种能在受限空间（小曲率、窄通道、电磁干扰）下精确测量自身或环境形状的传感器。传统 IMU 漂移、相机受光照影响、LiDAR 易受粉尘遮挡。OFDR（Optical Frequency Domain Reflectometry）利用多芯光纤（MCF）内的应变差重建 3D 形状，是近十年最有前途的替代路线之一，但在地下/洞穴场景下的真实精度和鲁棒性未被验证。

## 2. 现有玩家

| 玩家 | 类型 | 公开交付物 | 证据等级 | 备注 |
|---|---|---|---|---|
| Transceryn / 天津大学 | 学术+商业 | twist-compensated OFDR 形状传感 | E2（Li et al. 2025） | 45 μm 空间分辨率，0.61% 最大误差 |
| Liu et al. | 学术（Laser & Photonics Reviews） | MC-OFDR + Monte Carlo 空间分辨率优化 | E2（2025） | 657 μm 分辨率，2D 0.2% / 3D 0.63% 误差 |
| 深圳大学 | 学术 | WFBG 阵列 OFDR 形状传感 | E2 | 飞秒激光写入 MCF |
| 美国 Luna | 商业 | OFDR 仪器 | E1 | 高端仪表级 |
| 美国 Micron Optics | 商业 | FBG 解调仪 | E1 | 非 OFDR，但同类竞争 |
| 上海大学 / 其他 | 学术 | 软机器人光纤形状传感综述 | E2 | 场景覆盖：医疗、软机器人，无地下 |

## 3. 公开主张 vs 已证实证据

| 主张 | 已证实条件 | 等级 | 证据链接 |
|---|---|---|---|
| OFDR 多芯光纤能做 3D 形状重建 | 实验室条件，无扭转 / 小扭转 | E2 | Transceryn 2025（twist compensated） |
| 扭转补偿后精度提升 18x+ | 实验室静态 3D 形状 | E2 | Transceryn 2025 |
| 相位解调方法比互相关方法快 10x | 同硬件下 | E2 | Transceryn 2025 |
| 657 μm 空间分辨率下 3D 误差 0.63% | 静态 3D 形状 | E2 | Liu et al. 2025 |
| 地下/洞穴场景 OFDR 形状传感 | 未找到 | E0 | — |
| 光纤在高温/高粉尘洞穴中长期稳定 | 未找到 | E0 | — |
| OFDR 系统成本 < $5k | 未找到 | E0 | 商用仪表 > $20k |

## 4. 缺口诊断

| 缺口 | 类型 | 严重程度 | 为什么 |
|---|---|---|---|
| 地下/洞穴场景无任何 OFDR 实验数据 | G4 验证缺口 | 高 | 所有 E2 都在实验室 |
| 商用 OFDR 仪器成本过高（> $20k） | G3 供应链缺口 | 中 | 洞穴机器人预算有限 |
| 扭转补偿算法在剧烈扰动（跳跃、冲击）下失效边界 | G1 技术缺口 | 中 | Transceryn 做了动态实验但未到冲击级 |
| 光纤接头/连接器在洞穴环境中的可靠性 | G1 技术缺口 | 低 | 常规工业级光纤可耐受 |

## 5. 可切入方向

**R2 适配扩展**：OFDR 形状传感本身有 E2 支撑，缺少的是"把它装进一台洞穴测绘机器人"这一步。第一阶段做 **"CaveOFDR"**——用一根 10 m 多芯光纤（四芯或七芯）布在洞穴入口到内部 10 m 段，光纤末端挂一个小载荷（相机 + 温度湿度传感器），测量洞穴内部光纤段的 3D 形变 → 反推洞穴几何轮廓。这是一个不需要跳跃机器人就能落地的 G4 验证。

## 6. 第一个验证实验

- **输入**：四芯 MCF 10 m（Thorlabs）+ FBG 解调仪或自研 OFDR（用激光器 + 扫频源）
- **输出**：光纤 3D 形状快照 + 洞穴壁接触点反演
- **判据**：静态 3D 重建误差 < 1% = E2 通过；在真实洞穴入口（如本地可及溶洞）跑 24 h = E4
- **时长**：3 周
- **资源**：Thorlabs MCF × 1 m，扫频激光器（租用 1 周），解调模块（自制或 Luna 低端）

## 7. 风险

| 风险 | 影响 | 概率 | 缓解措施 |
|---|---|---|---|
| 自研 OFDR 解调精度不足 | 无法 E2 复现 | 中 | 先租用 Luna 仪表做基线 |
| 光纤在洞穴里被岩石尖角割断 | 实验中断 | 中 | 采用铠装光纤 |
| 温度变化导致应变漂移 | 形状误差 | 中 | 加温度补偿 FBG |

## 8. 路线判断

- **路线**：R2 适配扩展
- **证据门过了吗**：是。核心形状重建 E2。
- **缺口门过了吗**：是。G4 验证缺口 + G3 供应链缺口。
- **交付门过了吗**：是。3 周可出 E2 快照。
- **结论**：**Go**

## 9. 来源清单

1. Transceryn 2025 · Twist compensated, high accuracy and dynamic fiber optic shape sensing（Li et al.）
2. Liu et al. · Laser & Photonics Reviews 2025 · 3D-Shape Sensing via Monte Carlo-Optimized Spatial Resolution
3. 深圳大学 OFDR shape sensor based on femtosecond-laser-inscribed WFBG array in MCF
4. Luna Innovations OFDR 产品页
5. SPIE 2025 OFDR colonoscope shape sensing
6. IEEE 2024 Fiber Shape Sensing using Single-Core SMF

---

*本立项书由 Scouting 产线 S3 步骤产出。地下场景证据等级 E0，需先 G4 验证。*
