# N1 24 条线可行性评分矩阵 · 千界花园（N 系）


> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `Markdown` · 最近推送 2026-12-15 · 25 次提交 · **千界花园 N1 系**
> 🏠 [账户主页](https://github.com/yimeng2026) ｜ 🗂 [全目录 garden-index](https://github.com/yimeng2026/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/yimeng2026/garden-registry)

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

**花园运营层**：[状态登记](https://github.com/yimeng2026/garden-registry) · [证据链（已归档→registry）](https://github.com/yimeng2026/garden-registry) · [自我审计（已归档→registry）](https://github.com/yimeng2026/garden-registry) · [总索引](https://github.com/yimeng2026/garden-index)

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

## 🔗 关联项目

| 项目 | 关系 |
|---|---|
| [garden-cea](https://github.com/yimeng2026/garden-cea) | 本仓评分方法的使用方；`docs/可行性评分矩阵.md`「新线评估」记 B- |
| [garden-device-briefs](https://github.com/yimeng2026/garden-device-briefs) | 「新线评估」记 C+ |
| [bloom-scores](https://github.com/yimeng2026/bloom-scores) | 「新线评估」记 A- |

> 「新线评估」为 2026-12-12 的 **Exploratory** 概念级判定，按该文档声明不得用于阶段门晋升。

**完整目录**：[garden-index](https://github.com/yimeng2026/garden-index)
