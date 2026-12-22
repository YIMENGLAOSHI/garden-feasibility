# 03 · 2D 激光三维累积与地下 SLAM

> 编号：03 · 技术：2D LiDAR 3D Accumulation + Underground SLAM · 领域：激光雷达 · SLAM · 地下
> 日期：2026-12-16 · 尽调人：战略规划研究员

---

## 1. 问题

地下测绘中，3D LiDAR 通常重量大、成本高、功耗高，跳跃机器人带不动。但一台便宜的 2D 激光雷达（如 Velodyne VLP-16 或国产 32 线甚至 16 线）安装在一个旋转/俯仰机构上，每扫一圈就累积出 3D 点云。这个思路早有论文，但地下（无 GNSS、粉尘、低纹理长走廊）场景下的 2D→3D 累积 + SLAM 融合未见系统开源实现。

## 2. 现有玩家

| 玩家 | 类型 | 公开交付物 | 证据等级 | 备注 |
|---|---|---|---|---|
| BGRIMM（北京矿冶） | 学术+工业 | Eq-LIO-AGICP 等变滤波器矿山 SLAM | E2（2025） | LiDAR-IMU 紧耦合，矿山场景 |
| IEEE 2024 | 学术 | LG-SLAM: LiDAR Graph-SLAM | E2 | 地下矿到办公室自适应 |
| Swarm-SLAM（Lajoie & Beltrame） | 学术 | 去中心化多机器人地下 SLAM | E2（arXiv:2507.21553） | DARPA SubT 数据集 |
| DARPA SubT 参赛队 | 竞赛 | 多地下 SLAM 系统 | E2 | 无跳跃+2D 旋转 LiDAR 组合 |
| Tersus | 商业 | RTK-SLAM 手持扫描仪 | E1 | 地面/室内 SLAM 已商业化 |
| Velodyne / Hesai / 览沃 | 传感器 | VLP-16 / JT16 等 | E1 | 2D/3D LiDAR 硬件 |
| LeGO-LOAM / LIO-SAM | 开源 | 经典 LiDAR SLAM | E2 | 地面场景通用 |

## 3. 公开主张 vs 已证实证据

| 主张 | 已证实条件 | 等级 | 证据链接 |
|---|---|---|---|
| 2D LiDAR + 旋转机构可生成 3D 点云 | 实验室条件 | E2 | 多篇已有文献 |
| LiDAR SLAM 地下可用 | DARPA SubT 隧道/洞穴 | E2 | Eq-LIO-AGICP / LG-SLAM / Swarm-SLAM |
| 2D 旋转 LiDAR + SLAM 在地下的开源方案 | 未找到 | E0 | LeGO-LOAM 默认假设 3D 激光 |
| 16 线 LiDAR 在粉尘洞穴中的可靠性 | 未找到 | E0 | — |
| 跳跃机器人上的 LiDAR SLAM 漂移校正 | Hopcopter 未做 | E0 | — |
| LiDAR 点云与 IMU、视觉紧耦合在地下的定位精度 < 5 cm | 矿山场景（非洞穴） | E2 | Eq-LIO-AGICP |

## 4. 缺口诊断

| 缺口 | 类型 | 严重程度 | 为什么 |
|---|---|---|---|
| 2D→3D 累积 + SLAM 的开源地下基准 | G2 集成缺口 | 高 | 各算法 E2，但没有端到端实现 |
| 跳跃/冲击条件下 SLAM 里程计漂移 | G1 技术缺口 | 中 | IMU 在高 g 冲击下饱和；LiDAR 点云配准失败 |
| 粉尘对 LiDAR 点云的影响建模 | G1 技术缺口 | 低 | 矿山场景有一定研究 |
| 2D 旋转机构的振动控制 | G1 技术缺口 | 低 | 常规云台可做 |

## 5. 可切入方向

**R2 适配扩展**：在 LeGO-LOAM / LIO-SAM 基础上，写一个 `scan_accumulate_2d_to_3d` 节点，把 2D LiDAR + 旋转编码器输出累积成 3D 虚拟扫描帧。然后用 Eq-LIO-AGICP 式的等变滤波器做紧耦合 IMU。先在 DARPA SubT Tunnel 数据集上做离线仿真，再在本地手持 + 旋转机构做 E4 验证。这个方向同时还能产出一个给 cave robot 社区用的开源基线。

## 6. 第一个验证实验

- **输入**：Hesai JT16（16 线 LiDAR）+ 俯仰云台（自制）+ BMI088 IMU + DARPA SubT Tunnel 数据集
- **输出**：3D 点云 + SLAM 轨迹
- **判据**：轨迹误差 < 0.5 m / 100 m = E2 通过；在本地 30 m 长隧道或人工沙箱洞穴跑一遍 = E4
- **时长**：2 周
- **资源**：JT16 × 1、云台 × 1、树莓派/工控机 × 1

## 7. 风险

| 风险 | 影响 | 概率 | 缓解措施 |
|---|---|---|---|
| 16 线 LiDAR 在低纹理长走廊退化 | SLAM 漂移 | 高 | 加视觉特征（ORB-SLAM）或 IMU 紧耦合 |
| 云台振动导致累积点云模糊 | 3D 重建失败 | 中 | 加减振；仅旋转稳定帧 |
| 粉尘导致 LiDAR 点云大量噪点 | 配准失败 | 中 | 加自适应 RANSAC 阈值 |

## 8. 路线判断

- **路线**：R2 适配扩展
- **证据门过了吗**：是。各部件分别 E2。
- **缺口门过了吗**：是。G2 集成缺口为主。
- **交付门过了吗**：是。2 周可出 E2 仿真 + E4 本地快照。
- **结论**：**Go**

## 9. 来源清单

1. BGRIMM 2025 · Eq-LIO-AGICP（基于等变滤波器的矿山地下 SLAM）
2. IEEE 2024 · LG-SLAM: LiDAR Graph-SLAM
3. arXiv:2507.21553 · Swarm-SLAM 地下多机器人
4. ISPRS 2024 · Underground Coal Mine LiDAR SLAM Dynamic Feature Extraction
5. DARPA SubT Challenge 数据集和技术报告
6. LeGO-LOAM / LIO-SAM 开源仓库

---

*本立项书由 Scouting 产线 S3 步骤产出。*


---

## 执行线更新（2026-12-22）

**执行仓**：[`cave-slam-bench`](https://github.com/YIMENGLAOSHI/cave-slam-bench) 已推送。

| 格子 | ATE/100 m | 完整度 | J1 | J2 |
|---|---:|---:|:--:|:--:|
| 有特征·旋转 | 3.98 | 0.730 | ❌ | ✅ |
| 无特征·旋转 | 48.33 | 0.775 | ❌ | ✅ |

- **C1 成立**：特征 12× 优于退化——沿轴可观测性来自非平移不变地标
- **C2 成立**：旋转累积 0.24→0.73
- **J1 否定**：最小 CSM（无回环）达不到 0.5 m/100 m → 真机需完整 SLAM 栈
- 外协五件套就绪（预注册 J1–J4 + `analyze_slam.py` + 预算【未询价】）
- 调参史 12 条测量假象修复见 `docs/RESULTS.md`（阈值未挪）

**状态**：零硬件阶段完成，等真机机时。
