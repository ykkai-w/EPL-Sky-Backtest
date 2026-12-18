# 跟着天空体育每周的预测结果买中国体育彩票的英超竞猜，能赚多少钱？

How Much Can You Make Following Sky Sports’ Weekly Premier League Predictions on China Sports Lottery?

![斯坦福桥球场看台与赛场插画](figures/stamford-bridge.png)

## 展示视频

Demo Video

[![点击观看展示视频](video/poster.jpg)](video/epl_backtest.mp4)

点击上图观看 1 分 54 秒的展示视频，用动画依次讲清一个预测比分怎么拆成四种买法、样本怎么筛选、五年账本结果、亏损来源，以及死忠球迷买主队赢的回测。

Click the image above to watch the 1-minute-54-second demo video. It animates how one predicted scoreline maps to four bets, how the sample was filtered, the five-season results, where the losses come from, and the loyal-fan backtest.

买足彩的人常有两个念头。一个是跟着英国权威体育媒体的赛前预测买，看看专业分析师能不能帮自己跑赢体彩赔率；另一个是什么分析、赔率都不看，认准自己支持的主队场场买它赢，单纯赌个情绪（本文作者自己）。

Football bettors often have two impulses. One is to follow pre-match predictions from an authoritative British sports outlet to see whether a professional analyst can beat lottery odds; the other is to ignore every preview and price, back one’s own club to win every single week, and bet purely on emotion (the author included).

天空体育（Sky Sports）是英国本土规模最大的体育电视网与足球报道机构，也是全球影响力最广的英超官方持权转播媒体之一。每轮英超开赛前，天空体育官网都会固定发布整轮 10 场比赛的赛前前瞻与精确比分预测，近五个赛季该专栏统一由其常驻足球与博彩分析师 Lewis Jones（专栏名为 Jones Knows）执笔。

Sky Sports is Britain’s largest sports broadcaster and football news outlet, as well as one of the most prominent official Premier League rights-holders worldwide. Ahead of every matchweek, its website publishes pre-match previews and exact scoreline predictions for all ten fixtures, written across the past five seasons by resident football and betting analyst Lewis Jones under his *Jones Knows* column.

本文拉取 2021/22 至 2025/26 连续五个英超赛季的中国体育彩票竞彩足球历史开奖赔率，逐场对齐天空体育每周发布的赛前比分预测，对这两类买法做逐场资金回测，依次回答六个问题。

This study pairs historical closing payouts from China Sports Lottery (*Jingcai Football*) across five complete Premier League seasons (2021/22 to 2025/26) with Sky Sports’ weekly pre-match scoreline predictions, running a match-by-match bankroll backtest on both approaches to answer six questions in sequence.

1. 拿到天空体育给出的一个预测比分，怎么拆成中国体彩的四种买法并核算盈亏？
2. 照着天空体育的预测连续买下来，总账和四种买法各自赚了还是亏了？赚钱的年份靠的是稳定优势还是极少数高赔冷门？
3. 亏钱是因为天空体育预测不准，还是体彩盘口抽水太高？按现实体彩店规则去买，为什么实际亏损往往还会更大？
4. 不看专家预测，死忠球迷场场买自己的主队赢能赚钱吗？如果正好买的是该赛季的英超冠军，会赚得最多吗？
5. 回测覆盖了多少比赛，少数没查到预测的场次会影响结论吗？
6. 怎么在本地用代码复现全部账本，学术界对足彩预测和庄家定价验证过哪些规律？

1. How does a single predicted scoreline from Sky Sports translate into four distinct China Sports Lottery bets, and how are returns settled?
2. Following Sky Sports’ weekly predictions across five seasons, does the bankroll make or lose money overall and in each market, and what drove the lone profitable season?
3. Do the losses stem from poor forecasting by Sky Sports or from the lottery’s built-in margin, and why do real-world retail betting rules make actual losses even steeper?
4. Ignoring expert picks, can a die-hard fan make money backing their own club to win every match, and do supporters of that season’s Premier League champion earn the highest profit?
5. How many fixtures does the dataset cover, and do the few early matches without archived pre-match timestamps bias the findings?
6. How can every ledger and figure be reproduced locally, and what established regularities in the sports economics literature explain these results?

## 一条预测比分，怎么拆成体彩的四种买法？

How Does One Predicted Scoreline Map to Four China Sports Lottery Markets?

![转播席上的赛前比分笔记与体彩投注单](figures/press-box.png)

