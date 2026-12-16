# 00 · HopTo / Hop-1 洞穴测绘功能

> 编号：00 · 技术：HopTo Hopcopter Hop-1 · 领域：跳跃机器人 · 地下测绘
> 日期：2026-12-16 · 尽调人：战略规划研究员

---

## 1. 问题

洞穴探测和地下测绘需要一种能进入窄通道、跨越碎石带、在 GNSS 拒止环境中自主建图的小型平台。目前商用手持扫描仪进不去狭窄裂缝，常规无人机在坑洼碎石上无法着陆；跳跃+飞行混合构型是公开声称的解，但从"能跳"到"能测绘"之间还有大量未核实现。

## 2. 现有玩家

| 玩家 | 类型 | 公开交付物 | 证据等级 | 备注 |
|---|---|---|---|---|
| HopTo Technology（眺月科技） | 商业公司 | Hopcopter，官网 hopto.tech，ICRA 2025 参展 | E1（官网宣称） + E2（Science Robotics 2024） | Hop-1 型号公开主张但未见独立评测 |
| 香港城市大学 RISLAB | 学术 | Hopcopter 原始论文 | E2 | 2024 年 4 月 Science Robotics 发表 |
| NASA JPL | 研究机构 | Cavehopper 概念（Spelunker 任务） | E2（NTRS 20160010091） | 未造实物 |
| Tersus | 商业公司 | RTK-SLAM 手持扫描仪 | E1（官网） | 地面可用，洞穴需 GNSS 拒止模式 |
| Hesai / 览沃 | 传感器厂商 | JT16 mini LiDAR | E1 | 可作为 Hop-1 挂载候选 |

## 3. 公开主张 vs 已证实证据

| 主张（E1：谁声称什么） | 已证实（E2+：谁在什么条件下证明了） | 证据链接 | 等级 |
|---|---|---|---|
| Hopcopter 能 20g 加速度跳跃、最高 3.6 m | 实验室条件下 Crazyflie + 弹性腿原型 | Science Robotics 2024 | E2 |
| 反作用力状态估算实现连续跳跃闭环 | RISLAB 原始实验 | Science Robotics 2024 | E2 |
| 可搭载相机和 LiDAR 实现 AI 自主导航 | HopTo 官网 | hopto.tech | E1 |
| 可用于洞穴测绘 | HopTo 官网 | hopto.tech | E1 |
| Hop-1 是 Hopcopter 改进型号，为 IROS 2026 准备 | B 站 HopTo 账号标签 | 本地未找到 | E1 |
| Hop-1 测绘功能具体精度/范围 | 未找到 | — | E0 |

> 说明：立项书全部基于公开来源。Hop-1 为 HopTo 待发布型号（B 站标签提及 IROS 2026 计划），测绘规格未公开，统一标 E0。

## 4. 缺口诊断

| 缺口 | 类型 | 严重程度 | 为什么 |
|---|---|---|---|
| Hop-1 测绘功能真实参数未公开 | G1 技术缺口 | 高 | E0 级，连基本规格都没有 |
| 实验室跳跃 ≠ 洞穴内跳跃（粉尘、湿滑、低光、狭窄） | G4 验证缺口 | 高 | E2 仅覆盖实验室地面 |
| LiDAR 挂载选型/供电/振动耦合 | G2 集成缺口 | 中 | E1 官网说"可挂载"但无具体接口 |
| 跳跃着陆后建图漂移校正 | G1 技术缺口 | 中 | SfM 导航相关预印本有讨论，HopTo 未见 |

## 5. 可切入方向

优先做 **R2 适配扩展**：在 Hopcopter 已有 E2 硬件基础上，复现并扩展其反力估计与跳跃-飞行切换控制，同时搭建一个"Hop-1 测绘套件"候选清单（含 Hesai JT16 / 奥比中光 Gemini 345Lg），在仿真 + 室内沙箱中验证 LiDAR 挂载后跳跃稳定性和点云质量，形成 E2 → E4 的本地证据链。

## 6. 第一个验证实验

- **输入**：Hopcopter 开源代码（若可用，E1），或 Crazyflie 硬件，Hesai JT16
- **输出**：室内跳跃 + 旋转 LiDAR 累积 3D 点云快照
- **判据**：10 次连续跳跃后点云配准误差 < 5 cm = E4 通过
- **时长**：2 周
- **资源**：Crazyflie 1 台、JT16 1 台、沙箱 2 m × 1 m

## 7. 风险

| 风险 | 影响 | 概率 | 缓解措施 |
|---|---|---|---|
| Hop-1 硬件拿不到 / 不开放 | 无法 E4 验证 | 中 | 用 Crazyflie 原型替代；同构型 |
| 反力估计在湿滑表面失效 | 跳跃失败 | 中 | 仿真先跑，加摩擦力扰动 |
| LiDAR 振动导致点云严重模糊 | 测绘失败 | 中 | 加减振垫 + 帧筛选 |
| HopTo 有未公开专利边界 | 合规风险 | 低 | 仅做硬件级复现，不开 HopTo 专有接口 |

## 8. 路线判断

- **路线**：R2 适配扩展
- **证据门过了吗**：部分过。核心运动机制 E2；测绘功能 E0。
- **缺口门过了吗**：过。命中 G2（集成）+ G4（洞穴验证）。
- **交付门过了吗**：过。2 周可出 E4 快照。
- **结论**：**Go**，但立项书本身是 Draft 状态，需 Hop-1 规格 E1 补齐后转 Active。

## 9. 来源清单

1. HopTo 官网 https://www.hopto.tech/
2. 眺月科技 HK Tech 300 页面 https://www.cityu.edu.hk/zh-cn/hktech300/start-ups/seed-fund-teams/hopto-technology-co-limited
3. Crazyflie + 弹性腿 Hopcopter 原型（Buch der Synergie 2024）
4. 澎湃新闻 2025 创业报道（王方正：20g 加速度、3.6 m 跳跃）
5. BIKMAN TECH Hopcopter 拆解 https://bikmantech.com/blogs/blogs/hopto-hopcopter-the-jumping-flying-drone-that-flies-8x-longer
6. 本地 frontier-breakthrough 仓库全文检索（HopTo / Hop-1 / Hopcopter）

---

*本立项书由 Scouting 产线 S3 步骤产出。Hop-1 测绘规格未公开，统一标 E0；立项书状态 DRAFT。*
