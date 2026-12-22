# 01 · 系留式洞穴测绘跳跃机器人

> 编号：01 · 技术：Tethered Cave Hopper · 领域：跳跃机器人 · 地下探测
> 日期：2026-12-16 · 尽调人：战略规划研究员

---

## 1. 问题

行星洞穴（月球熔岩管、火星 lava tube）和地面岩溶洞穴共同面临一个硬约束：入口窄、内部碎石、通信断、供电难。NASA JPL Spelunker 概念提出"Livewire + Cavehopper"组合，但 Livewire（系留探测）和 Cavehopper（跳跃机器人）至今没有任何实物原型把两者做进一台机器。把系留、跳跃、测绘三合一，能让一台机器人既进得深入、又撤得出安全、还能边进边测。

## 2. 现有玩家

| 玩家 | 类型 | 公开交付物 | 证据等级 | 备注 |
|---|---|---|---|---|
| NASA JPL | 研究机构 | Axel rover（系留攀降） + Cavehopper 概念 | E2（NTRS 20160010091） | Cavehopper 未造；Axel 是攀降不是跳跃 |
| OLYMPUS 项目 | 学术（arXiv） | 跳跃腿机器人火星 lava tube 概念 | E2（arXiv:2310.14876） | 概念设计，未造 |
| HopTo Technology | 商业 | Hopcopter 跳跃-飞行混合 | E2（Sci Robotics 2024） | 无系留、无洞穴测绘 |
| SpeleoMesh | 业余/学术 | UHF 洞穴通信试验 | E2（Tuglow 2025 试验报告） | 通信是重点，不是跳跃平台 |
| MST Global | 商业 | AXON Power 地下供电 | E1（官网） | 地面供电，不是系随身携带 |
| DARPA SubT | 竞赛 | 多地下机器人竞赛 | E2 | 无跳跃参赛作品（多为四足/轮式） |

## 3. 公开主张 vs 已证实证据

| 主张（E1/E2） | 已证实条件 | 等级 | 证据链接 |
|---|---|---|---|
| 系留供电能让洞穴机器人获得无限续航 | DARPA SubT 系留队、MST AXON | E1+E2 | DARPA SubT 报告 |
| 跳跃+轮式混合构型在碎石面上优于纯轮式 | Cavehopper 概念 + OLYMPUS 仿真 | E2 | NTRS 20160010091 |
| Hopcopter 弹性腿实现连续跳跃 | 实验室地面 | E2 | Sci Robotics 2024 |
| 跳跃 + 系留 + LiDAR 组合进真实洞穴 | 未找到 | E0 | — |
| 系留绳同时做通信中继 | SpeleoMesh 试验 | E2 | Tuglow 2025 |
| 系留绳承重 < 1 kg 且能承重机器人重量 | 未找到明确规格 | E0 | — |

## 4. 缺口诊断

| 缺口 | 类型 | 严重程度 | 为什么 |
|---|---|---|---|
| 三合一（跳跃+系留+测绘）无任何实物 | G2 集成缺口 | 高 | 各部件分别有 E2，但无人串起 |
| 系留绳与跳跃的动力学耦合未被建模 | G1 技术缺口 | 高 | 绳体在跳跃中会产生摆振，可能绊倒或能量损失 |
| 洞穴内 LiDAR 点云 + 跳跃里程计的融合精度 | G1 技术缺口 | 中 | SLAM 在剧烈跳跃下漂移显著 |
| 系留绳自动收放机构的可靠性 | G1 技术缺口 | 中 | 收放不及时会导致坠井或卡绳 |

## 5. 可切入方向

**R3 原生建造**：这是一个真正的空白。第一个原型应是 **"HopTether"**——基于 Hopcopter 弹性腿机制，加装一个微型系留绳卷轴（≤200 g），绳末端系在一个地面锚点。跳跃方向始终背离锚点，绳长自动随绳倾角调节。测绘用一个旋转 2D LiDAR 累积 3D 点云。先在仿真 + 沙箱中验证：绳摆振 < 15°、3D 重建误差 < 10 cm。

## 6. 第一个验证实验

- **输入**：Crazyflie + 弹性腿原型（复现 Hopcopter）、100 m Dyneema 系留绳、Hesai JT16
- **输出**：沙箱内 10 次跳跃的 LiDAR 累积 3D 点云 + 绳倾角曲线
- **判据**：绳摆振 < 15°、重建误差 < 10 cm = E2 通过；在此基础上加洞穴场景光照/粉尘 = E4
- **时长**：4 周
- **资源**：Crazyflie × 1、JT16 × 1、绳卷轴 × 1、沙箱 3 m × 2 m

## 7. 风险

| 风险 | 影响 | 概率 | 缓解措施 |
|---|---|---|---|
| 系留绳摆振超过 15° 导致跳跃失效 | 核心功能失败 | 中 | 仿真先跑参数空间；绳体加减振阻尼 |
| 系留绳被岩石尖角割断 | 机器人坠落 | 低 | 采用凯夫拉包覆 Dyneema；地面锚点做快速释放 |
| 跳跃时 LiDAR 振动导致点云无法配准 | 测绘失败 | 中 | 加被动减振；帧筛选（仅着陆后稳定帧） |
| 洞穴场景通信断连 | 地面不可控 | 高 | 系留绳同时承载 UHF 通信（SpeleoMesh 方案） |

## 8. 路线判断

- **路线**：R3 原生建造
- **证据门过了吗**：是。各部件分别 E2，组合 E0。
- **缺口门过了吗**：是。核心 G2 集成缺口，3 个 G1 技术缺口有 E2 基础可走。
- **交付门过了吗**：是。4 周可出沙箱 E2 快照。
- **结论**：**Go**

## 9. 来源清单

1. NASA NTRS 20160010091 · Technologies Enabling Exploration of Skylights, Lava Tubes and Caves
2. arXiv:2310.14876 · Martian Lava Tube Exploration Using Jumping Legged Robots
3. Hopcopter · Science Robotics 2024（HopTo / CityU RISLAB）
4. SpeleoMesh Tuglow Trial 2025 https://daneevans.github.io/SpeleoMesh/
5. MST Global underground AXON Power https://mstglobal.com/technology/network-infrastructure/
6. DARPA SubT Challenge 官方报告

---

*本立项书由 Scouting 产线 S3 步骤产出，证据等级 E2（各部件），组合 E0。*

---

## 执行线更新（2026-12-22 · 第二批候选，文档修正）

**状态：DRAFT → RUNNING（文档修正完成，硬件验证排队第三批）。** 新证据 N-01-09～13
（见 `news/01-tethered-cave-hopper.md`）要求修正原立项书宣称：

1. **第 1/2 节修正**：原"跳跃+系留+测绘三合一无任何实物"→ 修正为
   "系留+测绘已 E2（N-01-09，Science Robotics 2025，235m 实地 3D 图）、跳跃已 E2（Hopcopter）、
   悬停+光纤系留+SLAM 已进入 funded 概念（N-01-11，NASA NIAC LUX），
   **跳跃-系留动力学耦合仍 E0**"——差异点收窄为「跳跃-系留耦合」。
2. **风险表新增**：禁止宣称"首次系留洞穴机器人"（会被 N-01-09 覆盖）；
   改为"首次跳跃-系留耦合验证"。
3. **对照新增**：与 N-01-09 绳降漫游车方案做同任务对比（碎石/落差通过性）——可发表增量。
4. **维持判据**：绳摆振 <15°、重建误差 <10cm；4 周沙箱 E2（资源：Crazyflie + JT16 + 绳卷轴）。
