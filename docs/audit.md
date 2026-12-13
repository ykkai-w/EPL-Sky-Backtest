# 数据审计、时间戳核验与结算细则

Data Audit, Pre-Kickoff Timestamp Verification, and Settlement Rules

[回到正文](../README.md) · [全部 24 张图](figures.md) · [逐场改动明细][逐场改动]

## 初版 1,239 场账本复核与增量修订

Verification of the Initial 1,239-Match Ledger and Incremental Revisions

对初版 1,239 场底表按每项 25 元重算，累计投入 122,425 元，返还 104,369 元，净亏 18,056 元。逐行核对主客队方向、完场比分、体彩让球数、中奖选项与派奖金额后，未发现重复场次、主客颠倒或金额算错的记录。初版中有 59 场因体彩官方停售普通胜平负而只投其余三项（每场投入 75 元），实际总本金为 122,425 元，直接拿 1,239 乘以 100 元会多算 1,475 元本金。

Recomputing the initial 1,239-match table at 25 CNY per market reproduces 122,425 CNY staked, 104,369 CNY returned, and a net loss of 18,056 CNY with zero duplicate fixtures, home-away inversions, or arithmetic discrepancies. Because Sporttery suspended standard 1X2 on 59 of those initial fixtures (75 CNY staked across the remaining three markets), true capital staked is 122,425 CNY rather than `1,239 × 100`.

本次修订全部集中在赛前预测溯源。初版有 37 场替换了更早的赛前出处（其中 12 场同步订正了预测比分），6 场因只能查到日期、缺少精确到分钟的发布时间而移出，另从早年单场前瞻与外媒编译中追回 73 场缺失记录，修订后有效样本共计 1,306 场。

All revisions concern pre-match prediction provenance. Thirty-seven fixtures were updated to earlier primary sources (with 12 predicted scorelines corrected), 6 date-only records lacking exact publication times were removed, and 73 missing fixtures were recovered from single-match previews and syndications, bringing the verified ledger to 1,306 matches.

| 审计处理类别（Audit Category） | 涉及场次（Matches） | 本金变化（Stake Delta, CNY） | 净盈亏变化（Profit Delta, CNY） |
|---|---:|---:|---:|
| 更换更早赛前出处，比分不变（Source Upgrade Only） | 25 | 0 | 0.00 |
| 核对原文订正预测比分（Scoreline Correction） | 12 | 0 | -448.25 |
| 移出仅精确到日期的少量记录（Removed Date-Only） | 6 | -600 | +215.75 |
| 从单场前瞻等渠道追回缺失场次（Newly Recovered） | 73 | +7,100 | +285.25 |
| 合计变动（Total Change） | 116 | +6,500 | +52.75 |

修订后 1,306 场总净亏损为 18,003.25 元（回报率 -13.96%）。按相同开球时刻合并记账，从历史累计资金最高点往下计算，最大回撤为 19,387.75 元。若从五季全样本中拿掉单场净赚最高的三场比赛（曼联 4 比 2 谢菲联 +980.00 元、利物浦 4 比 2 伯恩茅斯 +848.25 元、伯恩茅斯 0 比 0 切尔西 +791.25 元），五年净亏损会扩大至 20,622.75 元；正文第二部分单独拆解 2023/24 赛季时，剔除的是该赛季内部净赚最高的三场球。

The revised 1,306-match ledger records a net loss of 18,003.25 CNY (-13.96% ROI) and a maximum peak-to-trough drawdown of 19,387.75 CNY when grouping simultaneous kick-offs. Removing the top three single-match winners across all five seasons (Manchester United 4-2 Sheffield United +980.00 CNY, Liverpool 4-2 Bournemouth +848.25 CNY, and Bournemouth 0-0 Chelsea +791.25 CNY) widens the five-season loss to 20,622.75 CNY, whereas Section 2 of the main text removes the top three winners within the 2023/24 season alone.

## 赛程对齐与样本缺口分布

Fixture Alignment and Unresolved Coverage Breakdown

