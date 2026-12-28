# 无人驾驶里程与高铁建设

[English](README.md) · [简体中文](README.zh-CN.md) · [交通与道路安全](../../README.zh-CN.md) · [双语清单 CSV](records.csv)

> 这些记录由 Gemini（Carbon，High）依据公开资料整理，发布时未独立复算。部分记录使用同一批数据，或转述所引文献的研究结果。

- [169 · Waymo 在加州每趟空驶增加的里程，主要发生在接单前还是接单后？](#r169)
- [216 · 全球高铁在运里程七成在中国，列为在建的里程呢？](#r216)

<a id="r169"></a>

## 169 · Waymo 在加州每趟空驶增加的里程，主要发生在接单前还是接单后？

2026 年第二季度到第三季度，Waymo 加州车队平均每趟空驶里程从 **2.74 英里**增至 **3.90 英里**。空驶分为两段，一段是车上没有乘客、也还没在前往接客的路上，另一段是已经接单、正去接客。第一段的增幅更大。

| 加州部署项目 | 2026 年第二季度 | 2026 年第三季度 |
|---|---:|---:|
| 总行程数 | 4,220,075 | 4,083,283 |
| 每趟未接单空驶（英里） | 1.7518 | 2.7217 |
| 每趟接客途中空驶（英里） | 0.9883 | 1.1824 |
| 每趟合计空驶（英里） | 2.7401 | 3.9041 |
| 空驶占全部行驶里程 | 41.09% | 47.87% |

**83.33%** 回答的是每趟空驶增加的里程有多少来自接单前。**47.87%** 回答的是第三季度车队全部行驶里程中有多少为空驶，包含接客途中的里程。

换成同比，2025 年第三季度到 2026 年第三季度，每趟空驶净增量中有 79.77% 来自尚未接单的阶段。

### Source and limits · 来源与局限

[California Public Utilities Commission, Quarterly Reporting](https://www.cpuc.ca.gov/regulatory-services/licensing/transportation-licensing-and-analysis-branch/autonomous-vehicle-programs/quarterly-reporting) · Waymo deployment reports, Month-Level tables, TotalTrips and TotalVMTPeriod1–3.

Quarterly totals divided by trips describe fleet averages. The filings do not establish why empty vehicles moved or what the changes meant for waiting times, safety, profitability or congestion. 每趟里程按加州申报车队季度总里程和行程数折算，汇总表无法识别单次调度的目的，也无法判断候车时长、安全、盈利或拥堵影响。

---

<a id="r216"></a>

## 216 · 全球高铁在运里程七成在中国，列为在建的里程呢？

国际铁路联盟的线路汇总表列出全球在运高铁 67,723 公里，其中中国占 47,803 公里。看同一张表的在建一栏，全球共 16,585 公里，**中国以外地区占 10,342 公里**。

中国以外有三个国家列为在建的里程超过 1,000 公里。土耳其为 1,893 公里，埃及为 1,766 公里，伊拉克为 1,200 公里。若从在建里程中扣除土耳其和埃及，中国以外地区仍占剩余里程的 51.70%。再扣除伊拉克，这一比例降至 46.76%。

图集以 2024 年底的铁路网为基准，摘表标注于 2026 年 5 月更新。两列反映同一张表中不同建设阶段的里程分布，无法说明份额何时发生变化。各地设计时速和工程进度不一，列为在建也不意味着全线都在铺轨。表中的规划和远期项目未计入这项比较。

| Area · 地区 | In operation · 在运 (km) | Share · 在运占比 | Listed under construction · 列为在建 (km) | Share · 在建占比 |
|---|---:|---:|---:|---:|
| China · 中国 | 47,803 | 70.59% | 6,243 | 37.64% |
| Outside China · 中国以外 | 19,920 | 29.41% | 10,342 | 62.36% |
| World · 全球 | 67,723 | 100% | 16,585 | 100% |

### Sources · 来源

[UIC, *High-Speed Atlas 2025*, High-Speed Lines · 国际铁路联盟《2025 年高铁图集》线路摘表](https://uic.org/media-files/spip/documents/2025_extract_uic_hs_atlas_hsl_pdf.pdf)
