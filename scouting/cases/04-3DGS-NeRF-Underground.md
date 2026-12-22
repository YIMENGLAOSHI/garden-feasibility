# 04 · 3DGS / NeRF 地下重建产品化

> 编号：04 · 技术：3DGS / NeRF Underground Reconstruction Productization · 领域：神经重建 · 地下测绘
> 日期：2026-12-16 · 尽调人：战略规划研究员

---

## 1. 问题

3D Gaussian Splatting（3DGS，2023）和 NeRF 在地上场景重建已商业化，但地下（弱光、粉尘、高动态范围、长走廊低纹理）场景下：采集数据成本高、重建质量不稳定、渲染几何与真实 LiDAR 点云错位。算法层面已有 E2 论文（LiDAR-Anchored 3DGS for Underground、CM-PanoGS 煤矿巷道），但没有一套开箱即用的 Cave-in-a-Box 产品——相机 + LiDAR + 重建 pipeline 一体化。

## 2. 现有玩家

| 玩家 | 类型 | 公开交付物 | 证据等级 | 备注 |
|---|---|---|---|---|
| MDPI Remote Sensing 2025 | 学术 | LiDAR-Anchored & Degradation-Aware 3DGS | E2 | 真实地下场景实验 |
| 中国冶金地质 | 学术 | CM-PanoGS：全景图 + 3DGS 煤矿巷道 | E2 | zgmt.com.cn 公开 |
| Brown U | 学术 | Sterkfontein Caves Dataset | E2 | 低光洞穴基准 |
| 3DGS 原作者 | 学术 | Inria INRIA 开源 3DGS | E2 | 地面场景为主 |
| Nerfstudio | 开源 | 一站式 NeRF/3DGS pipeline | E2 | 地面/室内通用，地下未优化 |
| Tersus / NavVis | 商业 | 手持/推车式 3D 重建 | E1 | 不用 3DGS，用传统点云 |
| 地下机器人公司（ANYbotics/Unitree） | 商业 | 四足 + 测绘传感器包 | E1 | 不内置 3DGS 产品 |

## 3. 公开主张 vs 已证实证据

| 主张 | 已证实条件 | 等级 | 证据链接 |
|---|---|---|---|
| LiDAR-anchored 3DGS 能在真实地下场景重建 | 作者实验的地下场景（具体数量未查） | E2 | MDPI RS 2025 |
| 全景图单张 per 站点可替代数百张普通图 | 煤矿巷道 | E2 | CM-PanoGS |
| 3DGS 渲染质量在地下优于 NeRF | 作者对比 | E2 | MDPI RS 2025 |
| "Cave-in-a-Box" 开箱即用产品 | 未找到 | E0 | — |
| 3DGS 重建后几何与 LiDAR 点云配准误差 < 10 cm | 未找到 | E0 | — |
| 弱光洞穴场景下 3DGS 成功案例 > 3 个真实洞穴 | 未找到 | E0 | — |
| 重建后渲染能做虚拟漫游 | 地面场景有，地下 E0 | E2 + E0 | 3DGS 原论文 |

## 4. 缺口诊断

| 缺口 | 类型 | 严重程度 | 为什么 |
|---|---|---|---|
| 端到端开源 pipeline（采集 → LiDAR 锚定 → 3DGS → 导出） | G2 集成缺口 | 高 | 各部件分散在不同 repo，无人整合 |
| 弱光洞穴的几何/纹理/光照退化基准数据集 | G2 集成缺口 | 中 | 只有 Sterkfontein 一个 |
| 3DGS 渲染几何 vs LiDAR 真实几何的定量审计 | G1 技术缺口 | 中 | 论文只展示视觉 |
| 重建速度（实时 / 近实时） | G1 技术缺口 | 低 | 已有 Splatting 实时路线 |

## 5. 可切入方向

**R2 适配扩展**：做一套 **"CaveGS"** 端到端 pipeline：
1. 输入：手持相机（多视角 + 全景）+ 低成本 3D LiDAR（Velodyne VLP-16 或 Hesai JT16 俯仰累积 3D）
2. 预处理：LiDAR-anchored 初值初始化 Gaussian；动态光照补偿
3. 重建：基于 Nerfstudio 的 3DGS pipeline，加入 LiDAR 位置固定约束
4. 审计：LiDAR vs 3DGS 几何配准误差量化（输出一份 `audit.json`）
5. 导出：gaussian.ply + mesh.ply + GLB

第一个真实洞穴（例如 Sterkfontein dataset）跑通 = E2；本地可及洞穴跑一遍 = E4。

## 6. 第一个验证实验

- **输入**：Sterkfontein Caves Dataset（Brown U 公开）+ 本地自制手持采集包（Insta360 One RS + Hesai JT16）
- **输出**：3DGS 重建结果 + LiDAR 配准误差 JSON
- **判据**：几何配准误差 < 10 cm = E2 通过；本地 20 m 洞穴跑一遍 = E4
- **时长**：3 周
- **资源**：Insta360 One RS × 1、JT16 × 1、GPU（RTX 4090）× 1

## 7. 风险

| 风险 | 影响 | 概率 | 缓解措施 |
|---|---|---|---|
| 弱光洞穴 3DGS 纹理严重失真 | 渲染失败 | 中 | 加主动光照（LED 环）；仅保证几何 |
| LiDAR 和 3DGS 几何对齐不准 | 审计失败 | 中 | 用 LiDAR 锚定 Gaussian 位置 |
| 长走廊低纹理导致相机位姿漂移 | 3DGS 退化 | 中 | LiDAR 同时做 SLAM 约束 |

## 8. 路线判断

- **路线**：R2 适配扩展
- **证据门过了吗**：是。3DGS + LiDAR 锚定有 E2。
- **缺口门过了吗**：是。G2 集成缺口为主。
- **交付门过了吗**：是。3 周可出 E2 + E4。
- **结论**：**Go**

## 9. 来源清单

1. MDPI Remote Sensing 2025 · LiDAR-Anchored and Degradation-Aware 3DGS
2. 中国冶金地质 · CM-PanoGS：煤矿巷道全景图-3DGS
3. Brown U · Sterkfontein Caves Dataset（2024）
4. Inria · 3D Gaussian Splatting 原论文与开源
5. Nerfstudio · 开源 pipeline
6. GPS World · Tersus RTK-SLAM handheld（对比）

---

*本立项书由 Scouting 产线 S3 步骤产出。*


---

## 执行线更新（2026-12-22）

**执行仓**：[`cavegs-audit`](https://github.com/YIMENGLAOSHI/cavegs-audit) 已推送。

「配准误差 <10 cm」变成可机判三判据：J1 Chamfer<0.10 / J2 p95<0.15 / J3 内点率≥0.85。
负对照四项全部正确（noise PASS；drift/dust/outlier FAIL）。
Cave-in-a-Box 五环协议就绪（缺一环 E0 不入榜）。

方法论发现：轴向平移在圆柱隧道上不能当负对照（表面距不敏感）——必须径向偏移。

**状态**：审计器+协议就绪，等真实点云数据（厂商/自采）。
