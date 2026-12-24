# N1 24 条线可行性评分矩阵 · 千界花园（N 系）


> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `Markdown` · 最近推送 2026-12-25 · 提交历史见 [commits](https://github.com/YIMENGLAOSHI/garden-feasibility/commits/main) · **千界花园 N1 系**
> 🏠 [账户主页](https://github.com/YIMENGLAOSHI) ｜ 🗂 [全目录 garden-index](https://github.com/YIMENGLAOSHI/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/YIMENGLAOSHI/garden-registry)

回答「这 24 条线哪些真正可行、哪些是空架子」——用五维结构化评分矩阵替代直觉判断。

---

## 仓库档案

| 项 | 值 |
|---|---|
| 一句话定位 | 24 条线可行性评分矩阵 |
| 所属体系 | 千界花园 N1 系 |
| 主语言 | Markdown（GitHub 语言统计未检出） |
| 提交 / 最近推送 | 25 次提交 / 2026-12-15 |
| 当前状态 | 🟢 活跃 |
| 根目录内容 | `LICENSE` `NOTICE.md` `SECURITY.md` `docs/` `ledger/` `patents/` `templates/` |

> 本仓公开的是**方法、模板与可核对记录**，不是既成结论。判定与数字以带锚点的 `docs/` / `ledger/` 记录为准；未经外部复核的主张一律默认 **Suspended**，编译或自检通过不等于语义正确。

**花园运营层**：[状态登记](https://github.com/YIMENGLAOSHI/garden-registry) · [证据链（已归档→registry）](https://github.com/YIMENGLAOSHI/garden-registry) · [自我审计（已归档→registry）](https://github.com/YIMENGLAOSHI/garden-registry) · [总索引](https://github.com/YIMENGLAOSHI/garden-index)

## 状态与许可

- **状态**：🟢 活跃 —— GitHub `archived=false`，默认分支 `main`。上表「提交 / 最近推送」是 2026-12-15 的快照，之后每次提交都会改变它。
- **许可**：双许可，以 [LICENSE](LICENSE) 为准 —— 文档与模板（README、`docs/`、`templates/` 等）**CC BY 4.0**；源代码、脚本与测试等代码内容 **MIT**（本仓当前没有代码文件）。GitHub 许可证识别结果为 Other（自定义双许可文本），不是单一 SPDX 许可证。
- **归属与安全**：体系归属与署名见 [NOTICE.md](NOTICE.md)；漏洞请按 [SECURITY.md](SECURITY.md) 私下报告，不要开公开 issue。

## 目录说明

| 目录 | 用途 |
|---|---|
| `docs/` | 可行性评分矩阵（评分维度/矩阵/分级汇总）、立项说明书、数据纪律、复用矩阵、结项前置清单 |
| `templates/` | 预注册模板、阶段门评审表 |
| `ledger/` | 追加式台账：每条判定的五态结论与原始文件哈希，只追加不改写（当前仅表头，无判定行） |
| `patents/` | 专利判定说明（不立/模板/草案） |

> 口径提示：`docs/可行性评分矩阵.md` 的「评分矩阵」当前列出 26 条线（G0–M3），与本仓标题及 `docs/立项说明书.md` 的「24 条线」不一致；本次只改 README，未改 `docs/`，引用时请以矩阵实际行数为准。

## 复现命令

```bash
# 语法与结构自检（与 CI 一致）
python3 -m compileall -q .

# 评分矩阵结构自检（与 CI 的 scoring matrix integrity 步骤一致）
python3 - <<'PY'
text = open("docs/可行性评分矩阵.md", encoding="utf-8").read()
for sec in ("## 评分维度", "## 评分矩阵", "## 分级汇总"):
    assert sec in text, "missing %s" % sec
print("scoring matrix OK")
PY

# 台账校验（与 CI 的 ledger validation 步骤一致）
python3 - <<'PY'
import csv
rows = list(csv.reader(open("ledger/ledger.csv", encoding="utf-8")))
need = ["record_id","date","project","batch","research_phase","operator",
        "prereg_commit","raw_file","raw_sha256","verdict","notes"]
miss = [c for c in need if c not in rows[0]]
assert not miss, "missing %s" % miss
i = rows[0].index("verdict"); ip = rows[0].index("research_phase")
for r in rows[1:]:
    assert len(r) == len(rows[0]), "row length mismatch"
    assert r[i] in ("通过","未通过","跳过","受阻","未运行"), r
    assert r[ip] in ("Exploratory","Confirmatory"), r
print("ledger OK (%d rows)" % (len(rows)-1))
PY
```

已在本机（Linux，Python 3.13）跑通：输出 `scoring matrix OK` 与 `ledger OK (0 rows)`（台账当前无判定行）。CI 另有 structure 一步，见 `.github/workflows/ci.yml`。

## Scouting · 技术尽调产线

> 给现有科技找方向、找缺点——一条可复用的立项前尽调流水线。表体由 `scouting/gen_index.py` 从 `scouting/registry.yaml` 生成，禁止手改；改条目必须改 `registry.yaml` 后重跑脚本。

### 入口

| 文件 | 说明 |
|---|---|
| [方法论](scouting/METHOD.md) | 证据分级 E0–E4、主张-证据矩阵、缺口分类 G1–G4、路线判断 R1–R4、三门评审门、S1–S6 流水线 |
| [立项书模板](scouting/TEMPLATE.md) | 九节单页模板 |
| [项目登记](scouting/registry.yaml) | 机器可读登记（编号 / 技术 / 领域 / 状态 / 证据 / 路线 / 缺口 / 报告链接 / 优先级矩阵 / 垂直簇分组） |
| [生成脚本](scouting/gen_index.py) | 从 `registry.yaml` 生成 README 索引表 + portfolio 优先级表；`python3 scouting/gen_index.py README.md` 注入 |
| [优先级矩阵](scouting/priority-matrix.md) | 影响 × 可行性 × 证据空白 的 10 赛道排序 + 执行建议 |
| 地下机器人立项书 | `scouting/cases/`（00–07） |
| portfolio 十赛道 brief | `scouting/portfolio/`（08–17） |
| 方法与流程线 | `scouting/cases/`（18 起，research-os 流水线孵化） |
| 新闻佐证 | `scouting/news/`（含 `18-flow-topological-storage.md`） |

### 立项清单

<!-- scout-index-begin -->
> 版本：`0.9` · 最后生成：2026-12-23 · 表体由 `scouting/gen_index.py` 从 `registry.yaml` 生成，禁止手改

### 地下机器人 · 8 条

> 洞穴跳跃机器人、地下测绘、地下通信等。00–07 为该簇的 8 份立项书。

| 编号 | 立项 | 领域 | 状态 | 证据 | 路线 | 缺口 |
|---|---|---|---|---|---|---|
| 00 | [00 · HopTo / Hop-1 洞穴测绘功能](scouting/cases/00-HopTo-Hop1.md) | 跳跃机器人 · 地下测绘 | RUNNING | E1 | R2 | G4 |
| 01 | [01 · 系留式洞穴测绘跳跃机器人](scouting/cases/01-Tethered-Cave-Hopper.md) | 跳跃机器人 · 地下探测 | RUNNING | E2 | R3 | G2 |
| 02 | [02 · OFDR 光纤形状传感](scouting/cases/02-OFDR-Shape-Sensing.md) | 光纤传感 · 形状重建 | RUNNING | E2 | R2 | G4 |
| 03 | [03 · 2D 激光三维累积与地下 SLAM](scouting/cases/03-2D-LiDAR-Underground-SLAM.md) | 激光雷达 · SLAM · 地下 | RUNNING | E4 | R2 | G2 |
| 04 | [04 · 3DGS / NeRF 地下重建产品化](scouting/cases/04-3DGS-NeRF-Underground.md) | 神经重建 · 地下测绘 | RUNNING | E4 | R2 | G2 |
| 05 | [05 · 微小型激光雷达与深度相机供应链](scouting/cases/05-Mini-LiDAR-SupplyChain.md) | 传感器 · 供应链 | RUNNING | E1 | R4 | G3 |
| 06 | [06 · 洞穴通信中继与系留供电](scouting/cases/06-Cave-Comms-TetheredPower.md) | 通信 · 供电 · 地下 | RUNNING | E4 | R3 | G2 |
| 07 | [07 · 跳跃机器人动力学与减振](scouting/cases/07-Hopping-Dynamics-Damping.md) | 动力学 · 机器人控制 | RUNNING | E2 | R1 | G4 |

### 跨行业前沿技术赛道 · 10 条

> 十个非地下场景的高科技赛道 brief，每条一页，覆盖半导体、人形、固态电池、绿氢、手术机器人、医学影像、eVTOL、低轨卫星、AI 芯片散热、工业软件。

| 编号 | 立项 | 领域 | 状态 | 证据 | 路线 | 缺口 |
|---|---|---|---|---|---|---|
| 08 | [08 · 半导体设备与先进封装](scouting/portfolio/08-Semiconductor-Advanced-Packaging.md) | 半导体 · 设备 · 先进封装 | RUNNING | E1 | R4 | G3 |
| 09 | [09 · 人形机器人关节与灵巧手](scouting/portfolio/09-Humanoid-Joints-Hands.md) | 人形机器人 · 核心部件 | RUNNING | E1 | R2 | G2 |
| 10 | [10 · 固态电池](scouting/portfolio/10-Solid-State-Battery.md) | 电池 · 储能 | RUNNING | E1 | R3 | G1 |
| 11 | [11 · 绿氢电解槽](scouting/portfolio/11-Green-Hydrogen-Electrolyzer.md) | 氢能 · 电解 | RUNNING | E1 | R4 | G2 |
| 12 | [12 · 手术机器人](scouting/portfolio/12-Surgical-Robot.md) | 医疗器械 · 机器人 | RUNNING | E2 | R4 | G1 |
| 13 | [13 · 医学影像设备](scouting/portfolio/13-Medical-Imaging.md) | 医疗器械 · 影像 | RUNNING | E2 | R2 | G1 |
| 14 | [14 · eVTOL](scouting/portfolio/14-eVTOL.md) | 低空经济 · 飞行器 | RUNNING | E1 | R4 | G2 |
| 15 | [15 · 低轨卫星](scouting/portfolio/15-LEO-Satellite.md) | 航天 · 通信 | RUNNING | E1 | R4 | G3 |
| 16 | [16 · AI 芯片与先进散热](scouting/portfolio/16-AI-Chip-Thermal.md) | 算力 · 芯片 · 散热 | RUNNING | E1 | R2 | G2 |
| 17 | [17 · 工业软件 CAE / EDA](scouting/portfolio/17-Industrial-CAE-EDA.md) | 工业软件 · 仿真 · 设计自动化 | RUNNING | E1 | R4 | G3 |

### 方法与流程线 · 4 条

> research-os 流水线孵化的方法层项目；编号 18 起。首个项目为流动拓扑存储，聚焦全局拓扑不变量编码与抗抽取验证。

| 编号 | 立项 | 领域 | 状态 | 证据 | 路线 | 缺口 |
|---|---|---|---|---|---|---|
| 18 | [18 · 流动拓扑存储](scouting/cases/18-Flow-Topological-Storage.md) | 拓扑编码 · 物理不可克隆 · 非固态存储 | RUNNING | E4 | R3 | G2 |
| 19 | [19 · 公理债务仪表盘](scouting/cases/18-Flow-Topological-Storage.md) | 形式化审计 · 公理债务 | RUNNING | E4 | R4 | G1 |
| 20 | [20 · 主张—证明双向可追图谱](scouting/cases/18-Flow-Topological-Storage.md) | 理论审计 · 血缘图谱 | RUNNING | E4 | R4 | G1 |
| 21 | [21 · 简并相变普适性研究](scouting/cases/18-Flow-Topological-Storage.md) | 图编码 · 相图普适性 | RUNNING | E4 | R3 | G2 |
<!-- scout-index-end -->

### Portfolio 优先级矩阵

<!-- scout-priority-begin -->
> 版本：`0.9` · 最后生成：2026-12-23 · 表体由 `scouting/gen_index.py` 从 `registry.yaml` 生成，禁止手改

| Rank | 编号 | 赛道 | 影响 | 可行 | 空白 | Score |
|---|---|---|---|---|---|---|
| 1 | [10 · 固态电池](portfolio/10-Solid-State-Battery.md) | 5 | 3 | 4 | 4 |
| 2 | [16 · AI 芯片与先进散热](portfolio/16-AI-Chip-Thermal.md) | 5 | 3 | 3 | 4 |
| 3 | [13 · 医学影像设备](portfolio/13-Medical-Imaging.md) | 4 | 3 | 2 | 3 |
| 4 | [09 · 人形机器人关节与灵巧手](portfolio/09-Humanoid-Joints-Hands.md) | 4 | 4 | 2 | 3 |
| 5 | [08 · 半导体设备与先进封装](portfolio/08-Semiconductor-Advanced-Packaging.md) | 5 | 2 | 3 | 3 |
| 6 | [11 · 绿氢电解槽](portfolio/11-Green-Hydrogen-Electrolyzer.md) | 4 | 3 | 2 | 3 |
| 7 | [12 · 手术机器人](portfolio/12-Surgical-Robot.md) | 4 | 2 | 2 | 3 |
| 8 | [14 · eVTOL](portfolio/14-eVTOL.md) | 4 | 2 | 3 | 3 |
| 9 | [15 · 低轨卫星](portfolio/15-LEO-Satellite.md) | 5 | 1 | 2 | 3 |
| 10 | [17 · 工业软件 CAE / EDA](portfolio/17-Industrial-CAE-EDA.md) | 4 | 3 | 2 | 3 |

> 优先级矩阵由 `scouting/priority-matrix.md` 提供详细说明与执行建议；本表仅展示排序。
<!-- scout-priority-end -->

### 复现

```bash
# 重新生成 README 里的索引表
python3 scouting/gen_index.py README.md

# 仅打印到 stdout（便于 CI 自检）
python3 scouting/gen_index.py
```

---

## 🔗 关联项目

| 项目 | 关系 |
|---|---|
| [garden-cea](https://github.com/YIMENGLAOSHI/garden-cea) | 本仓评分方法的使用方；`docs/可行性评分矩阵.md`「新线评估」记 B- |
| [garden-device-briefs](https://github.com/YIMENGLAOSHI/garden-device-briefs) | 「新线评估」记 C+ |
| [bloom-scores](https://github.com/YIMENGLAOSHI/bloom-scores) | 「新线评估」记 A- |

> 「新线评估」为 2026-12-12 的 **Exploratory** 概念级判定，按该文档声明不得用于阶段门晋升。

**完整目录**：[garden-index](https://github.com/YIMENGLAOSHI/garden-index)
