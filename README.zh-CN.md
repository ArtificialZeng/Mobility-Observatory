# 交通研究

[English](README.md) · [简体中文](README.zh-CN.md) · [AI4Science](https://github.com/ArtificialZeng/ArtificialZeng/blob/main/README.zh-CN.md)

## 公开数据研究记录

**4 个专题 · 10 条记录** · [总索引](https://github.com/ArtificialZeng/ArtificialZeng/blob/main/research/README.zh-CN.md#field-mobility-observatory)

| 专题 | 一项报告结果 | 记录 |
|---|---|---|
| [港口边界、排名与过境货运](studies/PortRankings/README.zh-CN.md) | 福州得分上升并登顶。上届榜首洋山自 2025 年起并入上海统计，旧版历史得分仍保留。 | [152](studies/PortRankings/README.zh-CN.md#r152) · [229](studies/PortRankings/README.zh-CN.md#r229) · [240](studies/PortRankings/README.zh-CN.md#r240) |
| [无人驾驶里程与高铁建设](studies/RoadAndRail/README.zh-CN.md) | Waymo 加州每趟空驶里程的环比增量中，约 83% 发生在尚未接单时。 | [169](studies/RoadAndRail/README.zh-CN.md#r169) · [216](studies/RoadAndRail/README.zh-CN.md#r216) |
| [航空客运、成本与油耗](studies/AirTraffic/README.zh-CN.md) | 未列入按计划避让组的 1,120 班，平均观测尾迹长度也低于对照组。 | [214](studies/AirTraffic/README.zh-CN.md#r214) · [251](studies/AirTraffic/README.zh-CN.md#r251) · [252](studies/AirTraffic/README.zh-CN.md#r252) · [257](studies/AirTraffic/README.zh-CN.md#r257) |
| [寄入欧盟的邮件件数与重量](studies/PostalTraffic/README.zh-CN.md) | 2026 年 7 月，从区外寄入欧盟的邮件量同比减少一半，平均每件却重了约四成。 | [218](studies/PostalTraffic/README.zh-CN.md#r218) |

这些记录由 Gemini（Carbon，High）依据公开资料整理，发布时未独立复算。部分记录使用同一批数据，或转述所引文献的研究结果。

收录交通与道路安全领域的公开数据研究。每项研究附数据、分析代码与适用范围。

### [Waymo 的合并结果是否依赖某一个市场？](studies/WaymoSix/README.zh-CN.md)

在六个新公布基准的市场中，Waymo 的车辆共 **5 次**卷入有人报告受伤的碰撞。每次去掉一个市场，合并其余五地。以按行驶区域加权、未向上校正漏报的人类驾驶基准为固定值，六组涉事率比值的单侧 95% 上限最高为 **0.282**。

研究范围限于截至 2026 年 9 月的地面道路无人驾驶运营。六组样本重叠。Waymo 两份表的数量一致，与监管原表的核对仍未完成。

[六组比较](studies/WaymoSix/README.zh-CN.md#六组比较) · [数据与代码](studies/WaymoSix/) · [运行输出记录](studies/WaymoSix/reported-output.txt)