五个赛季共 1,900 场英超赛程取自 [Football-Data 英超档案](https://www.football-data.co.uk/englandm.php)。将[中国竞彩网](https://www.sporttery.cn/)历史开奖记录按赛事编号、主客队、日期与完场比分逐场对齐，1,554 个英超赛事编号中有 1,538 个对应完场结算比赛；其余 16 个编号因比赛延期或取消做退票或无效处理，明细见[未计入的赛事编号]。

All 1,900 Premier League fixtures across five seasons are taken from [Football-Data](https://www.football-data.co.uk/englandm.php) and matched against [China Sports Lottery](https://www.sporttery.cn/) historical settlement records by match code, clubs, date, and full-time score; 1,538 of 1,554 match codes map cleanly to settled games, while 16 codes correspond to postponed or refunded matches listed in [Unsettled Match Codes][未计入的赛事编号].

另外 362 场英超因开球时间落入国内夜间停售窗口（或改期后未重新纳入竞彩赛程），当年未产生体彩完场结算赔率。在体彩实际结算的 1,538 场比赛里，有 81 场强弱悬殊的比赛官方停售了普通胜平负（仅开放让球盘等玩法），具备普通胜平负赔率的场次共 1,457 场。

The remaining 362 league fixtures kicked off during domestic overnight sales-suspension hours (or were rescheduled outside Sporttery’s quoting calendar) and have no lottery settlement odds. Among the 1,538 settled Sporttery matches, 81 heavy-mismatch fixtures had standard 1X2 officially suspended, leaving 1,457 matches with standard 1X2 payouts.

| 赛季（Season） | 体彩结算（Settled） | 初版对齐（Initial） | 本次追回（Added） | 移出无钟点（Removed） | 修订后有效（Revised） | 暂缺预测（Unresolved） |
|---|---:|---:|---:|---:|---:|---:|
| 2021/22 | 220 | 105 | 61 | 1 | 165 | 55 |
| 2022/23 | 308 | 191 | 6 | 3 | 194 | 114 |
| 2023/24 | 311 | 264 | 4 | 2 | 266 | 45 |
| 2024/25 | 359 | 345 | 1 | 0 | 346 | 13 |
| 2025/26 | 340 | 334 | 1 | 0 | 335 | 5 |
| 五季合计（Total） | 1,538 | 1,239 | 73 | 6 | 1,306 | 232 |

[![各赛季体彩结算场次中的赛前预测覆盖率](../figures/web/17_coverage.png)](../figures/17_coverage.pdf)

从[原缺失清单]追回 73 场后剩余 226 场，加上移出的 6 场，合为[现在待补的 232 场]（占体彩结算场次的 15.1%）。增量记录存放在[九列增量表]，37 行替换记录存放在[更正表]，两表按赛季、英国日期、主客队独立作用，避免重复记账。

Recovering 73 games from the [Initial Missing List][原缺失清单] leaves 226 plus 6 removed date-only rows, totaling [232 Unresolved Fixtures][现在待补的 232 场] (15.1% of settled games). Incremental rows live in [Additions][九列增量表] and the 37 replacements live in [Corrections][更正表], keyed uniquely by season, UK date, home club, and away club.

## 赛前时间戳防泄漏核验规则

Pre-Kickoff Timestamp Rules Against Look-Ahead Bias

入库样本严格限定为 Lewis Jones 在天空体育发布的明确比分预测及注明出处的赛前编译报道，不含口头胜负倾向或其他机构专栏。所有文章时间戳均换算为伦敦时间（含夏令时），与计划开球时刻逐场比对，确保发布时间严格早于开球。

Included forecasts are restricted strictly to explicit exact scorelines published by Lewis Jones for Sky Sports or attributed pre-match syndications, excluding qualitative match tips or other pundits. Every publication timestamp is converted to UK local time (accounting for British Summer Time) and verified to precede scheduled kick-off.

新追回的 73 场预测中，59 场来自天空体育官网单场前瞻页，6 场来自 All County Gazette，5 场来自 All Football，2 场来自直播吧，1 场来自 Cobra Magazine，每条新增与更正记录均在[网址、比分、时间和取值依据]中留档。

Of the 73 newly recovered predictions, 59 come from individual Sky Sports match preview pages, 6 from All County Gazette, 5 from All Football, 2 from Zhibo8, and 1 from Cobra Magazine, with full provenance recorded in [Evidence Log][网址、比分、时间和取值依据].

- 2021/22 赛季许多周六比赛在整轮预测帖中被周日滚动删去，但单独的球赛前瞻页仍保留了原始预测，例如[利物浦对水晶宫](https://www.skysports.com/football/news/12408830/liverpool-vs-crystal-palace-premier-league-preview-team-news-stats-prediction-kick-off-time)，顺着单场报道共追回 61 场。
- 2022 年底跨年轮次原表误配了次年 5 月链接，已替换为[当周赛前编译稿](https://m-api.allfootballapp.com/article/2992302)。
- 2023 年 9 月 3 日的[两场周日比赛](https://www.skysports.com/football/news/11661/12951311/premier-league-predictions-goals-to-flow-in-arsenal-vs-man-utd-and-ebe-eze-to-fire-for-palace)与[跨年两场比赛](https://www.skysports.com/football/news/11095/13039029/pl-predictions-liverpool-too-strong-for-timid-toon)已补齐。
- 2025 年 9 月 20 日整轮十场经[懂球帝当日编译稿](https://m.dongqiudi.com/article/5385558.html)复核，将富勒姆对布伦特福德的预测比分由 0 比 2 订正为 1 比 2。
- 2025 年 8 月 15 日揭幕战[利物浦对伯恩茅斯](https://cobramagazine.com/premier-league-predictions-and-best-bets-goals-galore-at-anfield-jones-knows-weekend-double-football-news/)赛前预测与终场比分均为 4 比 2，单场净赚 848.25 元。

- Many Saturday matches in 2021/22 deleted from Sky Sports’ weekend roundup pages survived on standalone match preview URLs such as [Liverpool vs Crystal Palace](https://www.skysports.com/football/news/12408830/liverpool-vs-crystal-palace-premier-league-preview-team-news-stats-prediction-kick-off-time), recovering 61 fixtures.
- New Year fixtures at the end of 2022 previously linked to a May 2023 URL were re-anchored to [that week’s pre-match syndication](https://m-api.allfootballapp.com/article/2992302).
- Two Sunday matches on [3 September 2023](https://www.skysports.com/football/news/11661/12951311/premier-league-predictions-goals-to-flow-in-arsenal-vs-man-utd-and-ebe-eze-to-fire-for-palace) and [two New Year fixtures](https://www.skysports.com/football/news/11095/13039029/pl-predictions-liverpool-too-strong-for-timid-toon) were restored from archived Sky URLs.
- All ten fixtures on 20 September 2025 were cross-checked against [Dongqiudi’s same-day translation](https://m.dongqiudi.com/article/5385558.html), correcting Fulham vs Brentford from `0-2` to `1-2`.
- On 15 August 2025, the season opener [Liverpool vs Bournemouth](https://cobramagazine.com/premier-league-predictions-and-best-bets-goals-galore-at-anfield-jones-knows-weekend-double-football-news/) matched `4-2` both pre-match and full-time for +848.25 CNY.

有两篇天空体育汇总页存在页面最后修改时间晚于完场的情况（[二月汇总页](https://www.skysports.com/football/news/12040/12544235/premier-league-match-previews-team-news-stats-predictions-kick-off-time-and-how-to-follow)与[三月汇总页](https://www.skysports.com/football/news/12555528/premier-league-match-previews-team-news-stats-predictions-kick-off-time-and-how-to-follow)），涉及场次继续留空。[热刺对沃特福德](https://www.skysports.com/football/news/11661/12391271/tottenham-vs-watford-premier-league-preview-team-news-stats-prediction-kick-off-time)的最后修改时间仍早于开球，按较晚的修改时间入库。若做极端严格的敏感性测试，把最后修改时间晚于开球或未标注修改时间的天空体育原网页全部剔除，剩余 1,176 场回报率为 -14.04%；再进一步剔除时区未显式标注的编译稿后剩 1,158 场，回报率为 -13.48%，结论高度稳健，详见[筛选结果]。

Two Sky roundup pages whose last-modified timestamps postdate match completion ([February hub](https://www.skysports.com/football/news/12040/12544235/premier-league-match-previews-team-news-stats-predictions-kick-off-time-and-how-to-follow) and [March hub](https://www.skysports.com/football/news/12555528/premier-league-match-previews-team-news-stats-predictions-kick-off-time-and-how-to-follow)) remain excluded, whereas [Tottenham vs Watford](https://www.skysports.com/football/news/11661/12391271/tottenham-vs-watford-premier-league-preview-team-news-stats-prediction-kick-off-time) was last modified prior to kick-off and retained using its later modified timestamp. Under a strict sensitivity filter dropping every Sky page modified after kick-off or lacking a modified timestamp (1,176 matches remaining), overall ROI is -14.04%; dropping syndications without explicit timezone tags as well (1,158 matches) gives -13.48%, as tabulated in [Sensitivity Checks][筛选结果].

## 四种体彩玩法换算与结算边界

Four-Market Mapping and Settlement Boundaries

预测与实际比分均按主队在前记录。命中时按 25 元乘以截止开奖赔率计算返还，未命中返还为零，净盈亏等于返还减本金。

Predicted and actual scorelines list home goals first; winning picks return `25 CNY × closing payout odds`, losing picks return zero, and net profit equals payout minus stake.

| 体彩玩法（Market） | 比分换算与盘面边界规则（Settlement Rule） |
|---|---|
| 普通胜平负（Standard 1X2） | 比较主客队进球数。当场体彩官方停售普通胜平负时，本金与返还均记零（Zero stake and payout when suspended） |
| 让球胜平负（Handicap 1X2） | 主队进球加上带正负号的官方让球数后再与客队比较，如主让 1 球时猜 2 比 1 算“让平”、猜 3 比 1 算“让胜”（Home goals + official handicap vs away goals） |
| 精确比分（Correct Score） | 共 31 个选项，平局单列至 3 比 3，分胜负时胜方最多单列至 5 球且负方最多 2 球；4 比 3、6 比 0 归“胜其他”，4 比 4 归“平其他”，3 比 4 归“负其他”（31 listed options plus Home/Draw/Away Other buckets） |
| 总进球数（Total Goals） | 主客队进球相加，0 至 6 球各设一档，7 球及以上合并为同一档（Individual buckets 0 to 6, plus 7+） |

修订后 1,306 场比赛中有 1,239 场买齐四项（每场 100 元），67 场因停售普通胜平负只买其余三项（每场 75 元），合计总本金为 `1,239 × 100 + 67 × 75 = 128,925` 元。

Across the 1,306 matches, 1,239 carry all four bets (100 CNY) and 67 suspended-1X2 games carry three bets (75 CNY), giving `1,239 × 100 + 67 × 75 = 128,925` CNY total stake.

逐场底表中 `pick_sp` 为所选方向在赛前最后一份赔率快照中的赔率，`win_sp` 为官方完场开奖赔率，命中场次两者完全一致。[时间检查]显示仅利兹联对狼队一场（占全样本的 0.08%）的总进球快照时间戳晚于计划开球 2 分 15 秒，快照与开奖赔率均为 3.75，单独剔除该场后总回报率为 -13.90%。历史开奖档案不区分单场当时是否开放单关，本文统一按理论单场平注核算；现实体彩店中未开放单关的场次须按“2串1”及以上串关购买，过关抽水相乘后的实际损耗高于单场理论值。

In the match ledger, `pick_sp` stores the closing snapshot price of the chosen option and `win_sp` stores the official winning payout price, matching identically on every hit. [Odds Timestamp Checks][时间检查] flag only one fixture (Leeds vs Wolves, 0.08% of the sample) whose Total Goals snapshot timestamp fell 2 minutes 15 seconds after scheduled kick-off at an unchanged 3.75 price; excluding that game yields -13.90% ROI. Historical archives do not record match-by-match single-bet (*danguan*) eligibility, so all figures model theoretical single-match flat stakes, whereas retail parlays compound the take-out across legs.

## 盘口抽水比例与赔率分档校准

Bookmaker Overrounds and Odds-Quintile Calibration

[![五类盘面的庄家抽水比例对比](../figures/web/09_prices.png)](../figures/09_prices.pdf)

对每场比赛的每种玩法，将该玩法全部互斥选项的赔率逐一取倒数相加再减一，得到盘面的超额隐含概率。体彩普通胜平负（1,457 场）中位数为 13.71%，让球胜平负（1,538 场）为 13.73%，总进球数为 20.49%，精确比分为 35.98%；同批比赛的欧洲 Bet365 胜平负（取自 [Football-Data 字段说明](https://www.football-data.co.uk/notes.txt) 中的 `B365H/D/A`）中位数仅为 5.40%。

Summing reciprocal odds minus one across mutually exclusive outcomes yields median overrounds of 13.71% on Sporttery standard 1X2 (1,457 games), 13.73% on Handicap 1X2 (1,538 games), 20.49% on Total Goals, and 35.98% on Correct Score, compared with 5.40% on concurrent Bet365 1X2 prices (`B365H/D/A` from [Football-Data notes](https://www.football-data.co.uk/notes.txt)).

[![五档赔率区间内的实际命中率与体彩保本所需命中率](../figures/web/10_calibration.png)](../figures/10_calibration.pdf)

将 1,239 场可买普通胜平负的比赛按所选赔率由低到高均分五档。蓝点为实测命中率，黑色短竖线为每场三个选项赔率倒数归一化后的市场真实胜率均值，橙点为体彩保本所需的最低命中率均值。由于组内每场命中比赛的具体赔率有高有低，各档实测亏损率会有波动（如 1.46 至 1.92 倍档亏 20.43%，1.94 至 2.90 倍档亏 7.46%，详见[每组实际返还算出的回报率]），但五个赔率档位全部亏损，整体围绕体彩抽水比例上下摆动。

Grouping the 1,239 standard-1X2 picks into five odds quintiles compares realized hit rates (blue dots) against normalized vig-free market win probabilities (black ticks) and Sporttery break-even thresholds (orange dots). Within-bin payout dispersion produces some variation across quintiles (-20.43% ROI in the 1.46-1.92 bin versus -7.46% in the 1.94-2.90 bin; see [Odds-Group Returns][每组实际返还算出的回报率]), yet every quintile finishes negative around Sporttery’s built-in margin.

## 二十队死忠球迷买主队赢的核算口径

Accounting Rules for the 20-Club Loyal-Supporter Backtest

每场开出普通胜平负的比赛分别在主客两队名下各记一笔 100 元买自己的主队赢球的记录，1,457 场对应 2,914 笔投注，100 个球队赛季的场数、胜场与净盈亏均已通过交叉复核。

Every fixture quoting standard 1X2 records two independent 100 CNY win bets, one for the home side and one for the away side, producing 2,914 bets across 1,457 matches and 100 verified club-seasons.

2023/24 赛季最终积分榜按英超官方公告计入[埃弗顿合计扣 8 分](https://www.premierleague.com/en/news/4001861)与[诺丁汉森林扣 4 分](https://www.premierleague.com/en/news/3999776/premier-league-statement)，伯恩茅斯、富勒姆、狼队和埃弗顿依次排在第 12 至第 15 名。按赛季末最终名次给球队分组属于事后归因，用来检验哪些最终排名的球队在赛季过程中被盘口低估，不能直接当作赛季开始前已知的选队指标。全部球队的[逐场记录]与[跨季汇总]均保存在 `results/` 目录。

Final 2023/24 standings incorporate official Premier League points deductions for [Everton (8 points)](https://www.premierleague.com/en/news/4001861) and [Nottingham Forest (4 points)](https://www.premierleague.com/en/news/3999776/premier-league-statement). Grouping clubs by end-of-season rank is an ex-post attribution showing which finishing tiers were underpriced during the campaign rather than an ex-ante trading signal; full [Club Match Logs][逐场记录] and [Cross-Season Summaries][跨季汇总] are archived in `results/`.

## 早年周末留存差异的时段重加权检验

Kick-Off Slot Reweighting Check for Early-Season Archive Survival

前两个赛季因天空体育周日删改周末汇总帖，周日和周一比赛的预测留存率显著高于周六（初版 2021/22 与 2022/23 赛季分别高出 27.76 和 23.72 个百分点，双侧 Fisher 检验 p 值分别为 0.00053 和 0.00013）。追回 61 场早年单场前瞻后，2021/22 赛季周六覆盖率已大幅改善，详细的[按天和时段的全表]列出了修订前后各时段的场数与回报率。

Because Sky Sports edited weekend roundup URLs on Sundays during 2021/22 and 2022/23, Sunday/Monday survival exceeded Saturday by 27.76 and 23.72 percentage points in the initial table (two-sided Fisher exact *p* = 0.00053 and 0.00013). Recovering 61 single-match previews substantially closed the 2021/22 Saturday gap; full counts and returns by day and time slot appear in [Weekday & Slot Breakdown][按天和时段的全表].

为检验各开球时段留存比例不均是否会扭曲赛季整体回报率，本文按各时段在当年体彩结算赛程中的真实场次占比对各组平均投入与平均净盈亏重新加权，并采用按比赛周（每周二至下周一为一簇）分组的贝叶斯自助法重复抽样 20,000 次，计算加权前后回报率差值的 95% 区间。

Reweighting each slot’s mean stake and mean net profit by its true share of that season’s Sporttery-settled schedule tests whether uneven survival distorts annual ROI, using a 20,000-draw matchweek-clustered Bayesian bootstrap (Tuesday-to-Monday clusters) for 95% intervals.

| 样本版本与范围（Scope） | 赛季（Season） | 原始回报率（Raw ROI） | 赛程加权回报率（Reweighted ROI） | 差值（Delta, pp） | 95% 区间（95% CI, pp） |
|---|---|---:|---:|---:|---:|
| 初版，周六至周一（Initial, Sat-Mon） | 2021/22 | -25.46% | -22.18% | +3.27 | -1.88 to +13.71 |
| 初版，周六至周一（Initial, Sat-Mon） | 2022/23 | -28.35% | -31.66% | -3.31 | -7.59 to -0.12 |
| 初版，全周所有时段（Initial, Full Week） | 2021/22 | -29.44% | -30.72% | -1.28 | -6.29 to +6.18 |
| 初版，全周所有时段（Initial, Full Week） | 2022/23 | -24.06% | -21.89% | +2.17 | -4.45 to +8.20 |
| 修订后，全周所有时段（Revised, Full Week） | 2021/22 | -21.30% | -21.63% | -0.33 | -4.48 to +3.74 |
| 修订后，全周所有时段（Revised, Full Week） | 2022/23 | -26.55% | -26.83% | -0.28 | -6.29 to +6.39 |

[![按真实赛程时段比例重加权前后的回报率差值](../figures/web/19_selection.png)](../figures/19_selection.pdf)

修订后的 1,306 场样本上，2021/22 与 2022/23 两个赛季按真实赛程全周重加权后的回报率仅微调 -0.33 和 -0.28 个百分点，95% 区间均稳稳跨过零点，说明剩余少数未找回的场次在开球时段分布上不会对整体亏损结论造成系统性偏差。具体算法见[计算脚本]与[全部结果]。

On the revised 1,306-match sample, full-week schedule reweighting shifts annual ROI by only -0.33 percentage points in 2021/22 and -0.28 percentage points in 2022/23, with both 95% intervals centered across zero, confirming negligible slot-selection bias; see [Analysis Script][计算脚本] and [Selection Results][全部结果].

## 仓库底表说明

Data Snapshot Files

- [赛程和赔率] 保存 1,900 场英超的英国开球时间、完场比分、竞彩编号、让球数、开奖结果及赛前最后一份全盘口赔率快照。
- [原逐场表] 与 [原球队表] 保留初版 1,239 场对照基准，[逐场核对表] 为空表（仅含表头）代表初版算术结算零差错。
- [逐场账本] 保存修订后 1,306 场的预测来源、发布时间、四玩法选择与派奖明细；[赛季分项表] 汇总各季分项盈亏、最大回撤与剔除前三场高赔后的净利。
- [快照提取脚本] 供从上游原始 JSON 与 E0 赛程表重建 `fixtures.csv` 使用，常规复算直接运行根目录下的四条主脚本即可。

- [Fixtures & Odds][赛程和赔率] stores UK kick-off times, full-time scores, Sporttery match codes, handicap lines, winning options, and closing full-board odds snapshots across all 1,900 fixtures.
- [Initial Match Table][原逐场表] and [Initial Club Table][原球队表] preserve the 1,239-match baseline, while an empty [Arithmetic Flags][逐场核对表] confirms zero settlement discrepancies.
- [Revised Match Ledger][逐场账本] records sources, timestamps, four-market picks, and payouts across all 1,306 matches, and [Season Summary][赛季分项表] tabulates market totals, drawdowns, and top-three-trimmed returns.
- [Snapshot Extractor][快照提取脚本] rebuilds `fixtures.csv` from upstream raw JSONs and Football-Data CSVs; standard reproduction runs directly from the committed snapshots via the four root scripts.

[逐场改动]: ../results/changes.csv
[未计入的赛事编号]: ../data/unsettled.csv
[原缺失清单]: ../data/missing_sky_predictions_299.csv
[现在待补的 232 场]: ../results/unresolved.csv
[九列增量表]: ../data/additions.csv
[更正表]: ../data/corrections.csv
[网址、比分、时间和取值依据]: ../data/evidence.csv
[筛选结果]: ../results/sensitivity.csv
[时间检查]: ../results/odds_flags.csv
[每组实际返还算出的回报率]: ../results/odds_groups.csv
[逐场记录]: ../results/club_matches.csv
[跨季汇总]: ../results/clubs_all.csv
[按天和时段的全表]: ../results/weekday.csv
[计算脚本]: ../analysis.py
[全部结果]: ../results/selection.csv
[赛程和赔率]: ../data/fixtures.csv
[原逐场表]: ../data/original.csv
[原球队表]: ../data/original_fans.csv
[逐场核对表]: ../results/arithmetic_flags.csv
[逐场账本]: ../results/matches.csv
[赛季分项表]: ../results/summary.csv
[快照提取脚本]: ../prepare.py
