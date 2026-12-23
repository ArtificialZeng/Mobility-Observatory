# Waymo 的合并结果是否依赖某一个市场？

[English](README.md) · [简体中文](README.zh-CN.md) · [交通研究](../../README.zh-CN.md)

**六种组合均通过 0.50 门槛。** 去掉休斯敦，剩下五地合并后的比值最高，为 0.1282。去掉迈阿密，单侧置信上限最高，为 0.2817。两个极值来自不同组合。

[Waymo 的 12 月 16 日公告](https://waymo.com/blog/shorts/dec2026safetyhub/)已报告六个新市场的涉事率较低。这里检验合并结果对单一市场的依赖，同时采用未向上校正漏报的人类驾驶基准。范围限于截至 2026 年 9 月的地面道路无人驾驶运营。

## 六组比较

只要碰撞中有人报告受伤，就计入涉事的 Waymo 车辆，无论责任归属。六县共 **5** 次涉事，同等里程下人类驾驶基准预期为 **44.186** 次。每行去掉一个县，用其余五县的涉事次数之和除以未取整的基准预期次数之和。表中市场名是标签，统计边界按县划分。

| 剔除的县 | 市场 | 观察次数 | 基准预期 | 涉事率比值 | 单侧 95% 上限 |
| --- | --- | ---: | ---: | ---: | ---: |
| Bexar | San Antonio | 5 | 40.841944 | 0.122423 | 0.257408 |
| Dallas | Dallas | 3 | 36.268009 | 0.082718 | 0.213788 |
| Davidson | Nashville | 4 | 34.532977 | 0.115831 | 0.265066 |
| Harris | Houston | 5 | 39.015469 | 0.128154 | 0.269458 |
| Miami-Dade | Miami | 4 | 32.489785 | 0.123116 | 0.281735 |
| Orange | Orlando | 4 | 37.781840 | 0.105871 | 0.242273 |

读取各县计数之前已设定门槛。把基准预期当作固定值，六个点估计和六个单侧 95% 精确泊松上限都须低于 0.50。任意两组共享四个县，不能视为独立复现，逐组上限也不能解读为同时置信带。以碰撞中任一车辆气囊展开作辅助对照，比值方向一致。

## 两份表的核对

[事件摘录](CSV2.csv)有 83 条记录。排除 3 条在途申报标志为假的记录和 1 条高速公路记录后，留下 **79** 条地面道路在途记录。其中 5 次涉及有人报告受伤，3 次涉及气囊展开，逐县与[汇总摘录](CSV3.csv)相符。两类事件可以重叠。[运行输出](reported-output.txt)列出逐县对照和排除记录。

**外部核对仍未完成。** 未能取得可供完整比对的 [NHTSA 原始申报表](https://www.nhtsa.gov/laws-regulations/standing-general-order-crash-reporting)，无法逐一核对报告编号和版本。这里确认的是同一运营方两份表之间的一致性。监管申报同样源于运营方，也不能独立核实行驶里程。不能据此判断责任、乘客个人风险、因果关系或单个城市的表现，也不能外推到其他道路。区间未涵盖基准误差和运营条件差异。

## 来源与复现

[官方数据中心](https://waymo.com/safety/impact/) · [发行说明](https://storage.googleapis.com/waymo-uploads/files/documents/safety/safety-impact-data/Waymo_Safety_Impact_Data_Hub_Release_Notes_20261216.pdf) · 2026 年 12 月 16 日快照

- [CSV2](https://storage.googleapis.com/waymo-uploads/files/documents/safety/safety-impact-data/CSV2%20-%20Crashes%20with%20SGO%20ID%20and%20Group%20Membership%20202009-202609-2022benchmark.csv) · SHA-256 `f696e37c1bc3f9f25fdfb3126138946a943498560629d13018e2aa2ba895abf9`
- [CSV3](https://storage.googleapis.com/waymo-uploads/files/documents/safety/safety-impact-data/CSV3%20-%20Collision%20Counts%20and%20Comparison%20to%20Benchmarks%20202009-202609-2022benchmark.csv) · SHA-256 `196eac17ca7771e15c7030f7a40ba9dfe361fc6dfb47b11196738554d150daf4`

摘要值对应完整原文件。本目录只含必要摘录。CSV2 按州和县筛选六地的 11 个字段。CSV3 两个分组字段均为 `All Crashes`，主分析采用 `Any-injury-reported (Observed, Dynamic)`，另两种口径供漏报校正及气囊对照使用。

在本目录用 Python 3 运行。[脚本](analyze.py)内置相同原始行，安装依赖后可离线运行。

```bash
python3 -m pip install -r requirements.txt
python3 analyze.py
```

分析和运行记录由 Gemini App 提供。发布前核对了摘录、脚本语法和结论范围，未独立重算。
