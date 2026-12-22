# 新闻与执行佐证 · 00 HopTo / Hop-1

> 关联立项书：[cases/00-HopTo-Hop1.md](../cases/00-HopTo-Hop1.md)

---

## 执行线进展（2026-12-22，收线批次）

### N-00-01 C-HO1 场景外推审计：「可用于洞穴测绘」不得当已验证能力
- **日期**：2026-12-22
- **来源**：[hopto-audit](https://github.com/YIMENGLAOSHI/hopto-audit) `tools/hopto_claims_audit.py`
- **一句话事实**：主张场景（洞穴）超出证据覆盖（实验室水平地面，Sci Robotics 2024）→ SCENE_EXTRAPOLATION；E2 底座（20g 跳跃 3.6 m、反力估计闭环）干净 PASS
- **等级**：E1/E2 + 审计结论
- **对应主张**：brief 第 3 节「可用于洞穴测绘」——G4 验证缺口确认

### N-00-02 「可挂载相机和 LiDAR」无接口承诺；250 g 挂载动载荷 49.1 N
- **日期**：2026-12-22
- **来源**：hopto-audit `docs/RESULTS.md`
- **一句话事实**：官网措辞无载荷/接口规格 → 挂载方案全 UNVERIFIED；20g 跳跃下 JT16+相机 250 g 产生 49.1 N 安装动载荷（预算工具开源）
- **等级**：E1 + 审计结论
- **对应主张**：brief 第 3 节「可搭载」——不得当接口承诺

### N-00-03 Hop-1 测绘规格仍 E0；C-HO2 外协（规格函询+挂载实测）
- **日期**：2026-12-22
- **来源**：hopto-audit `external/PREREGISTRATION.md`
- **一句话事实**：精度/范围/接口全部未公开（B 站标签 E1）；外协五件套就绪（~0.1 万元，与 C-HD2 联做），判据 E-J1 规格书面获取、E-J2 挂载 100 跳 ≥80%
- **等级**：E0（排除）
- **对应主张**：缺口 G1——待 HopTo 回复
