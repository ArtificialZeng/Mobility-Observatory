# 航空客运、成本与油耗

[English](README.md) · [简体中文](README.zh-CN.md) · [交通与道路安全](../../README.zh-CN.md) · [双语清单 CSV](records.csv)

> 这些记录由 Gemini（Carbon，High）依据公开资料整理，发布时未独立复算。部分记录使用同一批数据，或转述所引文献的研究结果。

- [214 · 航班尾迹避让试验中，只有按计划避让的航班平均尾迹较短吗？](#r214)
- [251 · 全球航空客运估计超过 50 亿人次，按完整行程计算也过线了吗？](#r251)
- [252 · IATA 上调 2026 年全球航司燃油费预估，为何营业利润预估只略微下调？](#r252)
- [257 · 国际航协调整 2026 年估计后，按旅客和按运力衡量的油耗变化有何不同？](#r257)

<a id="r214"></a>

## 214 · 航班尾迹避让试验中，只有按计划避让的航班平均尾迹较短吗？

在 2025 年为期 17 周的商业航班试验中，112 班航班达到了研究规定的避让计划执行标准，卫星观测到的可见尾迹平均每班长 **95 公里**。试验组其余 1,120 班平均每班为 241.58 公里，也低于对照组的 255.39 公里。

表格最后两行合起来就是全部试验组。其余 1,120 班中，有 78 班拿到了避让计划但未达到执行标准，另有 1,042 班没有拿到避让计划。

研究随机分配了试验组和对照组。具体哪些航班取得并执行了避让计划，则取决于实际运行中的决策。两组的机型构成也有差异。表中的每班平均长度未按机型和航程校正，无法据此认定不执行计划同样有效。论文的主要分析按单位飞行距离计算尾迹形成率，另行估计变暖效应。

| Group · 组别 | Flights · 航班数 | Visible contrails · 可见尾迹总长 (km) | Per flight · 每班平均 (km) |
|---|---:|---:|---:|
| Control · 对照组 | 1,172 | 299,317 | 255.39 |
| All treatment flights · 全部试验组 | 1,232 | 281,214 | 228.26 |
| Of which, met execution criteria · 其中，符合执行标准 | 112 | 10,640 | 95.00 |
| Of which, remaining flights · 其中，其余航班 | 1,120 | 270,574 | 241.58 |

### Sources · 来源

[Sankar et al., Appendix A, Table 5 · 附表 5](https://arxiv.org/pdf/2603.06909v1#page=17) · [Group definitions · 分组定义](https://arxiv.org/html/2603.06909v1#S2.SS6)

---

<a id="r251"></a>

## 251 · 全球航空客运估计超过 50 亿人次，按完整行程计算也过线了吗？

国际航空运输协会在 2026 年 12 月估计，全年全球航空客运量将达 50.02 亿航段人次，仅比 50 亿多 200 万。按完整单向起讫行程计算，估计为 42.82 亿次。两项数字都有可能修订。

一名旅客从甲地经乙地转机到丙地，计为两个航段人次、一次单向行程。如果往返各转机一次，就计四个航段人次、两次行程。两项都无法告诉我们一年里有多少人坐过飞机。同一名旅客在单程中转机两次，差额就会增加两次，所以差额也不能直接代表转机人数。

与 2025 年相比，2026 年估计增加 3,500 万航段人次和 1,300 万次单向行程。两者差额扩大 2,200 万，占航段人次增量的 62.9%。仅靠这部分增量，仍不足以填平 2025 年距离 50 亿门槛的 3,300 万人次缺口。汇总表无法确定差额扩大的原因。

| Year 年份 | Boardings 航段人次 | One-way journeys 单向起讫行程 | Gap 差额 | Increase in gap 差额扩大 | Share of boarding growth 占航段增量 |
|---|---:|---:|---:|---:|---:|
| 2024 | 4,780 | 4,108 | 672 | 45 | 11.5% |
| 2025 | 4,967 | 4,269 | 698 | 26 | 13.9% |
| 2026 estimate 估计 | 5,002 | 4,282 | 720 | 22 | 62.9% |
| 2027 forecast 预测 | 5,114 | 4,377 | 737 | 17 | 15.2% |

### Source and scope · 来源与范围

IATA, [Global Outlook for Air Transport, December 2026](https://www.iata.org/en/iata-repository/publications/economic-reports/global-outlook-for-air-transport-december-2026/), Table 9, *Key industry statistics*, PDF p. 39, and Table 1, p. 13.

---

<a id="r252"></a>

## 252 · IATA 上调 2026 年全球航司燃油费预估，为何营业利润预估只略微下调？

与 6 月预测相比，国际航空运输协会在 12 月把全球航司 2026 年的货运收入预估上调 30 十亿美元，航油费用预估上调 22 十亿美元。除此之外，非燃油成本预估也上调了 27 十亿美元。

按表列总计，收入上调额约为运营费用上调额的 98%，营业利润预估下调 1 十亿美元。北美的方向相反，营业利润预估从 17.1 十亿美元升至 19.3 十亿美元。

两版都针对 2026 年，2025 年同比基数也有修订。分项金额经过取整，按分项加总所得比例约为 96%。货运收入无法单独说明货运利润或其承担了哪些成本，全年实绩仍可能变化。

| Global airlines 全球航司 | June forecast 6 月预测 | December estimate 12 月估计 | Revision 修订 |
|---|---:|---:|---:|
| Total revenue 总收入 | 1,165 | 1,214 | +49 |
| Cargo revenue 货运收入 | 162 | 192 | +30 |
| Passenger revenue 客运收入 | 839 | 850 | +11 |
| Ancillary and other revenue 辅营及其他收入 | 165 | 171 | +6 |
| Total operating expenses 总运营费用 | 1,117 | 1,167 | +50 |
| Jet fuel 航油 | 350 | 372 | +22 |
| Non-fuel costs 非燃油成本 | 767 | 794 | +27 |
| Operating profit 营业利润 | 48 | 47 | −1 |

### Sources and scope · 来源与范围

IATA, *Global Outlook for Air Transport*. [June 2026 edition](https://www.iata.org/en/iata-repository/publications/economic-reports/global-outlook-for-air-transport-june-2026/), Tables 9, 12 and 13, PDF pp. 32, 38–39. [December 2026 edition](https://www.iata.org/en/iata-repository/publications/economic-reports/global-outlook-for-air-transport-december-2026/), Tables 6, 9 and 10, PDF pp. 31, 39–40.

---

<a id="r257"></a>

## 257 · 国际航协调整 2026 年估计后，按旅客和按运力衡量的油耗变化有何不同？

国际航协在 6 月预计，2026 年全球每百收费旅客公里油耗将同比下降 2.0%。到 12 月，公布的同比变化为 0.0%。按可用吨公里计算的油耗，预计降幅则从 0.5% 扩大到 0.8%。

行业总油耗包含客运和货运。旅客公里只统计付费旅客及其飞行距离，可用吨公里则按航司提供的客货运力和航程计算，包含未用满的运力。

两项指标过去也曾背离。2020 年，按旅客公里计的油耗上升 58.0%，按可用吨公里计的油耗下降 2.7%。这两项指标都无法单独说明乘客个人排放或飞机技术效率的变化。12 月数据仍是估计，0.0% 也可能包含舍入影响。

| 2026 indicator 指标 | June forecast 6 月预测 | Annual change 同比 | December estimate 12 月估计 | Annual change 同比 |
|---|---:|---:|---:|---:|
| Litres per 100 revenue passenger-km 每百收费旅客公里耗油量（升） | 4.0 | −2.0% | 4.1 | 0.0% |
| Litres per 100 available tonne-km 每百可用吨公里耗油量（升） | 23.1 | −0.5% | 23.0 | −0.8% |

### Sources and scope · 来源与范围

IATA, *Global Outlook for Air Transport*, [June 2026](https://www.iata.org/en/iata-repository/publications/economic-reports/global-outlook-for-air-transport-june-2026/), tables 4 and 9, PDF pp. 16 and 32, and [December 2026](https://www.iata.org/en/iata-repository/publications/economic-reports/global-outlook-for-air-transport-december-2026/), tables 6 and 9, PDF pp. 31 and 39. Annual changes follow the percentage rows in each edition.
