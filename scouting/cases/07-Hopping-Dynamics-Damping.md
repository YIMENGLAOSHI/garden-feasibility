# 07 · 跳跃机器人动力学与减振

> 编号：07 · 技术：Hopping Robot Dynamics & Vibration Damping · 领域：动力学 · 机器人控制
> 日期：2026-12-16 · 尽调人：战略规划研究员

---

## 1. 问题

跳跃机器人的三个核心动力学问题：**起跳后姿态控制、着陆冲击抑制、连续跳跃稳定性**。Hopcopter 用反作用力状态估算解了连续跳跃闭环（E2），SLIP 模型解释了被动稳定性（E2），Sci Rep 2023 给出了减振-鲁棒性 trade-off（E2）。但这些成果没有被系统地用到"跳跃机器人 + 洞穴场景"组合里——洞穴有湿滑碎石、不规则地面、狭窄空间，冲击和不稳定都比实验室严重一个量级。

## 2. 现有玩家

| 玩家 | 类型 | 公开交付物 | 证据等级 | 备注 |
|---|---|---|---|---|
| HopTo / CityU RISLAB | 学术+商业 | Hopcopter 反作用力姿态估计 | E2（Sci Robotics 2024） | 实验室地面 |
| Frontiers Robotics 2024 | 学术 | 气动 SLIP 模型双足跳跃 | E2 | 受控环境 |
| Sci Rep 2023 | 学术 | Slack-based tunable damping | E2 | 六连杆腿机器人，开放环控制 |
| 西北工业大学 2025 | 学术 | 磁流变关节单足机器人 | E2 | 实验室 |
| Nature 2023 | 学术 | Tunable damping 鲁棒性-效率 trade-off | E2 | Sci Rep 同第二作者 |
| IEEE 2024 | 学术 | Biped Robot Shock Absorption Design Research | E2 | ADRC + 弹簧 |
| 贤集网 2025 | 新闻 | 单目 SfM 跳跃机器人导航 | E1 | 实验室，洞穴 E0 |

## 3. 公开主张 vs 已证实证据

| 主张 | 已证实条件 | 等级 | 证据链接 |
|---|---|---|---|
| SLIP 模型可解释单腿跳跃被动稳定性 | 受控环境 | E2 | 多篇经典 |
| Hopcopter 反力姿态估计实现连续跳跃 | 实验室水平地面 | E2 | Sci Robotics 2024 |
| Tunable damping（slack）实现鲁棒性-效率 trade-off | 开放环、受控扰动 | E2 | Sci Rep 2023 |
| SLIP + tunable damping + 反力估计 → 洞穴跳跃 | 未找到 | E0 | — |
| 3D 洞穴碎石地面连续跳跃 > 100 次成功率 | 未找到 | E0 | Hopcopter 未披露 |
| 跳跃着陆后 LiDAR 点云配准漂移校正 | 未找到 | E0 | — |
| 20g 加速度跳跃对机载 LiDAR 的影响阈值 | 未找到 | E0 | — |

## 4. 缺口诊断

| 缺口 | 类型 | 严重程度 | 为什么 |
|---|---|---|---|
| SLIP + 反力估计 + 可调减振在洞穴碎石场景的联合仿真/实物验证 | G4 验证缺口 | 高 | 各算法 E2，但场景 E0 |
| 20g 跳跃加速度对传感器（LiDAR / IMU / OFDR）的冲击阈值 | G1 技术缺口 | 中 | 厂商规格书没写跳跃场景 |
| 跳跃着陆后里程计漂移校正算法 | G1 技术缺口 | 中 | IMU 在冲击下饱和，LiDAR 配准退化 |
| 湿滑岩石表面的动态摩擦力模型 | G1 技术缺口 | 低 | 已有摩擦系数数据 |

## 5. 可切入方向

**R1 纯复现 + 扩展**：先复现 Hopcopter 反力姿态估计（E2），用 Crazyflie + 弹性腿原型，做两个扩展：

1. **加 slack damper**：参考 Sci Rep 2023，在弹性腿上加一个可调松弛阻尼器，测不同 slack 值下跳跃高度、连续跳次数、对扰动（突然变地面高度 + 加湿滑材料）的鲁棒性
2. **加冲击测试**：在腿顶部挂一个 Hesai JT16（模拟 cave robot 载荷），测 20g 冲击后 LiDAR 点云质量保留率

这两项实验都是 E2 → E4 的阶梯，产出一个开源参数 sweep 工具（`hop_damping_sweep.py`）供其他洞穴机器人团队使用。

## 6. 第一个验证实验

- **输入**：Crazyflie × 1 + 3D 打印弹性腿 × 1 + slack damper（自制）+ 湿滑沙箱 + Hesai JT16
- **输出**：不同 slack 值下的跳跃高度 / 连续跳次数 / 扰动鲁棒性曲线 + LiDAR 冲击后点云质量
- **判据**：仿真 sweep 完成 = E2；实物跑 100 次连续跳跃成功率 ≥ 90% = E4
- **时长**：3 周
- **资源**：Crazyflie × 1、3D 打印腿 × 1、JT16 × 1、沙箱 + 湿滑材料

## 7. 风险

| 风险 | 影响 | 概率 | 缓解措施 |
|---|---|---|---|
| Hopcopter 反力估计实现细节 E0 | 无法 E2 复现 | 中 | 从 Crazyflie 开始重写；HopTo 专利边界关注 |
| 20g 冲击下 LiDAR 永久损坏 | 硬件损失 | 中 | 先加软垫 + 跌落保护 |
| slack damper 制造精度不足 | 参数 sweep 不准 | 低 | 用精密弹簧参数化实现 |

## 8. 路线判断

- **路线**：R1 纯复现 + R2 扩展（混合）
- **证据门过了吗**：是。Hopcopter E2；slack damping E2。
- **缺口门过了吗**：是。G4 验证缺口为主。
- **交付门过了吗**：是。3 周可出仿真 + 实物数据。
- **结论**：**Go**

## 9. 来源清单

1. Hopcopter · Science Robotics 2024（HopTo / CityU RISLAB）
2. Sci Rep 2023 · Slack-based tunable damping leads to a trade-off between robustness and efficiency
3. Frontiers Robotics 2024 · Design and sequential jumping experimental validation of SLIP musculoskeletal biped
4. 西北工业大学 2025 · 磁流变关节单足机器人设计与跳跃性能研究
5. IEEE 2024 · Design Research on Shock Absorption in Biped Robots
6. arXiv:2507.21553 · Swarm-SLAM（对比：跳跃 + SLAM）
7. 贤集网 2025 · 基于 SfM 的跳跃探测机器人单目导航系统

---

*本立项书由 Scouting 产线 S3 步骤产出。核心技术 E2，洞穴场景 E0。*