2024 年 4 月 4 日切尔西主场迎战曼联，天空体育[赛前预测切尔西 3 比 1 获胜](https://news.zhibo8.com/zuqiu/2024-04-02/660bb71e5bb75native.htm)。这场比赛踢到第 99 分钟切尔西还以 2 比 3 落后，帕尔默在第 100 和第 101 分钟连进两球，终场比分定格在 4 比 3。

On 4 April 2024, Chelsea hosted Manchester United at Stamford Bridge, and Sky Sports [predicted a 3-1 home win before kick-off](https://news.zhibo8.com/zuqiu/2024-04-02/660bb71e5bb75native.htm). Chelsea still trailed 2-3 in the 99th minute before Cole Palmer scored twice in the 100th and 101st minutes to seal a 4-3 victory.

[![切尔西 4 比 3 曼联的进球时间走势](figures/web/22_comeback.png)](figures/22_comeback.pdf)

图中每向右一步代表一次进球，蓝色是切尔西，橙色是曼联，进球分钟取自[切尔西官方赛报](https://www.chelseafc.com/en/news/article/match-report-chelsea-4-3-man-united)。靠着补时读秒绝杀，天空体育猜中了切尔西赢球。

Each rightward step in the chart marks a goal, with Chelsea in blue and Manchester United in orange, timed from the [official Chelsea match report](https://www.chelseafc.com/en/news/article/match-report-chelsea-4-3-man-united). Those two stoppage-time goals salvaged Sky Sports’ match-winner call.

按照中国体彩的玩法规则，一条 `3 比 1` 的比分预测可以拆成四种独立买法。设定每场比赛投入 100 元，四种玩法各平分 25 元。当场体彩给切尔西开出让一球盘，预测 `3 比 1` 净胜两球，对应让球胜平负买“让胜”；总进球买“4 球”；精确比分直接买“3 比 1”。终场踢成 `4 比 3`，切尔西只净胜一球，让一球后算“让平”；体彩比分盘不单列 `4 比 3`，按官方规则归入“胜其他”；总进球归入“7 球及以上”。

Under China Sports Lottery rules, a `3-1` scoreline prediction maps directly onto four separate single-match markets. With a flat 100 CNY budget per fixture split into 25 CNY per market, a `3-1` forecast on a match where Sporttery set a `-1` home handicap implies Home Win in standard 1X2, Handicap Home Win (`-1`), Exact Score `3-1`, and `4` Total Goals. Because the match ended `4-3`, Chelsea won by a single goal, settling the `-1` handicap market as a Handicap Draw, Exact Score as “Home Win Other” (`4-3` is not listed individually on Sporttery’s 31-option board), and Total Goals as `7+`.

| 体彩玩法（Market） | 按 3 比 1 买入（Pick） | 4 比 3 实际开奖（Result） | 单项投入（Stake, CNY） | 所选选项赔率（Odds of Pick） | 返还金额（Payout, CNY） |
|---|---|---|---:|---:|---:|
| 普通胜平负（1X2） | 主胜（Home） | 主胜（Home） | 25 | 1.76 | 44.00 |
| 让球胜平负（Handicap -1） | 让胜（H-Win） | 让平（H-Draw） | 25 | 3.18 | 0.00 |
| 精确比分（Correct Score） | 3 比 1（3-1） | 胜其他（Home Other） | 25 | 12.00 | 0.00 |
| 总进球数（Total Goals） | 4 球（4 Goals） | 7 球及以上（7+） | 25 | 3.80 | 0.00 |

四种买法只命中了普通胜平负的主胜，25 元乘以 1.76 倍赔率返还 44 元，单场净亏 56 元。这五年里曼联五次做客斯坦福桥踢联赛，照天空体育赛前比分折算场场亏钱，五场累计净亏 335 元。

Only the standard 1X2 Home Win paid out, returning 44 CNY (`25 × 1.76`) for a net loss of 56 CNY on the match. Across all five Premier League visits by Manchester United to Stamford Bridge in this five-season window, following Sky Sports’ predicted scorelines lost money every single time, for a cumulative loss of 335 CNY.

[![斯坦福桥五次切尔西对曼联的四玩法单场净盈亏](figures/web/01_bridge.png)](figures/01_bridge.pdf)

图中每行是一场切尔西主场对曼联的联赛，前四列是四种买法的单场净盈亏，最后一列是当场合计，蓝色代表盈利，橙色代表亏损。

Each row represents one Chelsea-vs-Manchester United league fixture at Stamford Bridge; the first four columns show net profit or loss in each market and the rightmost column gives the match total, with gains in blue and losses in orange.

全样本回测统一采用这套单场平注口径，每场四项各算 25 元，不倍投也不追加本金。遇到少数实力悬殊、体彩官方按规则停售普通胜平负（只开让球盘）的场次，全样本 1,306 场里仅 67 场（占比 5.1%），普通胜平负记零投入，当场只买其余三项共 75 元。

The full backtest applies this flat-stake single-match settlement rule uniformly, staking 25 CNY per market with no compounding or martingale sizing. In the small minority of lopsided fixtures where Sporttery officially suspended standard non-handicap 1X2 betting and opened only handicap lines (67 of 1,306 matches, or 5.1%), standard 1X2 records zero stake and the remaining three markets are backed for 75 CNY total.

## 跟着天空体育每周的预测连买五年，能赚多少钱？

How Much Do Five Seasons of Sky Sports Predictions Make or Lose?

在 2021/22 至 2025/26 赛季对齐体彩开奖赔率与天空体育赛前预测的 1,306 场英超里，累计投入本金 128,925 元，派奖返还 110,921.75 元，最终净亏 18,003.25 元，总投资回报率为 -13.96%，期间最大资金回撤达 19,387.75 元。

Across the 1,306 Premier League matches from 2021/22 through 2025/26 with matched Sporttery payouts and pre-match Sky Sports scoreline predictions, total capital staked is 128,925 CNY and total payout is 110,921.75 CNY, yielding a net loss of 18,003.25 CNY, an overall return on investment (ROI) of -13.96%, and a maximum peak-to-trough drawdown of 19,387.75 CNY.

[![1,306 场回测的累计净盈亏走势](figures/web/02_balance.png)](figures/02_balance.pdf)

拆到四种具体玩法，五年累计全部亏损。普通胜平负、让球胜平负和总进球数的亏损率都在 -11.7% 到 -12.2% 之间；直接买精确比分亏损最重，1,306 场命中 111 场（命中率 8.50%），单项净亏 6,442.50 元，回报率低至 -19.73%，占去总亏损的三成半以上。

Every one of the four derived markets loses money over the five-season span. Standard 1X2, Handicap 1X2, and Total Goals post similar losses between -11.7% and -12.2%; Exact Score is by far the worst performer, hitting 111 of 1,306 matches (8.50% hit rate) for a net loss of 6,442.50 CNY (-19.73% ROI), accounting for over 35% of total portfolio losses.

| 玩法（Market, 25 CNY/match） | 可买场次（Bets） | 命中场次（Hits） | 命中率（Hit Rate） | 累计投入（Stake, CNY） | 累计返还（Payout, CNY） | 净盈亏（Profit, CNY） | 回报率（ROI） |
|---|---:|---:|---:|---:|---:|---:|---:|
| 普通胜平负（1X2） | 1,239 | 515 | 41.57% | 30,975 | 27,216.00 | -3,759.00 | -12.14% |
| 让球胜平负（Handicap 1X2） | 1,306 | 511 | 39.13% | 32,650 | 28,825.75 | -3,824.25 | -11.71% |
| 精确比分（Correct Score） | 1,306 | 111 | 8.50% | 32,650 | 26,207.50 | -6,442.50 | -19.73% |
| 总进球数（Total Goals） | 1,306 | 272 | 20.83% | 32,650 | 28,672.50 | -3,977.50 | -12.18% |
| 四项合并（Combined, 100 CNY） | 1,306 | - | - | 128,925 | 110,921.75 | -18,003.25 | -13.96% |

[![四种买法各自的累计净盈亏曲线](figures/web/03_markets.png)](figures/03_markets.pdf)

按赛季划分，五个赛季里只有 2023/24 赛季账面盈利，266 场比赛投入 26,100 元，净赚 1,773.75 元（回报率 +6.80%）；其余四个赛季全部亏钱，亏损率落在 -14.17% 到 -26.55% 之间。

Broken down by season, only 2023/24 finishes in the black, earning +1,773.75 CNY on 26,100 CNY staked across 266 matches (+6.80% ROI); the other four seasons all lose between -14.17% and -26.55%.

| 赛季（Season） | 对齐场次（Matches） | 累计投入（Stake, CNY） | 累计返还（Payout, CNY） | 净盈亏（Profit, CNY） | 回报率（ROI） |
|---|---:|---:|---:|---:|---:|
| 2021/22 | 165 | 16,025 | 12,611.00 | -3,414.00 | -21.30% |
| 2022/23 | 194 | 19,100 | 14,028.75 | -5,071.25 | -26.55% |
| 2023/24 | 266 | 26,100 | 27,873.75 | +1,773.75 | +6.80% |
| 2024/25 | 346 | 34,300 | 29,440.75 | -4,859.25 | -14.17% |
| 2025/26 | 335 | 33,400 | 26,967.50 | -6,432.50 | -19.26% |

[![各赛季四种买法的投资回报率矩阵](figures/web/04_seasons.png)](figures/04_seasons.pdf)

2023/24 赛季精确比分和总进球两项合赚 2,185 元，查对逐场明细，全年 266 场的正收益完全由其中三场高赔冷门命中贡献。

In 2023/24, Correct Score and Total Goals combined for +2,185 CNY, and the match-level ledger shows that the entire full-season profit came from just three high-odds exact scoreline hits.

| 比赛日期（Date） | 对阵（Fixture） | 预测与终场比分（Score） | 单场净盈亏（Net Profit, CNY） |
|---|---|---|---:|
| 2023-09-17 | [伯恩茅斯对切尔西（Bournemouth vs Chelsea）](https://news.zhibo8.com/zuqiu/2023-09-15/65041fc4772c4native.htm) | 0-0 | +791.25 |
| 2024-04-24 | [曼联对谢菲联（Man United vs Sheffield Utd）](https://news.zhibo8.com/zuqiu/2024-04-23/662782b707f7bnative.htm) | 4-2 | +980.00 |
| 2024-05-05 | [利物浦对热刺（Liverpool vs Tottenham）](https://news.zhibo8.com/zuqiu/2024-05-03/6634957717b8bnative.htm) | 4-2 | +742.00 |

曼联 4 比 2 谢菲联一场四项全中，单是 28 倍的精确比分就让 25 元拿回 700 元。这三场球（仅占当年场次的 1.1%）合计净赚 2,513.25 元；把这三场从 2023/24 赛季账本里剔除，当年其余 263 场比赛合计净亏 739.50 元。若从全部 1,306 场里剔除单场净赚最高的三场球，五年总亏损会从 18,003.25 元扩大到 20,622.75 元。

Manchester United’s 4-2 win over Sheffield United swept all four markets, with 28.00 odds on Correct Score alone returning 700 CNY from a 25 CNY stake. Those three fixtures (1.1% of the season sample) generated +2,513.25 CNY; removing them turns the remaining 263 matches of 2023/24 into a net loss of 739.50 CNY. Removing the top three single-match winners across all 1,306 fixtures widens the five-season net loss from 18,003.25 CNY to 20,622.75 CNY.

[![2023/24 赛季完整曲线与剔除前三场高赔命中后的盈亏对比](figures/web/05_three_matches.png)](figures/05_three_matches.pdf)

图中蓝线是 2023/24 赛季全部 266 场的累计盈亏，橙线是剔除上述三场比赛后的走势。9 月那场 0 比 0 先让两条线分开，四月下旬和五月初的两场 `4 比 2` 又把差距拉大。

The blue curve tracks all 266 matches in 2023/24, while the orange curve removes the stake and payout of those three fixtures. The September 0-0 first separates the two paths, and the two `4-2` results in late April and early May widen the gap.

## 亏钱是因为天空体育预测不准，还是体彩抽水太高？现实去店里买为什么往往亏得更多？

Is the Loss Driven by Inaccurate Forecasts or High Lottery Margins, and Why Do Real-World Retail Rules Increase Losses?

在 1,306 场有效预测里，专栏主笔 Lewis Jones 明显偏爱温和比分。他写得最多的是 `1 比 1`，累计猜了 200 次，但这 200 场球终场真踢成 `1 比 1` 的只有 22 场，踢成主队 `1 比 0` 小胜的同样有 22 场；他猜主队 `1 比 2` 输球达 170 次，实际打出 `1 比 2` 的只有 86 场。

Across 1,306 predictions, columnist Lewis Jones clusters heavily on moderate scorelines. His single most frequent call is `1-1`, written 200 times, yet only 22 of those 200 matches actually ended `1-1` (the exact same count as `1-0` home wins); he predicted `1-2` away wins 170 times compared with just 86 actual occurrences.

[![天空体育预测比分与英超实际完场比分的频数对比](figures/web/06_scorelines.png)](figures/06_scorelines.pdf)

左图是赛前预测频数，右图是实际完场比分频数，纵轴为主队进球，横轴为客队进球。按总进球数统计，他有 775 场把总进球猜在 2 球或 3 球，占全部预测的 59.3%，而英超实际落在这两档的只有 598 场（占 45.8%）；5 球及以上的大比分场次他只猜了 89 次（6.8%），实际踢出了 231 场（17.7%）。2023/24 赛季英超场均进球创下历史峰值，大量比赛打出中大比分，恰好撞上他少数往 3 到 4 球猜的场次。

Predicted frequencies appear on the left and actual full-time scorelines on the right, indexed by home goals vertically and away goals horizontally. Aggregated by total goals, Jones placed 775 of his 1,306 forecasts (59.3%) on 2 or 3 goals, versus 598 actual matches (45.8%), while calling 5+ goals only 89 times (6.8%) against 231 actual high-scoring games (17.7%). In 2023/24, Premier League scoring hit an all-time high, aligning unusually well with the fixtures where he ventured 3-to-4-goal predictions.

[![预测总进球与实际总进球的场次分布对比](figures/web/08_goals.png)](figures/08_goals.pdf)

把同场比赛、同一玩法所有互斥选项的赔率取倒数再相加，超出 100% 的部分就是盘面的超额隐含概率，用来衡量庄家的抽水比例。将体彩完场结算盘面与同场欧洲主流机构 Bet365 的胜平负赔率并排核算，不同玩法的抽水差距很大。

Summing the reciprocal odds across all mutually exclusive outcomes in a market and subtracting 100% yields the bookmaker’s overround, a direct measure of the built-in margin. Comparing Sporttery’s closing boards against concurrent European Bet365 1X2 closing odds on the same fixtures reveals wide structural differences in margin across markets.

[![欧洲盘口与中国体彩各类玩法的超额隐含概率对比](figures/web/09_prices.png)](figures/09_prices.pdf)

图中圆点是中位数，横线覆盖第 5 至第 95 百分位。欧洲 Bet365 胜平负的超额隐含概率中位数仅为 5.40%（对应约 94.9% 的返奖率）；中国体彩普通胜平负和让球胜平负升至 13.71% 与 13.73%（理论返奖率约 88%），8 个选项的总进球盘升至 20.49%（理论返奖率约 83%），31 个选项的精确比分盘高达 35.98%（理论返奖率仅约 73.5%）。对照上一节四种买法的实测回报率，胜平负、让球和总进球亏 12% 左右，精确比分亏近 20%，亏损幅度与各玩法的抽水高低一一对应。

Dots mark median overrounds and horizontal bars span the 5th to 95th percentiles. Bet365’s 1X2 median overround is just 5.40% (roughly a 94.9% theoretical payout ratio); China Sports Lottery rises to 13.71% on standard 1X2 and 13.73% on Handicap 1X2 (~88% payout), 20.49% on the 8-option Total Goals board (~83% payout), and 35.98% on the 31-option Correct Score board (~73.5% payout). The realized backtest losses of roughly 12% on 1X2, Handicap, and Total Goals versus nearly 20% on Correct Score mirror the exact ranking of these built-in margins.

将可买普通胜平负的 1,239 场比赛按所选方向的体彩赔率由低到高均分五档，可以单独检验分析师对胜负冷热的判断水平。

Splitting the 1,239 standard 1X2 bets into five equal quintiles ordered by the selected Sporttery odds separates forecasting calibration from the lottery margin.

[![五档赔率区间内的实际命中率、市场真实胜率与体彩保本所需命中率](figures/web/10_calibration.png)](figures/10_calibration.pdf)

图中蓝点是琼斯的实际命中率，黑色短竖线是扣除抽水后的市场真实胜率，橙点是在体彩保本所需的最低命中率。从 1.09 至 1.45 倍的低赔热门档，一直到 3.62 至 12.00 倍的高赔冷门档，蓝点和黑色短线大体重合（五档实测命中率依次为 69.8%、48.6%、40.3%、28.0% 和 19.8%，扣除抽水后的市场真实胜率依次为 69.1%、53.4%、37.7%、27.1% 和 19.8%），但每一档都压在橙点左侧。分析师对胜负概率的判断跟市场真实定价大体一致，亏掉的钱主要就是体彩每场抽走的那部分比例。

Blue dots mark Jones’s realized hit rates, short black vertical ticks mark normalized vig-free market win probabilities, and orange dots mark the break-even hit rates required on Sporttery’s prices. From the shortest-priced favorites (1.09 to 1.45) to longshots (3.62 to 12.00), his realized hit rates (69.8%, 48.6%, 40.3%, 28.0%, and 19.8%) broadly track vig-free market probabilities (69.1%, 53.4%, 37.7%, 27.1%, and 19.8%) while falling consistently short of the orange break-even thresholds. The analyst’s directional assessments are well aligned with market probabilities; the losses correspond directly to the lottery’s take-out.

上述 -13.96% 仍是假设每场都能单场购买的理论平注损耗，线下体彩店的真实购彩亏损往往比这一数字更大。体彩没开“单关”的玩法不能单场买，必须至少挑两场比赛绑成“2串1”过关。历史接口只有一个整场的单关标记，1,306 场里有 417 场标为可单关，这个标记不区分具体玩法，所以本文没有逐项还原当时每种玩法能否单买。单场约 88% 的理论返奖率两场相乘后，串关返奖率直接跌到 77% 上下，三场串关只剩约 68%，每一关抽水按乘法叠加上升。现实购彩者又常去串三四场搏高倍，或追买抽水达 36% 的冷门比分，长期实际资金损耗显著高于单场平注回测。

Even this -13.96% figure reflects a theoretical single-match flat-stake simulation; actual retail bettors at offline lottery shops face steeper losses. Markets not open for single-match (*danguan*) betting must be combined into at least a two-leg parlay (*2-chuan-1*). The historical feed carries only a match-level single-bet flag, set on 417 of the 1,306 fixtures and not broken down by market, so the backtest does not reconstruct per-market eligibility. Multiplying two ~88%-payout legs drops the effective theoretical payout ratio to roughly 77%, and a three-leg parlay drops it to roughly 68%, compounding the margin multiplicatively. Because retail bettors frequently string together three- or four-leg accumulators or chase Correct Score longshots carrying a 36% overround, realized retail losses run substantially deeper than single-match flat-stake estimates.

## 不看专家预测，死忠球迷场场买自己的主队赢能赚钱吗？如果正好买的是该赛季的英超冠军，会赚得最多吗？

Can Die-Hard Fans Profit by Backing Their Own Club Every Week, and Do Supporters of That Season’s Champion Earn the Most?

![看台上围着球队围巾翻看收益折线册的死忠球迷](figures/terrace-fan.png)

抛开赛前媒体分析，假设每支英超球队各有一名死忠球迷，不论主客场，只要体彩开出普通胜平负就固定花 100 元买自己的主队赢。这项回测不依赖媒体预测记录，完整覆盖了五年内体彩开出普通胜平负的全部 1,457 场英超赛事（零缺失，合计 100 个球队赛季、2,914 笔投注）。

Setting media forecasts aside, suppose each Premier League club has a die-hard supporter who stakes a flat 100 CNY on their own club to win in standard 1X2, home and away, whenever Sporttery opens the market. Independent of Sky Sports’ archives, this backtest covers 100% of the 1,457 Sporttery-settled Premier League fixtures with standard 1X2 odds across the five seasons (zero missing games, 100 club-seasons, and 2,914 bets).

传统豪门里亏得最惨的是笔者主队切尔西。五个赛季 190 场英超联赛里，体彩给切尔西开出普通胜平负的有 165 场，切尔西赢下 66 场，死忠球迷累计投入 16,500 元，最终净亏 5,972 元，回报率 -36.19%，在五年出场过的全部 27 支英超球队里排在末位。

Among traditional big clubs, the heaviest losses fall on Chelsea, the author’s own club. Across 190 league fixtures over five seasons, Sporttery opened standard 1X2 on 165 Chelsea matches; Chelsea won 66, leaving a loyal backer down 5,972 CNY on 16,500 CNY staked (-36.19% ROI), dead last among all 27 clubs that appeared in the Premier League during the five-year window.

[![切尔西 190 场英超联赛逐场买赢结果](figures/web/20_chelsea.png)](figures/20_chelsea.pdf)

图中按比赛时间排开切尔西每季 38 场联赛，蓝色是赢球拿钱，橙色是平局或输球亏掉 100 元，灰色是体彩未开盘或停售普通胜平负。切尔西长期挂着传统豪门招牌，庄家给的赢球赔率普遍偏低，球队却在好几个赛季踢出中游战绩，单是 2022/23 赛季 35 场只赢 10 场就亏掉 1,978 元。

Chelsea’s 38 league fixtures per season are arranged chronologically, with wins in blue, draws or losses in orange, and unquoted or suspended 1X2 matches in grey. Priced persistently like a heavyweight while delivering mid-table finishes across multiple campaigns, Chelsea cost a flat-stake backer 1,978 CNY in 2022/23 alone (10 wins from 35 quoted matches).

[![切尔西与阿斯顿维拉死忠球迷的累计净盈亏走势对比](figures/web/15_club_paths.png)](figures/15_club_paths.pdf)

连续五个赛季留在英超的 14 支常驻球队里，五年总账录得正收益的只有阿斯顿维拉一家（151 场赢下 71 场，净赚 2,044 元，回报率 +13.54%）。算上五年内踢满四个赛季的球队，也只有伯恩茅斯（净赚 1,006 元，+8.45%）和诺丁汉森林（净赚 827 元，+6.78%）跑赢抽水。英超传统六强的死忠球迷五年全部亏钱，阿森纳（-8.65%）、曼联（-12.56%）、热刺（-14.26%）、曼城（-15.46%）、利物浦（-16.32%）与切尔西（-36.19%）无一幸免。

Among the 14 ever-present clubs across all five Premier League seasons, Aston Villa is the sole net winner (71 wins in 151 quoted matches, +2,044 CNY, +13.54% ROI). Extending to clubs present for four of the five seasons adds only Bournemouth (+1,006 CNY, +8.45%) and Nottingham Forest (+827 CNY, +6.78%) in positive territory. Backers of every traditional “Big Six” club lose money over the five years, including Arsenal (-8.65%), Manchester United (-12.56%), Tottenham (-14.26%), Manchester City (-15.46%), Liverpool (-16.32%), and Chelsea (-36.19%).

[![连续五个赛季留在英超的 14 支球队死忠总回报率与单季波动区间](figures/web/13_ever_present.png)](figures/13_ever_present.pdf)

图中蓝点是五季合并总回报率，横线段连接该队单季回报率的最低值与最高值，14 个蓝点只有维拉落在零轴右侧。

Blue dots indicate five-season aggregate ROI and horizontal segments span each club’s worst and best single-season ROI; Aston Villa is the only blue dot to the right of zero.

如果某位球迷支持的主队恰好夺得该赛季英超冠军，直觉上似乎应该赚得最多。实际回测下来，连续五年当季英超冠军的死忠球迷全部亏钱，当年盈利排名全都停在第 8 到第 11 名的中游位置。

Intuition might suggest that backing the club that goes on to lift that season’s Premier League trophy should yield the highest profit. In the backtest, supporters of the reigning champion lose money in every single one of the five seasons, finishing between 8th and 11th out of 20 clubs in annual betting profit.

| 赛季（Season） | 当季冠军（Champion） | 可买场次（Quoted / Suspended） | 猜中胜场（Wins） | 获胜均赔（Mean Win Odds） | 冠军球迷净盈亏（Champion ROI） | 同季最赚钱球队（Top Earner & Rank） | 榜首球迷净盈亏（Top ROI） |
|---|---|---:|---:|---:|---:|---|---:|
| 2021/22 | 曼城（Man City） | 15（停售 13） | 9 | 1.47 | -177 元（-11.80%） | 热刺（Tottenham, 4th） | +1,137 元（+45.48%） |
| 2022/23 | 曼城（Man City） | 23（停售 10） | 16 | 1.34 | -153 元（-6.65%） | 阿斯顿维拉（Aston Villa, 7th） | +916 元（+27.76%） |
| 2023/24 | 曼城（Man City） | 24（停售 12） | 16 | 1.30 | -314 元（-13.08%） | 阿斯顿维拉（Aston Villa, 4th） | +679 元（+21.90%） |
| 2024/25 | 利物浦（Liverpool） | 33（停售 3） | 21 | 1.36 | -439 元（-13.30%） | 诺丁汉森林（Nottingham Forest, 7th） | +1,744 元（+48.44%） |
| 2025/26 | 阿森纳（Arsenal） | 31（停售 2） | 20 | 1.39 | -312 元（-10.06%） | 桑德兰（Sunderland, 7th） | +1,792 元（+52.71%） |

[![历年英超冠军球迷与当季最赚钱球队球迷的净盈亏对比](figures/web/11_champions.png)](figures/11_champions.pdf)

买当季冠军赢球赚不到钱，卡在两重限制上。第一重是**强弱悬殊场次停售普通胜平负**，每逢曼城这类争冠强队主场迎战下游弱队、赢面极大时，体彩常直接停售普通胜平负，只开让一球或让两球；五年间曼城有 43 场实力悬殊的比赛买不到不让球主胜，2021/22 赛季体彩开盘的 28 场曼城联赛就被停售了 13 场，仅剩 15 场可买。第二重是**强队低赔挤压**，剩下能买到的多是强强对话或客场硬仗，庄家早已把冠军实力与球迷热度算进赔率，冠军赢球平均赔率压低在 1.30 到 1.47 之间。2022/23 赛季曼城可买的 23 场赢下 16 场，胜率接近七成，但这 16 场胜仗合计只净赚 547 元，其余 7 场平负亏掉 700 元，总账仍倒贴 153 元。

Two structural frictions wipe out returns on title winners. First, **selective suspension of non-handicap 1X2 on heavy mismatches** removes their surest wins; whenever a dominant side like Manchester City hosts a relegation candidate, Sporttery routinely suspends standard 1X2 and quotes only `-1` or `-2` handicap lines, removing 43 lopsided City matches over five seasons (including 13 of 28 settled City fixtures in 2021/22, leaving just 15 bettable games). Second, **compressed favorite odds** leave almost no cushion on the remaining away tests and top-six clashes, with champions’ winning odds averaging just 1.30 to 1.47. In 2022/23, Manchester City won 16 of their 23 quoted matches (nearly a 70% win rate), yet those 16 victories netted only +547 CNY while the 7 draws and defeats lost 700 CNY, ending at -153 CNY.

反过来，每年场场买主队赢能拿到高回报的，清一色是**实际排名大幅超出季前市场预期的中上游黑马**。从孔蒂中途接手冲进前四的热刺、埃梅里治下连年爬升的阿斯顿维拉，到从保级预期冲到联赛第 7 名的诺丁汉森林（+48.44%）和升班马桑德兰（+52.71%），庄家在赛季前半程还没来得及把它们的赢球赔率压下来，球迷赚到的正是球队成绩冲上来之后、赔率尚未下调的那段赔率差。

Conversely, the top-earning clubs each year are invariably **upper-mid-table dark horses that outperformed pre-season market expectations by a wide margin**. From Tottenham surging into the top four under Antonio Conte and Aston Villa’s back-to-back climbs under Unai Emery, to pre-season relegation candidates Nottingham Forest (+48.44% ROI) and newly promoted Sunderland (+52.71% ROI) finishing 7th, backers captured generous win prices before oddsmakers fully adjusted downward to reflect their improved form.

[![100 个球队赛季的最终联赛排名与死忠买赢回报率分布](figures/web/12_rank.png)](figures/12_rank.pdf)

把 100 个球队赛季按季末最终名次铺开，蓝点是五届冠军，橙色菱形是各季最赚钱的黑马。第 1 名被低赔和停售压在零轴下方，第 17 至第 20 名的保级降级队因胜场过少落在 -30% 到 -70% 的深亏区，回报率最高点落在联赛第 6 到第 8 名的黑马区间。

Plotting all 100 club-seasons against final league position places all five champions (blue dots) below zero due to compressed odds and suspended mismatches, while relegation-zone sides (17th to 20th) sink to -30% through -70% from scarce wins; peak returns cluster around 6th to 8th place (orange diamonds).

取两边均开售普通胜平负的同一批比赛，改按欧洲低抽水的 Bet365 赔率重算，两种赔率的差别就更清楚了。在低抽水欧赔下，买英超前四名强队赢球尚能取得 +4.37% 的微利，换到体彩高抽水盘面后直接翻转为 -5.01% 的净亏损；只有第 5 至第 8 名黑马梯队在两套赔率下都能维持正回报。

Re-settling the exact same subset of standard-1X2 matches at low-margin European Bet365 closing odds highlights the regime gap. Top-four clubs generate a modest +4.37% gain under Bet365 prices, which flips to a -5.01% loss under Sporttery’s higher take-out; only the 5th-to-8th-place dark-horse tier stays profitable across both pricing regimes.

[![同一批比赛在体彩盘口与欧洲 Bet365 盘口下的各排名梯队回报率对比](figures/web/16_common.png)](figures/16_common.pdf)

## 回测覆盖了多少比赛？少数没查到预测的场次会影响结论吗？

How Many Matches Are Covered, and Do the Few Missing Early Forecasts Affect the Conclusions?

五个赛季共有 1,900 场英超联赛。死忠球迷买主队赢的回测已 100% 覆盖体彩开售普通胜平负的全部 1,457 场比赛；天空体育四玩法回测的有效样本为 1,306 场，覆盖了体彩全部 1,538 场完场结算英超的 84.9%，其中最近两个赛季（2024/25 与 2025/26）的覆盖率分别达到 96.4%（346/359）和 98.5%（335/340）。

Five Premier League seasons comprise 1,900 fixtures in total. The die-hard fan backtest covers 100% of the 1,457 Sporttery matches that quoted standard 1X2 odds, while the four-market Sky Sports backtest covers 1,306 of the 1,538 Sporttery-settled fixtures (84.9%), reaching 96.4% (346/359) in 2024/25 and 98.5% (335/340) in 2025/26.

其余没进四玩法回测账本的比赛只有两类情况。第一类是体彩未开盘的 362 场英超，其中 346 场因开球时间落入国内夜间停售窗口（如 2021/22 赛季体彩缩短营业时间，全年仅开盘结算 220 场）本身不存在体彩成交赔率，另 16 个赛事编号因临时延期或取消按官方退票处理。

Fixtures outside the 1,306-match ledger fall into just two categories. First, 362 Premier League matches have no settled Sporttery prices because 346 kicked off during domestic overnight sales-suspension hours (particularly in 2021/22, when shortened shop hours left only 220 settled fixtures) and 16 match codes were voided or refunded after postponements.

第二类是体彩已结算但暂缺可靠开球前时间戳的少数场次，共 232 场（占体彩结算场次的 15.1%），主要集中在前两个赛季。早年天空体育周五在同一网址发布整轮 10 场预测后，周日清晨常直接在原页面删去周六已完赛场次，仅保留周日与周一待赛部分。本文通过检索早年单场前瞻报道额外追回了 73 场（例如 2021 年[利物浦对水晶宫](https://www.skysports.com/football/news/12408830/liverpool-vs-crystal-palace-premier-league-preview-team-news-stats-prediction-kick-off-time)的单场赛前报道），对剩余无法严格证实发布时间早于开球时刻的少数记录一律留空并公开于 `results/unresolved.csv`，杜绝赛后数据污染。

Second, a minority of 232 Sporttery-settled matches (15.1%), concentrated in the first two seasons, lack verifiable pre-kickoff prediction timestamps. In earlier campaigns, Sky Sports published all ten weekend predictions on a single URL on Friday and overwrote the page on Sunday morning to remove finished Saturday fixtures. Searching individual single-match preview pages recovered 73 of those games (such as the 2021 [Liverpool vs Crystal Palace preview](https://www.skysports.com/football/news/12408830/liverpool-vs-crystal-palace-premier-league-preview-team-news-stats-prediction-kick-off-time)); any remaining fixture without strict pre-kickoff timestamp proof is left blank and listed in `results/unresolved.csv` to prevent look-ahead contamination.

[![1,900 场英超赛程的数据覆盖与样本分布图](figures/web/21_fixtures.png)](figures/21_fixtures.pdf)

图中每一小格代表一场英超联赛，每季按开球先后排成五行。蓝色与橙色是已核实入库的 1,306 场有效预测（橙色为从单场前瞻额外追回的 73 场），深灰色是暂缺开球前时间戳的 232 场，浅灰色是体彩未开盘结算的 362 场。

Each cell represents one Premier League fixture ordered chronologically across five rows per season: verified predictions appear in blue and orange (with the 73 newly recovered single-match previews in orange), the 232 unresolved fixtures in dark grey, and the 362 fixtures without Sporttery settlement in light grey.

针对前两个赛季周日与周一预测留存率高于周六的现象，本文按各开球时段在当年体彩真实赛程中的场次比例做了重加权偏差检验。重加权后 2021/22 和 2022/23 赛季的全周回报率分别仅微调 -0.33 和 -0.28 个百分点；进一步剔除网页最后修改时间晚于开球的原帖后（剩余 1,176 场），总回报率为 -14.04%，结论高度稳健。完整的时间戳核验与分组自助法区间估计见[数据审计与结算细则][数据审计]。

Because Sunday and Monday predictions survived at higher rates than Saturday fixtures in the first two seasons, reweighting observed returns by each kick-off slot’s true share of the Sporttery schedule tests for selection bias. Full-week reweighted ROI shifts by just -0.33 percentage points in 2021/22 and -0.28 percentage points in 2022/23; excluding all original Sky pages whose last-modified timestamp postdates kick-off (leaving 1,176 matches) yields an almost identical -14.04% ROI. Full timestamp audit rules and cluster-bootstrap intervals are documented in [Data Audit & Settlement Rules][数据审计].

## 仓库文件、本地复现与参考文献

Repository Contents, Local Reproduction, and References

仓库完整保留了逐场核查底表、回测脚本与全部 24 张数据图（含 1200 DPI 高清 PNG 与矢量 PDF）。

The repository includes match-level audit ledgers, reproduction scripts, and all 24 data figures (both 1,200 DPI PNGs and vector PDFs).

- [全部 24 张数据图画廊](docs/figures.md) 汇总全套回测走势图、比分分布矩阵、赔率抽水对比与覆盖率检验图。
- [数据审计与结算细则](docs/audit.md) 记录赛前时间戳核验标准、体彩四玩法换算边界与时段重加权偏差检验。
- [逐场回测总账本](results/matches.csv) 收录 1,306 场比赛的开球时间、天空体育预测比分、原文链接、体彩让球数及四种买法逐场投入与盈亏。
- [球队死忠逐季账本](results/clubs.csv) 与 [跨季汇总表](results/clubs_all.csv) 收录 27 支英超球队共 100 个球队赛季在体彩赔率与欧洲赔率下场场买主队赢的收益明细。
- [待补预测清单](results/unresolved.csv) 收录体彩已结算但暂缺开球前可靠预测记录的 232 场少数空缺场次。

- [Gallery of All 24 Figures](docs/figures.md) compiles every cumulative P&L curve, scoreline matrix, margin comparison, and coverage diagnostic.
- [Data Audit & Settlement Rules](docs/audit.md) details pre-kickoff timestamp verification, four-market settlement rules, and slot-reweighting bias checks.
- [Match-Level Backtest Ledger](results/matches.csv) records kick-off times, Sky Sports predicted scorelines, source URLs, handicap lines, and per-market stakes and payouts across all 1,306 fixtures.
- [Club-Season Supporter Ledger](results/clubs.csv) and [Cross-Season Club Summary](results/clubs_all.csv) report loyal-fan flat-stake returns across 27 clubs and 100 club-seasons under both Sporttery and European Bet365 odds.
- [Unresolved Fixtures List](results/unresolved.csv) logs the 232 Sporttery-settled matches still awaiting verifiable pre-kickoff scoreline timestamps.

在本地安装 Python 3.11 及以上版本（绘图需系统具备 Times New Roman 字体），在仓库根目录依次执行以下命令即可从快照数据完整复算全部 CSV 结果与图表，并跑通一致性校验。

With Python 3.11+ installed (and Times New Roman available for figure rendering), run the following commands from the repository root to regenerate every CSV table and figure from the archived data snapshots and run the full consistency check.

```bash
python -m pip install -r requirements.txt
python backtest.py
python analysis.py
python plots.py
python verify.py
```

英超官方赛果与欧洲参考赔率取自 [Football-Data](https://www.football-data.co.uk/englandm.php)，竞彩历史开奖与盘口赔率取自[中国竞彩网](https://www.sporttery.cn/)。文中三幅球场与看台场景插画由图像模型生成，24 张数据图表由 `plots.py` 直接渲染输出。

Official Premier League results and European reference odds are sourced from [Football-Data](https://www.football-data.co.uk/englandm.php), and historical lottery payouts and closing boards are sourced from [China Sports Lottery](https://www.sporttery.cn/). The three editorial stadium and terrace illustrations were generated with an image model, while all 24 data figures are rendered directly by `plots.py`.

围绕媒体专家预测、固定赔率抽水定价与球迷购彩行为，体育经济学与行为金融学已有不少扎实的实证文献可以与本次回测对照，每篇文献的具体结论见[相关研究导读][研究导读]。

Empirical studies in sports economics and behavioral finance have examined media tipster accuracy, fixed-odds bookmaker pricing, and supporter betting biases in detail; see [Guide to Related Literature][研究导读] for notes connecting each paper to these findings.

1. Pope, P. F., & Peel, D. A. (1989). Information, prices and efficiency in a fixed-odds betting market. *Economica*, 56(223), 323-341.
2. Dixon, M. J., & Coles, S. G. (1997). Modelling association football scores and inefficiencies in the football betting market. *Journal of the Royal Statistical Society, Series C (Applied Statistics)*, 46(2), 265-280.
3. Forrest, D., & Simmons, R. (2000). Forecasting sport, the behaviour and performance of football tipsters. *International Journal of Forecasting*, 16(3), 317-331.
4. Kuypers, T. (2000). Information and efficiency, an empirical study of a fixed odds betting market. *Applied Economics*, 32(11), 1353-1363.
5. Levitt, S. D. (2004). Why are gambling markets organised so differently from financial markets? *The Economic Journal*, 114(495), 223-246.
6. Forrest, D., Goddard, J., & Simmons, R. (2005). Odds-setters as forecasters, the case of English football. *International Journal of Forecasting*, 21(3), 551-564.
7. Franck, E., Verbeek, E., & Nuesch, S. (2011). Sentimental preferences and the organizational regime of betting markets. *Southern Economic Journal*, 78(2), 502-518.
8. Buhagiar, R., Cortis, D., & Newall, P. W. S. (2018). Why do some soccer bettors lose more money than others? *Journal of Behavioral and Experimental Finance*, 18, 85-93.
9. Angelini, G., & De Angelis, L. (2019). Efficiency of online football betting markets. *International Journal of Forecasting*, 35(2), 712-721.

[数据审计]: docs/audit.md
[研究导读]: docs/reading.md
