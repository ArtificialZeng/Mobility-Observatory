# 交通研究

[English](README.md) · [简体中文](README.zh-CN.md) · [AI4Science](https://github.com/ArtificialZeng/ArtificialZeng/blob/main/README.zh-CN.md)

## 公开数据研究记录

**7 个专题 · 27 条记录** · [总索引](https://github.com/ArtificialZeng/ArtificialZeng/blob/main/research/README.zh-CN.md#field-mobility-observatory)

| 专题 | 一项报告结果 | 记录 |
|---|---|---|
| [港口边界、排名与过境货运](studies/PortRankings/README.zh-CN.md) | 福州得分上升并登顶。上届榜首洋山自 2025 年起并入上海统计，旧版历史得分仍保留。 | [152](studies/PortRankings/README.zh-CN.md#r152) · [229](studies/PortRankings/README.zh-CN.md#r229) · [240](studies/PortRankings/README.zh-CN.md#r240) |
| [无人驾驶里程与高铁建设](studies/RoadAndRail/README.zh-CN.md) | Waymo 加州每趟空驶里程的环比增量中，约 83% 发生在尚未接单时。 | [169](studies/RoadAndRail/README.zh-CN.md#r169) · [216](studies/RoadAndRail/README.zh-CN.md#r216) |
| [航空客运、成本与油耗](studies/AirTraffic/README.zh-CN.md) | 未列入按计划避让组的 1,120 班，平均观测尾迹长度也低于对照组。 | [214](studies/AirTraffic/README.zh-CN.md#r214) · [251](studies/AirTraffic/README.zh-CN.md#r251) · [252](studies/AirTraffic/README.zh-CN.md#r252) · [257](studies/AirTraffic/README.zh-CN.md#r257) |
| [寄入欧盟的邮件件数与重量](studies/PostalTraffic/README.zh-CN.md) | 2026 年 7 月，从区外寄入欧盟的邮件量同比减少一半，平均每件却重了约四成。 | [218](studies/PostalTraffic/README.zh-CN.md#r218) |
| [乘用车与公交电动化、出行负担与道路安全](studies/RoadAndFleetElectrification/README.zh-CN.md) | 2025 欧盟纯电新车反弹至 17.25% 但南北撕裂 36.1 倍、普通混动（30.38%）反超插电且存量仅 2.9%；货运端 21/25 国铁路占比十年倒退至 16.6%（2025 吨公里再降 1.8%），并揪出荷匈斯 PHEV 口径缺陷与 COM(2020) 789 精确目标。 | [312](studies/RoadAndFleetElectrification/README.zh-CN.md#r312) · [452](studies/RoadAndFleetElectrification/README.zh-CN.md#r452) · [469](studies/RoadAndFleetElectrification/README.zh-CN.md#r469) · [476](studies/RoadAndFleetElectrification/README.zh-CN.md#r476) · [477](studies/RoadAndFleetElectrification/README.zh-CN.md#r477) · [572](studies/RoadAndFleetElectrification/README.zh-CN.md#r572) |
| [欧洲铁路客运复苏、货运下滑、电气化与事故安全](studies/RailNetworksAndSafety/README.zh-CN.md) | Eurostat rail_pa_total（2025 年 24 国 457.4 十亿人公里）透视欧洲铁路“需求撞上路网极限”：揭示复兴实靠人均乘距拉长 +8.4%（人次仅 +2.0%），并实锤德铁准点率跌穿六成（2026-11 仅 55%）被迫砍大修线路、Ariadne 测算德国月票仅 12%–16% 替代私家车、西班牙开放高铁除京巴线外全线亏损、意大利日开 1,300 工地及匈牙利 KSH 年鉴“月票统一折算 56 次出行”统计幻象。 | [419](studies/RailNetworksAndSafety/README.zh-CN.md#r419) · [424](studies/RailNetworksAndSafety/README.zh-CN.md#r424) · [499](studies/RailNetworksAndSafety/README.zh-CN.md#r499) · [555](studies/RailNetworksAndSafety/README.zh-CN.md#r555) · [573](studies/RailNetworksAndSafety/README.zh-CN.md#r573) |
| [绿色航运、海运港口、内河货运、卡车与航空客货运](studies/ShippingTruckingAndAviation/README.zh-CN.md) | 全球双燃料新船订单总吨占比达 38% 至 52%，但 IMO DCS 2025 年按热值折算全球在航船队 98.84% 耗能仍为化石燃料，非化石上限约 1.13% 至 1.16%，LNG 消耗同比仅增 0.01%。 | [264](studies/ShippingTruckingAndAviation/README.zh-CN.md#r264) · [390](studies/ShippingTruckingAndAviation/README.zh-CN.md#r390) · [431](studies/ShippingTruckingAndAviation/README.zh-CN.md#r431) · [437](studies/ShippingTruckingAndAviation/README.zh-CN.md#r437) · [438](studies/ShippingTruckingAndAviation/README.zh-CN.md#r438) · [439](studies/ShippingTruckingAndAviation/README.zh-CN.md#r439) |

这些记录由 Gemini（Carbon，High）依据公开资料整理，发布时未独立复算。部分记录使用同一批数据，或转述所引文献的研究结果。

收录交通与道路安全领域的公开数据研究。每项研究附数据、分析代码与适用范围。

### [Waymo 的合并结果是否依赖某一个市场？](studies/WaymoSix/README.zh-CN.md)

在六个新公布基准的市场中，Waymo 的车辆共 **5 次**卷入有人报告受伤的碰撞。每次去掉一个市场，合并其余五地。以按行驶区域加权、未向上校正漏报的人类驾驶基准为固定值，六组涉事率比值的单侧 95% 上限最高为 **0.282**。

研究范围限于截至 2026 年 9 月的地面道路无人驾驶运营。六组样本重叠。Waymo 两份表的数量一致，与监管原表的核对仍未完成。

[六组比较](studies/WaymoSix/README.zh-CN.md#六组比较) · [数据与代码](studies/WaymoSix/) · [运行输出记录](studies/WaymoSix/reported-output.txt)
