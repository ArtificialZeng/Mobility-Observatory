# 乘用车与公交电动化、出行负担与道路安全

[English](README.md) · [简体中文](README.zh-CN.md) · [交通与道路安全](../../README.zh-CN.md) · [双语清单 CSV](records.csv)

> 这些记录由 Gemini（Carbon，High）依据公开资料整理，发布时未独立复算。部分记录使用同一批数据，或转述所引文献的研究结果。

- [312 · 欧盟 2025 年交通脱碳双线裂变审计：新车纯电渗透率南北悬殊 36 倍、普通混动反超插电之际，为何铁路货运占比十年反跌至 16.6%？](#r312)
- [452 · Eurostat `road_eqs_carpda`（2025 全 27 国 + 10 国企私分拆）显示欧盟 2.637 亿辆在册乘用车中纯电仅占 2.85%、南北极差 36.8 倍，欧洲存量车队脱碳与企业车电动化的真实底牌是什么？](#r452)
- [469 · Eurostat `ilc_mddu05`（2025 全 27 国）显示芬兰 11.3%（低收入 39.2%）与丹麦 8.3% 跻身全欧“买不起车”前五且单亲与低收入独居逆势反弹，绿色转型与车价通胀下谁正失去出行权？](#r469)
- [476 · Eurostat `tran_hv_psmod`（2024 全 27 国）显示私家车仍锁死欧盟 82.5% 陆路客运、铁路增幅几乎全靠吸干长途大巴，欧洲砸重金修高铁与推全国通票究竟赢了还是输了？](#r476)
- [477 · Eurostat `sdg_11_40`（2024 全 27 国）显示欧盟道路死亡距 2030 减半目标严重脱轨，最新 2025 终值走势如何，SUV 增高、电助力车激增与欧盟新指令又揭示出哪些死角？](#r477)
- [572 · Eurostat `road_eqs_busmot`（2025 全 27 国总车队/26 国纯电，荷兰缺报）显示欧盟存量客车纯电仅 4.2%、柴油仍达 73.6%，欧洲电动大巴究竟是滞后还是被存量与城际大巴稀释？](#r572)

<a id="r312"></a>

## 312 · 欧盟 2025 年交通脱碳双线裂变审计：新车纯电渗透率南北悬殊 36 倍、普通混动反超插电之际，为何铁路货运占比十年反跌至 16.6%？

Gemini 报告，并表审计 Eurostat 最新 2025 年 27 国新车注册分燃料全表（road_eqr_carpda，2019/2024/2025）与内陆货运结构表（tran_hv_frmod，2015–2024）并交叉 Eurostat 2026-07-31 与 2026-09-14 公报及欧盟法规 Regulation (EU) 2025/1214 发现欧盟交通脱碳呈剧烈客货裂变：乘用车端，2025 年 新车合计 10,998,546 辆（+2.22%），纯电（BEV）反弹 +30.39% 至 1,897,340 辆（渗透率由 13.52% 升至 17.25%，较 2019 增 6.69 倍），德国在 2024 取消补贴重挫后强劲反弹 +43.2% 至 545,142 辆（19.08%）；但成员国撕裂高达 36.1 倍（丹麦 67.75% 对比克罗地亚 1.87%，南欧/中东欧多国仅 2%–8%），且无需充电桩的普通油电混动（HEV）达 3,340,880 辆（30.38%），全面压倒纯电与插混之和（25.29%）；期末纯电保有量 759 万辆仍仅占全盟逾 2.6 亿辆乘用车存量的 2.9%。同时揪出 Eurostat 原表口径暗礁：荷兰与匈牙利将 PHEV 归入 HEV 致 PHEV 报 0、斯洛文尼亚缺失 PHEV 填报。货运端则全面倒退： 铁路货运周转量占比由 2015 年 18.9% e 跌至 2024 年 16.6% e（-2.3 pp），公路反扩至 78.2% e，25 个有铁路成员国中 21 国下滑（即便剔除对俄制裁冲击的波罗的海三国，其余 22 个核心国仍有 18 国下滑，法国跌破 10% 至 9.8%，仅克/德/瑞/保 4 国上升），且 Eurostat 2026-09 公报证实 2025 年铁路货运吨公里同比再降 -1.8%，并纠偏欧盟 COM(2020) 789 战略精确表述（2030 年铁路货运量 +50%、2050 年翻倍）。

### 证据与报道范围

客货主表差 1 年（2025 vs 2024），荷/匈将 PHEV 并入 HEV 且斯洛文尼亚缺 PHEV，新车流量不等同车队存量（仅 2.9%），货运按吨公里不含海运管道。未独立复算，待外部核验。

Eurostat [`road_eqr_carpda`](https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/road_eqr_carpda?format=TSV)（2019–2025）与 [`tran_hv_frmod`](https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/tran_hv_frmod?format=TSV)（2015–2024）；Eurostat [DDN-20260731-1](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260731-1) 与 [DDN-20260914-2](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260914-2)；EU [Regulation (EU) 2025/1214](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:52025PC0136)、[COM(2020) 789](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:52020DC0789) 与 CER 2026-10 铁路货运经济报告。

---

<a id="r452"></a>

## 452 · Eurostat `road_eqs_carpda`（2025 全 27 国 + 10 国企私分拆）显示欧盟 2.637 亿辆在册乘用车中纯电仅占 2.85%、南北极差 36.8 倍，欧洲存量车队脱碳与企业车电动化的真实底牌是什么？

Gemini 报告（诚实自降级为【一般跟进】并核准为深度专题），全量核验 Eurostat 2026 年 12 月 13 日更新的 `road_eqs_carpda` 与 7 月新车公报（`ddn-20260731-1`），并交叉欧盟法规 `(EU) 2025/1214`、`COM(2025) 994 final` 清洁企业车草案、**2026 年 12 月 15 日欧盟理事会 2035 碳排修订妥协案（`16036/26`）**、T&E/Fraunhofer（10-21）、丹麦车辆局 Motorstyrelsen、ACEA 2026 车龄年报及波兰统计局 GUS 发现：第一，先纠原线索两大硬伤并挖出 LPG 隐藏线索：① **证伪“公司车撑起纯电存量八成”基数谬误**：通过恒等式反推已披露 `PER_LEG/PER_PHY` 的 10 国（占全欧纯电存量 `48.1%`），因自然人私家车占总车队 `75.7%–93.8%` 压倒权重，**10 国加权私家车实际持有约 `61.0%`（`221.1 万辆`）纯电存量、企业车仅占 `39.0%`（`141.3 万辆`）**（仅芬兰 `72.9%` 最高，荷兰 `54.6%`，法国 `29.7%`，丹麦仅 `12.1%`），企业车队 `36–48` 个月退役转二手恰恰充当了欧洲私人二手电车核心孵化器；② **意外发现**：2025 年底欧盟在册 **LPG 液化石油气乘用车达 `834 万辆`（占 `3.16%`），依然反超纯电动车（`752.7 万辆`, `2.85%`）多出 `81.3 万辆`**（波兰改装 LPG 与意大利原厂 GPL/混动构成强力低价替代锁定）。第二，重磅追踪 2025–2026 欧洲电动化政策“两连退”与丹麦反例：① 欧盟继 `(EU) 2025/1214` 将 2025 碳排罚款展期至三年均值后，欧委会 `2025-12-16` 提案将 2035 禁燃令从 `100%` 下调至 `90%`，**`2026-12-15` 欧盟理事会流出妥协案（`16036/26`）更提议取消剩余 10% 强制抵消并对欧盟产小电车赋 `1.4–1.5` 倍超级积分**；结合 ACEA 欧盟平均车龄升至 **`12.7 年`** 及西欧旧油车大规模东流（波兰 2025 年首次注册 `59%` 即 `85.5 万辆` 为进口二手车），静态线性外推全车队置换需 `146 年`，即便按动态队列 S 曲线至 2035 年存量纯电也仅约 `23%–28%`；② **最强反例丹麦奇迹**：丹麦靠惩罚性累进燃油首次注册税（最高 `150%`）对纯电高额免税制造裸车价倒挂，叠加 2025 年平行进口 **`7.81 万辆`** 德/瑞退役二手电车（占纯电毛增量 `38.2%`），令丹麦截至 `2026-10` 存量纯电已破 **`25%`（每 4 辆车 1 辆纯电）**、私家车占全国纯电存量 `87.9%`。第三，排清四大方法学雷区：**波兰 2024-06 CEPiK 一次注销 `715 万辆` 僵尸车后，2025 年在册 `2,436 万辆` 仍比活跃有保险车（`2,050 万辆`）虚增 `386 万辆`（`+18.8%`）**，希/意/罗/保同类未注销旧车将东欧南欧纯电真实渗透率低估 `15%–25%`；揭露丹麦 `PET_X_HYB` 混入非插电混动、17 国（含德/比）缺报权属分拆且租赁公司登记错配私人长租（Private Lease），以及 `` 切换陷阱。

### 证据与报道范围

17 国（含德/比）缺企私车存量分拆，缺按动力分拆行驶里程 VKT 与统一活跃车 VIO 序列，2035 修正案待 2027 三方谈判。未独立复算，待外部核验。

Eurostat [`road_eqs_carpda`](https://ec.europa.eu/eurostat/databrowser/view/road_eqs_carpda/default/table?lang=en)（12-13）& [New EVs 2025 `ddn-20260731-1`](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260731-1)（07-31）；EUR-Lex [Reg `(EU) 2025/1214`](https://eur-lex.europa.eu/eli/reg/2025/1214/oj/eng) & [Clean Corporate Vehicles `COM(2025) 994`](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex:52025PC0994)；EC [Automotive Package](https://transport.ec.europa.eu/transport-themes/action-plan-future-automotive-sector/automotive-package_en)；Council Compromise `16036/26`（12-15）；T&E/Fraunhofer [Briefing](https://uploads.transportenvironment.org/production/files/Read-TE-Briefing_Fraunhofer-study-1.pdf)（10-21）；Motorstyrelsen Denmark [Registration Tax 2026](https://motorst.dk/en-us/individuals/vehicle-taxes/registration-tax/registration-tax-and-rates)；ACEA [Vehicles on European Roads 2026](https://www.acea.auto/publication/report)；GUS Poland CEPiK Break（10 月）。

---

<a id="r469"></a>

## 469 · Eurostat `ilc_mddu05`（2025 全 27 国）显示芬兰 11.3%（低收入 39.2%）与丹麦 8.3% 跻身全欧“买不起车”前五且单亲与低收入独居逆势反弹，绿色转型与车价通胀下谁正失去出行权？

Gemini 报告，全量复算 Eurostat 2026 年 12 月 16 日更新的无车剥夺库（`ilc_mddu05` 2025 全 27 国），并跨库对齐人均拥车保有量（`road_eqs_carhab`, 12-13）、青年离家年龄（`yth_demo_030`, 09-15）、出行方式调查（`ilc_enevt_01a`, 11-23）、欧委会《2025/1021 交通贫困建议书》与《汽车提案 `COM(2025) 993`》（2025-12-16）、欧洲议会气候公报与 EPRS `PE 797.053`（11 月）、丹麦税务局 Motorstyrelsen、法国 ASP（2026-07-16）及 EAPN-Fin 发现：第一，先纠原线索四处关键偏差并亮出最陡恶化群体：① **低收入独居成人 2023–2025 跳升 `+2.1 pp` 至 `21.4%`** 恶化斜率全欧最陡，单亲总体（`14.7%`）成唯一突破 2019 基准线家庭类型；② **德国并未回升**（2023→2025 实降 `-0.2 pp` 至 `6.6%`，较 2019 `+1.2 pp` 系 2020 微普查断点 `b`），真正领涨西/南欧的是意（`+1.9`）、卢（`+1.2`）、马（`+1.2`）、丹（`+0.9`）、芬/荷（`+0.6`）；③ **驳斥“塞浦路斯 `1.6%` 消除汽车贫困”**：塞浦路斯全岛零铁路、千人拥车 `670 辆`（全欧第 3），底层被迫借贷养破车，在 `ilc_mddu05` 归零实为**“被迫拥车贫困（Forced car ownership）”**；④ **刷新两大 2025–2026 欧盟立法变更**：欧盟已于 2025-12 敲定将 **ETS2 推迟一年至 2028-01 启动**，且 2035 禁燃目标已由欧委会/议会松绑调整为 `90%–95%`（允许可再生燃料内燃机）。第二，彻底破译“芬兰第一、丹麦第五”与东欧暴跌的双向撕裂：① **芬兰“全欧第 2 高拥车量（`671 辆/千人`）并存全欧第 1 无车剥夺（`11.3%`）”极化标本**：约一半来自北欧**全欧最早青年离家（`21.3 岁`）与第 2 高独居户占比（`48.2%`）**的分母裂变（父母郊区开两辆车，独居青年与无业户裂变为无车住户，致芬兰独居无车剥夺飙至 **`30.2%`** 达欧均近 3 倍，但单亲 `15.3%` 仅排第 14）；另一半则源于 `18 人/km²` 低密度严寒刚需、2024-09 标准 VAT 提至 `25.5%`、车龄老化至 `13.2 年`，以及 **2023–2025 经济衰退与奥尔波政府密集削减住房与失业津贴**将低收入组推至 **`39.2%`** 全欧极值；② **丹麦（`8.3%`）“绿色重税高墙”**：三档累进注册税（`25%/85%/150%`，进口二手燃油车同税）堵死廉价旧车通道，令低收单亲无车剥夺高达 **`39.7%`**（全欧第 2）；③ **廉价小车断供 + 法国社租悖论**：`COM(2025) 993` 证实欧盟廉价 A/B 级新车年销量较 2019 萎缩 **`160 万辆`**，欧元区车险指数飙至 `133.82`；法国“社会化电动车租赁（Leasing social）”年配额仅 5 万辆（不足无车群体 `2%`），转由 CEE 筹资后月租上限升至 `€200` 且不含全险，更陷**“必须在职且已开车通勤 `>10–15 km` 才能申请”的 Catch-22 悖论**，把失业单亲母亲排除在外；④ **东欧暴跌的背面**：罗马尼亚 2025 年单年进口二手西欧乘用车 **`360,103 辆`**（车龄 `15.4–15.6 年`），虽把总剥夺砍掉 `-15.3 pp`，但单亲仍 `26.7%` 全欧第 1，且数百万农村家庭被锁进高油耗旧车暴露于 2028 ETS2 碳价冲击。第三，排清五大统计雷区：`HS110` 三分法（漏计高龄残障与被迫拥车贫困）、住户固定成本映射个人加权放大单亲/独居、城乡公交替代弹性（`ilc_enevt_01a` 城市公交 `31.4%` vs 农村 `10.0%`）、德/法/意/罗/卢 `b` 断点与小国低收单亲大方差，以及 `` 聚合平移。

### 证据与报道范围

缺独居×年龄×城乡四维公开微数据，收入分组滞后一年（2024），车籍登记含停驶僵尸车。未独立复算，待外部核验。

Eurostat [`ilc_mddu05`](https://ec.europa.eu/eurostat/databrowser/view/ilc_mddu05/default/table)（12-16）、[`road_eqs_carhab`](https://ec.europa.eu/eurostat/databrowser/view/road_eqs_carhab/default/map)（12-13）、[`yth_demo_030` `ddn-20260915-1`](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260915-1) & [`ilc_enevt_01a` `ddn-20261123-1`](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20261123-1)；EC [Rec `(EU) 2025/1021` Transport Poverty](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_202501021) & [Automotive Proposal `COM(2025) 993`](https://single-market-economy.ec.europa.eu/document/download/a32e00ff-b341-457f-9c99-b620fcc6dc19_en?filename=COM_2025_993_1_EN_ACT_part1_v10.pdf)（2025-12-16）；EP [2040 Climate & ETS2 to 2028](https://www.europarl.europa.eu/news/en/press-room/20251208IPR32091/2040-climate-target-deal-on-a-90-emissions-reduction-eu-climate-law) & EPRS [`PE 797.053`](https://www.europarl.europa.eu/RegData/etudes/BRIE/2026/797053/EPRS_BRI%282026%29797053_EN.pdf)（11 月）；Motorstyrelsen DK [Registration Tax](https://motorst.dk/en-us/individuals/vehicle-taxes/registration-tax/registration-tax-and-rates)；ASP France [Leasing social](https://www.asp.gouv.fr/aides/leasing-social-voitures-electriques-particuliers)（07-16）；EAPN-Fin [Poverty Watch 2025](https://www.eapn.fi/wp-content/uploads/2025/10/PovertyWatch2025.pdf)。

---

<a id="r476"></a>

## 476 · Eurostat `tran_hv_psmod`（2024 全 27 国）显示私家车仍锁死欧盟 82.5% 陆路客运、铁路增幅几乎全靠吸干长途大巴，欧洲砸重金修高铁与推全国通票究竟赢了还是输了？

Gemini 报告，全量复算 Eurostat 2026 年 8 月 26 日更新的陆路客运结构库（`tran_hv_psmod` 2024 全 27 国），并交叉官方元数据 `sdg_09_50_esmsip2`（2026-03-17）、欧委会《高铁连接欧洲公报 `COM(2025) 903`》、**欧洲审计院 ECA《第 02/2026 号特别报告》（2026-01-19）**、**奥地利联邦审计院《2025/38 号 KlimaTicket 审计》（2025-10-31）**、德国 Ariadne/PIK 与联邦交通部 **2026-07-31** 评估、匈牙利 KSH 年鉴、IRU 司机短缺报告及爱尔兰 NTA 发现：第一，**引爆 Eurostat 元数据重磅暗雷并统一 2019→2024 真基线**：① 查实 `sdg_09_50_esmsip2` 官方定义——**`tran_hv_psmod` 不仅完全剔除自行车与两轮车，更把城市有轨电车（Trams）与地下铁（Metros）全部排除在分母与公交分子之外（仅含无轨电车）**！且 2024 年 标注 `be`（断点+估算），全欧仅 7 国为无标记纯净实测；② **戳破匈牙利 `#1` 铁路暴涨假象（`14.0%`, `+5.6 pp`）**：匈牙利 2023 推出 `Országbérlet` 国家月票后，KSH 采用固定“单张月票折算乘次乘数（`utasszámszorzó`）”放大统计客周转量并带 `b/p` 断点；③ 改用 2019→2024 统一疫前口径发现：**德国私家车份额其实反升 `+0.8 pp`**（受 2025 年德铁 DB 长途正点率跌至历史新低 **`60.1%`** 与大修封线拖累！）。第二，解剖**“天价通票 vs 廉价巴士扩张”的欧洲实证分岔**：① **全国低价通票被权威审计“祛魅”**：奥地利联邦审计院 `2025/38`（2025-10-31）严厉炮轰耗资 **`11.3 亿欧元`** 的 `KlimaTicket` 仅削减交通碳排放 **`0.2%`**，直接迫使奥地利政府于 2025 年 4 月取消 18 岁青年免费通票；德国 `Deutschlandticket` 经 Ariadne/PIK 与 BMV 2026-07-31 评估虽年减 `420–650 万吨` CO2（主阵地在被 `tran_hv_psmod` 漏计的城市地铁/电车与区域通勤！），但票价已一路从 `€49 → €58 → €63` 并将在 **2027 年涨至 `€66.80`**；西班牙 EsadeEcPol Brief 44 亦证补贴主要惠及既有乘客；② **真正把人拉下私家车的黑马是加密巴士而非单修高铁**：**爱尔兰凭 `Connecting Ireland` 加密乡村巴士（班次客流暴涨 `+165%`）令巴士份额大增 `+4.1 pp`、硬生生将私家车压降 `-5.4 pp`**；马耳他靠免费巴士同步压降私家车；③ 巴士全欧失血的底层硬伤是 **IRU 披露全欧短缺 `50.2 万名` 职业客货运司机**（`<25 岁` 不足 `3%`，`>55 岁` 超 `40%`）迫使德/法/东欧大批停运乡村线。第三，直击欧盟高铁十年战略失速：欧委会 `COM(2025) 903`（2025-11）与 **ECA `SR 02/2026`（2026-01）** 联手承认，2015–2023 年欧盟高铁客流仅增长 **`+17%`**，远落后于“2030 年高铁客流翻倍（`+100%`）”的政治承诺，且 8 条跨国 TEN-T 旗舰隧道/走廊平均超支延误严重；反观东欧（波/罗/保）在高速路网补课与二手车东流双重作用下，汽车依赖呈刚性上升。同步排清 `pkm` 里程口径天然高估长途自驾（掩盖荷兰 `28%` 骑行出行次数）及 `` 聚合提示。

### 证据与报道范围

剔除地铁、电车与骑行且 2024 欧盟总值带估算/断点标记，私家车人公里高度依赖抽样推算。未独立复算，待外部核验。

Eurostat [`tran_hv_psmod`](https://ec.europa.eu/eurostat/databrowser/product/view/tran_hv_psmod)（08-26）& [`sdg_09_50_esmsip2`](https://ec.europa.eu/eurostat/cache/metadata/en/sdg_09_50_esmsip2.htm)（03-17）；EC [`COM(2025) 903` High-Speed Rail](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:52025DC0903)；ECA [`SR 02/2026`](https://www.eca.europa.eu/en/publications?ref=sr-2026-02)（01-19）；BMV Germany [Deutschlandticket 2026](https://www.bmv.de/DE/Themen/Mobilitaet/OEPNV/Deutschlandticket/deutschlandticket.html)（07-31）；Rechnungshof Austria [`KlimaTicket 2025/38`](https://www.rechnungshof.gv.at/rh/home/home/2025_38_OOe_6_Sbg_3_KlimaTicket.pdf)（10-31）；KSH Hungary [Évkönyv 5.6](https://www.ksh.hu/evkonyvek/2024/magyar-statisztikai-evkonyv-2024/pdf/statevk2024_5_6.pdf)；KiM NL [Cycling Facts](https://english.kimnet.nl/site/binaries/site-content/collections/documents/2024/01/10/cycling-facts-2023/KiM%2Bbrochure%2BCycling%2Bfacts%2B2023_def.pdf)；IRU [Driver Shortage](https://www.iru.org/what-we-do/being-trusted-voice-mobility-and-logistics/people/driver-shortage)；NTA Ireland [Connecting Ireland](https://www.nationaltransport.ie/news/connecting-ireland-services-see-38-surge-in-rural-bus-use-from-2023-to-2024/)。

---

<a id="r477"></a>

## 477 · Eurostat `sdg_11_40`（2024 全 27 国）显示欧盟道路死亡距 2030 减半目标严重脱轨，最新 2025 终值走势如何，SUV 增高、电助力车激增与欧盟新指令又揭示出哪些死角？

Gemini 报告，全量复算 Eurostat `sdg_11_40`（2024 全 27 国，2026-11 更新），并抢先对接 **欧盟交通总司 DG MOVE 2026 年 10 月 27 日刚刚发布的 2025 道路死亡终值公报**、欧委会中期评估《`COM(2026) 77`》（02-13）、ETSC《第 20 期年度 PIN 报告》（06-23）、**欧盟《跨境吊销驾照指令 (EU) 2025/2206》**、T&E/VIAS 引擎盖高度报告及荷兰 SWOV/CBS 2026-04 数据发现：第一，**用 2025 终值刷新全欧脱轨版图**：DG MOVE 2026-10-27 终值证实，2025 年全欧盟道路死亡人数降至 **`19,350 人`**（较 2019 仅降 **`-15%`**，远落后于 2030 减半的线性轨道！），**27 国中有高达 22 国全面脱轨**（仅波/保/比/丹/罗 5 国跟上进度）；2025 年**保加利亚（`7.1/10万`）反超罗马尼亚（`6.8`）成全欧最致命国家**，**瑞典以 `1.9/10万` 创二战后新低**，而**法国 2025 反弹至 `3,263 人` 稳居全欧死亡绝对数第一**！第二，锁定拖累 2020s 减死停滞的**三大结构逆风**与**三座重磅统计陷阱**：① **三大致命逆风**：欧洲新车 SUV 占比从 `12%` 飙至 **`56%`**，平均引擎盖高度抬升至 `83.8 cm`（T&E/VIAS 模型证引擎盖每增高 `10 cm` 行人致死风险跳涨 **`+27%`**！）；电助力自行车（Pedelec）井喷——**荷兰 2025 年骑行死亡（`281 人`, 占 `37%`）反超乘用车（`228 人`, `30%`）**，其中 **`41%`** 涉电助力车；且 `65+` 老人占全欧死亡 **`31%`**（荷兰 `80+` 老人独吞 `22%`！）；② **爆破 CARE 警方库三大惊天统计陷阱**：(a) **荷兰警方口径系统漏报 `19.3%`**——2024 年 Eurostat/CARE 仅录 `566 人`，但 SWOV/CBS 联动医院与死因登记实为 **`675 人`**（大量单车摔伤未报警！）；(b) **马耳他“100% 死于乡村道路”实为 CARE 编码映射乌龙**（本国实际 **`72%`** 发生在市区！）；(c) **罗马尼亚乡村死亡仅占 `33.4%` 系 CADaS “沿街建制牌”规则错觉**（大批高速车流穿行的 `DN` 国家干线穿过线状村庄被标为城市道路 `RD_URB`！）。第三，精准审计 **欧盟两大“迟到”硬法（`2025/2206` 与 GSR2）**：① 2025 年 11 月生效的《跨境吊销驾照指令 `(EU) 2025/2206`》名义上填补跨国飙车吊照互认漏洞，但细审法条发现：**成员国转置实施大限竟拖至 `2029 年 11 月 26 日`（2030 目标前夕！）**，且直接豁免 `<3 个月` 短期吊销、`<50 km/h` 超速及全部扣分记录；② 2024 年 7 月起强制新车标配 ISA 限速与 AEB 的《通用安全条例（GSR2）》面对 ACEA 2026-12-16 披露的 **`2.595 亿辆`、平均车龄高达 `12.5 年+`** 的老龄化欧洲车队，至 2030 年也仅能渗透 `22%–28%` 存量车，远水难解近渴！同步排清每十万人口分母对过境枢纽国（卢/奥/斯）的扭曲、单年 30 天内死亡标准及 `` 聚合提示。

### 证据与报道范围

2025 全欧分路型详表待 2027 春入库，警方单车事故漏报跨国差异大，缺全欧统一亿车公里标准化。未独立复算，待外部核验。

DG MOVE [2025 Final Road Safety](https://transport.ec.europa.eu/news-events/news/road-safety-statistics-2025-confirm-drop-eu-road-deaths-2026-10-27_en)（10-27）& [Preliminary 2025](https://transport.ec.europa.eu/news-events/news/eu-road-deaths-drop-3-2025-2026-03-24_en)（03-24）；Eurostat [`ddn-20260427-1`](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260427-1)（04-27）；ETSC [20th PIN Report](https://etsc.eu/wp-content/uploads/ETSC-2026-Annual-PIN-Report-DIGITAL-v2.pdf)（06-23）；EUR-Lex [Directive `(EU) 2025/2206`](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_202502206) & [`(EU) 2025/2205`](https://eur-lex.europa.eu/eli/dir/2025/2205/oj/eng)；SWOV/CBS [Road Deaths NL](https://swov.nl/en/fact-sheet/road-deaths-netherlands)（04 月）；ERSO [Motorways Facts](https://road-safety.transport.ec.europa.eu/document/download/d4456a2a-3937-42e1-b3bd-ba98b0298497_en?filename=ff_motorways_20240326.pdf)。

---

<a id="r572"></a>

## 572 · Eurostat `road_eqs_busmot`（2025 全 27 国总车队/26 国纯电，荷兰缺报）显示欧盟存量客车纯电仅 4.2%、柴油仍达 73.6%，欧洲电动大巴究竟是滞后还是被存量与城际大巴稀释？

Gemini 报告，全量复算 Eurostat 2026-12-17 更新的 `road_eqs_busmot`，并交叉 **欧洲环境署 `EEA 2026-11-26`《Where the road meets the wire》、荷兰 `CROW`/`CBS`、DVV Media / Chatrou CME（2026-08-31）、ACEA（2026-10-29）、欧委会 `NZIA 第 25 条指南`（2026-08-31）与 `CVD 评估征集令`（2026-12-15）、及德国 `VDV/PwC`（2026-10-15）** 发现：第一，**一举揪出原线索底表三大算术/口径硬伤并补回全欧头号先锋荷兰**：① 原表 `4.2%` 把 26 国纯电（`31,418` 辆）误除含荷兰（`9,427` 辆）的 27 国总分母（同口径 26 国为 `4.25%`），且 **`73.6%` 柴油是把缺报柴油的波/希/斯洛伐克 `12.9 万` 辆客车当零计入分母，23 国同口径真实柴油占比高达 `89.1%`（扣混动净值 `86%–87%`）**；② 抓出 Eurostat `[DIE]` 与 `[DIE_X_HYB]` 混动重叠陷阱（德/比/卢原表加总 `105%–112%`，剔重后纯柴油为 `83.9%/79.1%/65.3%`）；③ 经荷兰 `CROW` 回填：**荷兰 2025 年零排放公交已达 `2,748` 辆、2026 年春冲至 `2,867` 辆（占全荷公交 `53%`、全口径客车 `26.0%–28.5%` 并列/反超卢森堡全欧第一！）**，补入荷兰后欧盟 27 国真实纯电存量升至 `~3.4 万` 辆（`4.5%–4.6%`）；同时澄清爱沙尼亚（`-69.9%`）暴跌系塔林 2024 暂停苏联老无轨电车换代，而立/捷/罗/拉/希东欧 `ELC` 存量实被数以百计传统架空线无轨电车大幅注水。第二，**揭示“城市公交新购狂飙 vs 旅游大巴死锁柴油 + 中资夺 28% 份额”双重撕裂**：① 全欧城市公交新注册电动化率 2025 已达 `~60%` 零排放、**`2026 H1` 纯电跃至 `61.2%`（意大利借 PNRR 冲上 `78%`）**，但城际旅游大巴（`Coach`）豁免 `CVD` 且全欧仅 3 款在售纯电车型、Milence 仅 3 座兆瓦桩，电动化率锁死 `<1%–2%`，叠 `12.2` 年车龄严重稀释存量；② 因 9 座以上客车（`CN 8702`）豁免乘用车反补贴税，**宇通蝉联全欧纯电大巴第一（2025 占 `15.5%` → `2026 H1` 飙至 `20.1%`）、比亚迪 2025 暴涨 `+206%` 居第四，中企合计夺下约 `28%` 份额**；欧洲本土则剧烈洗牌——Van Hool 破产（`2024-04`）、沃尔沃关波兰整车厂、Ebusco `2026 H1` 仅交 `16` 辆车净资产 `-€1,480 万`！触发 **`NZIA 第 25 条`（`2026-08-31` 强制 `15%–30%` 非价格权重）**、Solaris/VDL/Hess（`2026-09`）揭 `FSR €2.5 亿` 门槛失灵，以及 2025-11 挪丹联网远程断电风波令网络安全成为 2026 新标书硬门槛。第三，**直击 2026 `CVD` 二期大考（`65%` 清洁 / `32.5%` 零排放）撞上“配电网拥堵 + 财政断崖 + 氢能退潮”三重风暴**：① `EEA 2026-11` 预警全欧转向“场站中压配电网瓶颈”（百车场站需 `5–15 MW` 接入、排队 `2–4` 年）——**最讽刺的是全欧第一先锋荷兰多省因 `Netcongestie` 电网拥堵无法给公交充电桩通电，被迫在 2025–2026 重派柴油大巴替班！**② **德国 2027 联邦预算草案将电动公交补贴猛砍 `68%`（`€4.03 亿 → €1.30 亿`）**，已致 2026 年 1–9 月德国可充电客车注册同比大跌 `-30.4%`；意波则面临复苏基金结项悬崖；③ 氢能大巴全欧存量不足 `800` 辆，法国波城“全球首条氢能 BRT”已于 `2026-08` 正式确认逐步淘汰氢能改投纯电（蒙彼利埃测算氢能运营贵 `6 倍`）；④ 精确纠偏 **`2026 `** 纳入保加利亚（纯电仅 `2.47%`）：反向微幅**拉低**欧元区均值 `-0.08 pp`（`4.45% → 4.37%`）。

### 证据与报道范围

Eurostat 存量未拆分城交/旅游大巴与无轨电车，ACEA 与 DVV 口径不可直除，2026 全年终值及德 2027 预算待定。未独立复算，待外部核验。

Eurostat [`road_eqs_busmot`](https://ec.europa.eu/eurostat/databrowser/product/page/road_eqs_busmot)（12-17）& `Transport equipment`（10-30）；EEA [`Where the road meets the wire`](https://www.eea.europa.eu/en/analysis/publications/where-the-road-meets-the-wire-electrifying-heavy-duty-vehicles-in-the-eu)（11-26）；EC `Reg (EU) 2024/1610`、`CVD Evaluation Ares(2026)11798447`（12-15）& [`NZIA Art. 25 Guidance C/2026/4623`](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:C_202604623)（08-31）；CROW [`Monitor Zero-emissiebussen`](https://www.crow.nl/kennisproducten/monitor-zero-emissiebussen/) & CBS `85243ENG`；DVV Media / Chatrou CME（08-31）、ACEA（10-29）& VDV/PwC（10-15）via [`Sustainable Bus`](https://www.sustainable-bus.com/news/electric-bus-market-europe-first-half-2026/)。
