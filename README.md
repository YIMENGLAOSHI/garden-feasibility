# N1 24 条线可行性评分矩阵 · 千界花园（N 系）


> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `Markdown` · 最近推送 2026-12-12 · 19 次提交 · **千界花园 N1 系**
> 🏠 [账户主页](https://github.com/yimeng2026) ｜ 🗂 [全目录 garden-index](https://github.com/yimeng2026/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/yimeng2026/garden-registry)

回答「这 24 条线哪些真正可行、哪些是空架子」——用五维结构化评分矩阵替代直觉判断。

---

## 仓库档案

| 项 | 值 |
|---|---|
| 一句话定位 | 24 条线可行性评分矩阵 |
| 所属体系 | 千界花园 N1 系 |
| 主语言 | Markdown |
| 提交 / 最近推送 | 19 次提交 / 2026-12-12 |
| 当前状态 | 🟢 活跃 |
| 根目录内容 | `LICENSE` `NOTICE.md` `docs/` `ledger/` `patents/` `templates/` |

> 本仓公开的是**方法、模板与可核对记录**，不是既成结论。判定与数字以带锚点的 `docs/` / `ledger/` 记录为准；未经外部复核的主张一律默认 **Suspended**，编译或自检通过不等于语义正确。

**花园运营层**：[状态登记](https://github.com/yimeng2026/garden-registry) · [证据链（已归档→registry）](https://github.com/yimeng2026/garden-registry) · [自我审计（已归档→registry）](https://github.com/yimeng2026/garden-registry) · [总索引](https://github.com/yimeng2026/garden-index)

## 目录说明

| 目录 | 用途 |
|---|---|
| `docs/` | 可行性评分矩阵（评分维度/矩阵/分级汇总）、立项说明书、数据纪律、复用矩阵 |
| `templates/` | 预注册模板、阶段门评审表 |
| `ledger/` | 追加式台账：每条判定的五态结论与原始文件哈希，只追加不改写 |
| `patents/` | 专利判定说明（不立/模板/草案） |

## 复现命令

```bash
# 语法与结构自检（与 CI 一致）
python3 -m compileall -q .

# 台账校验（与 CI 的 ledger validation 步骤一致）
python3 - <<'PY'
import csv
rows = list(csv.reader(open("ledger/ledger.csv", encoding="utf-8")))
h = rows[0]
need = ["record_id", "research_phase", "operator", "verdict", "notes"]
assert all(c in h for c in need), "ledger 缺少列"
assert all(len(r) == len(h) for r in rows[1:]), "行长度不一致"
assert all(r[h.index("verdict")] in ("通过", "未通过", "跳过", "受阻", "未运行") for r in rows[1:]), "verdict 不在五态内"
assert all(r[h.index("research_phase")] in ("Exploratory", "Confirmatory")
           for r in rows[1:]), "research_phase 非法"
print("ledger OK (%d rows)" % (len(rows) - 1))
PY
```

未在本机验证：无。
