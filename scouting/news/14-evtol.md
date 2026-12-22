# 14 · eVTOL — 新闻佐证（2025–2026）

> 搜索窗口：2025-01-01 至 2026-12-16
> 优先来源：公司财报 / 交易所公告 / 监管文件

---

## 证据清单

### N-14-01 亿航 2026 Q1 Unaudited Results：EH216 系列交付 4 台；2025 Q4 交付 61 台
- **日期**：2026-05
- **来源**：亿航智能（Nasdaq: EH）2026 Q1 Unaudited Financial Results
- **标题**：EHang Holdings Limited Reports First Quarter 2026 Unaudited Financial Results
- **链接**：https://ehang.gcs-web.com/static-files/48121c94-800c-46b7-8d1f-1f64aa7285c3
- **一句话事实**：2026 Q1 eVTOL 交付 4 台（EH216 系列）；2025 Q4 交付 61 台 EH216 + 5 台 VT35；Q1 总营收 2570 万元人民币
- **对应主张**：> EH216-S 2025 Q4 交付 66 台、2026 Q1 交付 4 台（brief 主张 3，已证实）
- **来源类型**：公司财报（一手披露）

### N-14-02 亿航 2026 Q2 Unaudited Results：交付 36 台 eVTOL
- **日期**：2026-08
- **来源**：亿航智能（Nasdaq: EH）2026 Q2 Unaudited Financial Results
- **标题**：EHang Holdings Limited Reports Second Quarter 2026 Unaudited Financial Results
- **链接**：https://ehang.gcs-web.com/static-files/2c78624c-4209-41c3-9460-afa0b18eac72
- **一句话事实**：2026 Q2 eVTOL 交付 36 台（35 台 EH216 + 1 台 VT35），较 Q1 明显回升；Q2 同比 2025 Q2 下降
- **对应主张**：> EH216-S 交付数据（brief 主张 3）
- **来源类型**：公司财报（一手披露）

### N-14-03 亿航智能在泰国设立海外区域枢纽，首批部署 25 架 EH216-S
- **日期**：2026-11
- **来源**：亿航智能官网新闻
- **标题**：亿航智能在泰国设立海外区域枢纽，支持东南亚及其他新兴市场 eVTOL 项目部署
- **链接**：https://www.ehang.com/cn/news/1411.html
- **一句话事实**：亿航智能计划在泰国部署首批 25 架 EH216-S 无人驾驶载人 eVTOL 航空器，支持东南亚及其他新兴市场项目
- **对应主张**：> 亿航海外拓展进展（brief 玩家行）
- **来源类型**：公司官方发布（一手披露）

### N-14-04 亿航智能在斯里兰卡完成首次载人 eVTOL 飞行
- **日期**：2026-12
- **来源**：亿航智能（Nasdaq: EH）新闻稿
- **标题**：EHang Marks Sri Lanka's First Human-Carrying eVTOL Flights
- **链接**：https://ehang.gcs-web.com/news-releases/news-release-details/ehang-marks-sri-lankas-first-human-carrying-evtol-flights
- **一句话事实**：2026-12-12 亿航在斯里兰卡完成该国首次载人 eVTOL 飞行
- **对应主张**：> 亿航海外扩张（brief 整体主张）
- **来源类型**：公司新闻稿（一手披露）

### N-14-05 Joby Aviation：即将进入 FAA Type Certification 最后阶段（TIA）
- **日期**：2026
- **来源**：Joby Aviation 官网新闻
- **标题**：Joby Launches eIPP Flights in Texas / Joby Receives FAA Approval for Part 141 Flight Academy
- **链接**：https://www.jobyaviation.com/news/joby-launches-eipp-flights-in-texas
- **一句话事实**：Joby S4 正在推进 FAA Type Certification 第五（也是最后）阶段 TIA（Type Inspection Authorization）测试；2026 年启动 Texas Dallas-Fort Worth 区域飞行验证
- **对应主张**：> Joby S4 获 FAA Part 135 运营认证（brief 主张 6，认证中）
- **来源类型**：公司官方发布（一手披露）

---

## 尚找不到新闻支持的主张
- Joby S4 获 FAA Part 135 运营认证（brief 主张 6，认证中未完成）
- eVTOL 运营小时成本 vs 直升机独立对比（brief 主张 7 E0）
- eVTOL 2030 运营成本 < 直升机 1/10 可复现验证（brief 缺口 G1）
- 跨城 100+ km eVTOL 适航 + 商业运营（brief 缺口 G1）

---

## 执行线进展（2026-12-22，收线批次）

### N-14-05 C-EV1 J3 证伪：「2030 运营成本 < 直升机 1/10」= 0.32
- **日期**：2026-12-22
- **来源**：[evtol-cost-audit](https://github.com/YIMENGLAOSHI/evtol-cost-audit) `tools/evtol_cost.py`
- **一句话事实**：EH216 级统一模型复算 $192/h vs 直升机 $600/h → 比值 0.32，距 1/10 差 3.2 倍；模型对公开规格标定（满载 32.0 km ≈ 30 km）
- **等级**：E4（模型复算）+ E1（规格标定）
- **对应主张**：brief 第 4 节审计问题——证伪

### N-14-06 反解：电耗不是瓶颈，固定项 $170/h 才是
- **日期**：2026-12-22
- **来源**：evtol-cost-audit `docs/RESULTS.md`
- **一句话事实**：电费+电池折旧仅 $22/h；机组/起降 $120 + 维护 $50 须压到 ≤$38/h 才达 1/10——即无人驾驶+低成本起降场的运营范式变革，非电池/机型改进
- **等级**：审计结论
- **对应主张**：缺口 G1（成本独立基准）——路径明确

### N-14-07 payload-range 图开源；E0 排除「1/10」与「Joby Part 135 获证」
- **日期**：2026-12-22
- **来源**：evtol-cost-audit `ledger/claims.csv`
- **一句话事实**：0/50/100/140 kg → 41.3/37.4/34.2/32.0 km（单调）；交付量口径干净（亿航 Q4 66+Q1 4 台 E2）；C-EV2 三机型实证外协（~1 万元）就绪
- **等级**：E2/E0
- **对应主张**：brief 第 4 节统一 payload-range——完成
