# Scouting 十赛道优先级矩阵

> 版本：`0.1` · 日期：`2026-12-16` · 表体由 `registry.yaml` 生成，禁止手改

## 维度定义

| 维度 | 含义 | 打分 |
|---|---|---|
| **Impact**（影响） | 战略重要性：国家政策优先级 / 市场规模 / 卡脖子程度 | 1–5（越高越重要） |
| **Feasibility**（可行性） | 团队进入后能多大程度占有位置，而非被巨头覆盖 | 1–5（越高空白越大） |
| **Evidence Gap**（证据空白） | 公开 E2 证据的稀缺度；E0 越多越大 | 1–5（越高越空白） |
| **Score** | `(impact + feasibility + ev_gap) / 3` 取整 | 1–5 |
| **Rank** | 按 Score 降序 | — |

## 排序总表

| Rank | 编号 | 赛道 | 影响 | 可行 | 空白 | Score | 核心理由 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | **固态电池** | 5 | 3 | 4 | **4** | E2 证据最稀缺：厂商只给量产时间表不给良率/寿命；2027 年承诺集体延期，正好可做"量产承诺分级审计" |
| 2 | 16 | **AI 芯片与先进散热** | 5 | 3 | 3 | **4** | 国产 GPU vs NVIDIA 真实性能差距无独立基准；液冷 PUE 也缺开源对比脚本 |
| 3 | 13 | **医学影像设备** | 4 | 3 | 2 | **3** | 联影 uCT Ultima 已上市（E2），但能谱 / 原子序数分离 vs 西门子的统一基准缺 |
| 4 | 09 | **人形机器人关节与灵巧手** | 4 | 4 | 2 | **3** | 灵巧手四小龙有市场但缺统一 benchmark；我们可以做开源评测套件填补空白 |
| 5 | 08 | **半导体设备与先进封装** | 5 | 2 | 3 | **3** | ASML / TSMC "AI 优化光刻"可复现审计；但 G3 供应链缺口大 |
| 6 | 11 | **绿氢电解槽** | 4 | 3 | 2 | **3** | 隆基 vs ITM PEM 的 LCOH 曲线可以做统一审计；现成公开数据多 |
| 7 | 12 | **手术机器人** | 4 | 2 | 2 | **3** | 证据最成熟（E2 占 60%），但国产 vs 达芬奇 Meta-analysis 独立价值 |
| 8 | 14 | **eVTOL** | 4 | 2 | 3 | **3** | 亿航 / Joby / Archer 三家 payload-range 可统一；E2 证据在增加 |
| 9 | 15 | **低轨卫星** | 5 | 1 | 2 | **3** | 战略最重要但 G3 供应链 / 资本缺口大；审计价值 > 开发价值 |
| 10 | 17 | **工业软件 CAE / EDA** | 4 | 3 | 2 | **3** | 华大九天"全球领先"可审计；但 Synopsys 生态壁垒深 |

> 注：原始评分数据在 `registry.yaml` 的 `priority_matrix:` 字段，由 `gen_index.py` 生成本表。

## 地下机器人簇内部排序（参考，不参与 portfolio 矩阵）

| 编号 | 立项 | 核心缺口 | Go/No-Go |
|---|---|---|---|
| 01 | 系留式洞穴测绘跳跃机器人 | G2 集成（跳跃+系留+测绘 三合一） | Go |
| 03 | 2D 激光三维累积与地下 SLAM | G2 集成（无开源地下基准） | Go |
| 04 | 3DGS / NeRF 地下重建产品化 | G2 集成（无 Cave-in-a-Box） | Go |
| 06 | 洞穴通信中继与系留供电 | G2 集成（绳上通信+供电 无实物） | Go |
| 00 | HopTo / Hop-1 洞穴测绘功能 | G4 验证 | Go（Draft） |
| 02 | OFDR 光纤形状传感 | G4 验证（地下场景空白） | Go |
| 07 | 跳跃机器人动力学与减振 | G4 验证（洞穴冲击条件） | Go |
| 05 | 微小型激光雷达与深度相机供应链 | G3 供应链 | Go（R4 审计） |

地下机器人 8 个全部是 Go 档，其中 01/03/04/06 命中 G2 集成缺口（可行性 = 5 级），可以在 portfolio 十赛道之外单独排成一条"垂直簇优先推进"序列。

## 执行建议

1. **Score ≥ 4 的两条**（固态电池 10 / AI 芯片 16）建议作为第一批 S4 进入执行线
   ——**已采纳（2026-12-22）**：执行仓 [`solid-state-audit`](https://github.com/YIMENGLAOSHI/solid-state-audit)
   与 [`ai-compute-audit`](https://github.com/YIMENGLAOSHI/ai-compute-audit) 已建立并启动；
2. **Score = 3 且 G2 集成缺口 ≥ 可行性 4** 的四条（人形 09 / 半导体 08 / 绿氢 11 / 工业软件 17）建议做 R4 审计 + R2 小部件
   ——**全部采纳（2026-12-22）**：09/08 已进入执行线（执行仓 [`humanoid-joint-bench`](https://github.com/YIMENGLAOSHI/humanoid-joint-bench)、
   [`semi-equip-audit`](https://github.com/YIMENGLAOSHI/semi-equip-audit)）；11/17 已进入执行线（执行仓 [`hydrogen-lcoh`](https://github.com/YIMENGLAOSHI/hydrogen-lcoh)、
   [`eda-coverage-audit`](https://github.com/YIMENGLAOSHI/eda-coverage-audit)）；
3. **Score = 3 但 G3 供应链缺口高** 的两条（低轨 15 / 医疗 12）建议只做审计，不做开发
   ——**已采纳（2026-12-22）**：执行仓 [`leo-constellation-audit`](https://github.com/YIMENGLAOSHI/leo-constellation-audit)（万星计划对账）、
   [`surgical-robot-audit`](https://github.com/YIMENGLAOSHI/surgical-robot-audit)（Meta 引擎 + 口径审计）；
   另 **rank 3 的医学影像 13**（R2 统一基准路线）已于 2026-12-22 进入执行线（执行仓 [`medimaging-audit`](https://github.com/YIMENGLAOSHI/medimaging-audit)，
   C-M1 测量链四判据全过；C-M2 等三家设备数据）；
4. 地下机器人 01/03/04/06 建议 **单独排在 portfolio 之前**，因为它们的 G2 集成缺口完全在团队现有能力覆盖内（Crazyflie + LiDAR + 3DGS + 系留绳）。**2026-12-22 更新：03/04/06 已进入执行线**（执行仓 cave-slam-bench / cavegs-audit / cavewire，零硬件阶段完成，等真机机时/点云/样绳）。
5. **2026-12-22 收线批次**：剩余 00/02/05/07 + eVTOL 14 全部进入执行线（执行仓
   [`hopto-audit`](https://github.com/YIMENGLAOSHI/hopto-audit) /
   [`caveofdr-sim`](https://github.com/YIMENGLAOSHI/caveofdr-sim) /
   [`minilidar-supply-audit`](https://github.com/YIMENGLAOSHI/minilidar-supply-audit) /
   [`hop-damping-sweep`](https://github.com/YIMENGLAOSHI/hop-damping-sweep) /
   [`evtol-cost-audit`](https://github.com/YIMENGLAOSHI/evtol-cost-audit)）。
   **至此 19/19 项全部进入执行线**，零硬件证伪阶段全完成；下一步是 19 条外协数据门
   （C-xx2 系列，全部 EXTERNAL_NOT_RUN 待数据/机时/样品）。
