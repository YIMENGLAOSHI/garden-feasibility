# 18 · 流动拓扑存储（Flow Topological Storage）

> 编号：18 · 技术：流动拓扑存储 · 领域：拓扑编码 · 物理不可克隆 · 非固态存储
> 日期：2026-12-22 · 尽调人：research-os 流水线（S0–S6）
> 状态：RUNNING · 证据等级：E4（本地数值实验） · 路线：R3 · 缺口：G2

---

## 0. 本仓条目与外部仓的关系

本文件是 `garden-feasibility` 的**立项指针**，完整立项书、预注册、实验代码与结果在独立项目仓：

- 项目仓：https://github.com/YIMENGLAOSHI/flow-topological-storage
- 元流程仓（research-os）：https://github.com/YIMENGLAOSHI/research-os
- 完整立项书：https://github.com/YIMENGLAOSHI/flow-topological-storage/blob/main/docs/立项说明书.md
- C-1 实测结果：https://github.com/YIMENGLAOSHI/flow-topological-storage/blob/main/experiments/C1_谱唯一码本/RESULTS.md

## 1. 问题（Problem）

需要一种可随载体运输、局域抽取难破坏、读出必扰动的信息标识物。固态介质的比特绑定在晶格位置，无法流动，且可读不扰动、可复制。已有量子存储器定位是缓冲器（一台一个模式），不做大容量；DNA 冷归档密度高但不可运输、不可克隆意义弱。这个场景没有现成产品。

## 2. 田忌赛马定位

三选一中只取**特殊优势**，明确牺牲容量与成本：不跟硬盘比容量、不跟 DNA 比密度、不跟量子存储器比保真，只做固态原理上做不到的三件事——可流动、局域抽取难破坏、读出必扰动。

## 3. 理论锚定与边界

机制链：TOE 因果网络 → 图拉普拉斯谱（全局量）→ 整数拓扑不变量 → 全息码 subregion duality。
关系标记为 `STRUCTURAL_ANALOGY`，不是从 TOE 推导出气态存储；`α⁻¹=137` 是占位定义，不作为前提。

## 4. 证据分级

| 主张 | 来源 | 等级 |
|---|---|---|
| 谱指纹 + 度序列区分 n≤6 全部非同构图 | 本地全枚举 33,867 图 | E4 |
| 简并码本 1 bit 单元抗 2/6 原子丢失保持率 96.79% | 本地数值实验 | E4 |
| 中性原子阵列可重构几何 | 公开论文 | E2 |
| 真实平台抗抽取保持率 | 未测 | E0（EXTERNAL_NOT_RUN） |

## 5. 缺口诊断

| 缺口 | 类型 | 严重程度 |
|---|---|---|
| 精确谱指纹不抗 30% 抽取（实测仅 1.45%） | G1 | 高（已改简并码本） |
| 经典图模型到真实原子平台的映射无人串起 | G2 | 高 |
| 真实平台验证缺失 | G4 | 高（需外协） |

## 6. 四门评审（2026-12-22）

| 门 | 结果 |
|---|---|
| 证据门 | PASS |
| 缺口门 | PASS（G2/G4，G1 有已执行路径） |
| 猜想门 | PASS（C-001 有定量证伪条件） |
| 交付门 | PASS（零硬件 10 秒出 E4） |

结论：GO → 已执行 S5–S6，进入 S7 外协待办。

## 7. 来源清单

1. https://github.com/YIMENGLAOSHI/research-os/blob/main/METHOD.md
2. https://github.com/YIMENGLAOSHI/flow-topological-storage/blob/main/docs/立项说明书.md
3. https://github.com/YIMENGLAOSHI/flow-topological-storage/blob/main/experiments/C1_谱唯一码本/RESULTS.md
4. `scouting/news/18-flow-topological-storage.md`（本仓证据清单）

---

*本条目由 research-os 流水线 S9 回流写入；表体由 gen_index.py 从 registry.yaml 生成，禁止手改。*
