# 12 · 手术机器人 — 新闻佐证（2025–2026）

> 搜索窗口：2025-01-01 至 2026-12-16
> 优先来源：公司年报 / NMPA 审评公告 / 交易所公告

---

## 证据清单

### N-12-01 Intuitive Surgical 2025 年报：达芬奇累计装机超 12100 台、年手术量超 310 万例
- **日期**：2026-04
- **来源**：Intuitive Surgical 2025 Annual Report（SEC filing）
- **标题**：Intuitive Surgical, Inc. 2025 Annual Report
- **链接**：https://isrg.intuitive.com/static-files/00c12795-0d3a-4d09-b4ed-576424950d48
- **一句话事实**：2025 年达芬奇系统装机 1721 台（含 107 台单孔），年末总装机超 12100 台（含 377 台单孔）；全年达芬奇手术量超 310 万例、国际手术量超 110 万例；2026 年 1 月获 FDA 510(k) 心脏手术批准
- **对应主张**：> 达芬奇全球已安装 9024 台、1400 余万例手术（brief 主张 2，brief 数据来自 2024 年底；本条目 2025 年报更新为 12100+ 台、310 万+/年）
- **来源类型**：公司年报（一手披露）

### N-12-02 Intuitive Surgical Q2 2025 财报：达芬奇 5 获 EU MDR 与日本监管批准
- **日期**：2025-07
- **来源**：Intuitive Surgical Q2 2025 Earnings
- **标题**：Intuitive Announces Second Quarter Earnings
- **链接**：https://isrg.intuitive.com/node/22271/pdf
- **一句话事实**：2025 年 7 月达芬奇 5 获得欧盟 MDR 认证、覆盖腹腔盆腔与胸腔镜手术（不含力反馈）；2025 年 6 月获日本所有手术科室监管批准（含部分心脏手术）
- **对应主张**：> Hugo RAS 与达芬奇在泌尿科非劣效（brief 主张 5，此处补充达芬奇 5 全球拓展）
- **来源类型**：公司财报（一手披露）

### N-12-03 达芬奇 5 获 CE mark 心脏手术批准
- **日期**：2026-09-22
- **来源**：Intuitive Surgical 欧洲官网
- **标题**：Da Vinci 5 receives CE mark for cardiac procedures
- **链接**：https://www.intuitive.com/en-gb/about-us/newsroom/da-vinci-5-receives-ce-mark-for-cardiac-procedures
- **一句话事实**：达芬奇 5 获得 CE mark 成年心脏外科手术批准，包括胸腔镜辅助心脏切开与微创冠脉搭桥；同时 2026-09-08 CE mark 力反馈器械获批
- **对应主张**：> 达芬奇持续拓展适应症（brief 整体主张）
- **来源类型**：公司官方发布（一手披露）

### N-12-04 NMPA 医疗器械审评报告——康多机器人 KD-SR-01 注册审评
- **日期**：2025
- **来源**：CMDE（国家药监局医疗器械技术审评中心）PDF
- **标题**：医疗器械产品注册技术审评报告——康多机器人 KD-SR-01
- **链接**：https://www.cmde.org.cn/directory/web/cmde/images/1656554268006030413.pdf
- **一句话事实**：康多机器人 KD-SR-01 用于泌尿外科上尿路（肾盂、肾脏、输尿管）腹腔镜手术操作
- **对应主张**：> 康多 vs 达芬奇直肠癌根治术用时显著更长（brief 主张 3，本条目是审评报告，补充国产手术机器人 NMPA 注册情况）
- **来源类型**：NMPA 审评报告（监管披露）

---

## 尚找不到新闻支持的主张
- 国产手术机器人 vs 达芬奇的价格差统一官方表（brief E0）
- 单孔/自然腔道手术机器人商业化（brief E0）
- Medtronic Hugo RAS 与达芬奇泌尿科非劣效的独立第三方验证（brief 主张 5 E1）
- 远程手术（含 5G）的网络延迟/安全性/法规进展（brief 缺口 G2）

---

## 执行线进展（2026-12-22，第四批启动）

### N-12-05 C-SR1 装机数 9024 已 STALE（2026-04 年报口径 >12100 台）
- **日期**：2026-12-22
- **来源**：[surgical-robot-audit](https://github.com/YIMENGLAOSHI/surgical-robot-audit) `tools/claims_audit.py`
- **一句话事实**：J5 STALE 检测命中 brief 原引数字；同指标存在更晚 as_of 更新值时旧数不得当当前值引用
- **等级**：E2（公司年报）+ 审计结论
- **对应主张**：brief 第 2 节装机 9024——引用需更新

### N-12-06 「康多手术时间显著更长 P<0.05」缺 n/α → 不可复核
- **日期**：2026-12-22
- **来源**：surgical-robot-audit `ledger/claims.csv`（SR-03/SR-05）
- **一句话事实**：临床显著性主张未声明样本量与显著性水平即不可独立验证；Hugo「非劣效」同病且仅厂商自报（E1）；价格差 1/3–1/2 E0 排除
- **等级**：E2/E1/E0 + 审计结论
- **对应主张**：缺口 G1（独立第三方审计）——口径缺失是实例

### N-12-07 Meta 分析引擎过手算已知答案（tau²=7 / I²=87.5%）；C-SR2 外协就绪
- **日期**：2026-12-22
- **来源**：surgical-robot-audit `tools/meta_analysis.py`
- **一句话事实**：DL 随机效应引擎 J1–J4 全过（负对照 tau²=0、手算 fixture 精确匹配、缺 n/sd 拒收）；真实文献合并（判据：手术时间差 ≥20%）待 PRISMA 外协（~2 万元）
- **等级**：E4（合成 fixture）
- **对应主张**：立项书判据——测量链就绪待数据
