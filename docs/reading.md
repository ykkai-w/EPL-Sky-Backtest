# 相关研究导读

Guide to Related Literature

[回到正文](../README.md) · [数据与结算说明](audit.md)

下面九篇体育经济学与博彩市场文献，分别从专家预测能力、庄家抽水定价和真实购彩者亏损机制三个角度，解释了本次回测里验证出的几条核心规律。

The nine sports economics and betting-market studies below explain the core patterns verified in this backtest from three angles, covering media tipster accuracy, bookmaker overround pricing, and the mechanisms that amplify losses for real-world bettors.

## 媒体专家的公开预测能跑赢庄家赔率吗？

Can Public Predictions by Media Experts Beat Bookmaker Odds?

Forrest 与 Simmons（2000）追踪了英国主流报刊足球专栏预测员的长期推荐记录，发现媒体专家一旦扣除盘口赔率里已经包含的公开信息，并不能稳定击败庄家定价。Forrest、Goddard 与 Simmons（2005）进一步把统计预测模型与庄家临场赔率正面对比，证明赔率制定者已经把伤停消息、近期状态和市场资金流向吸纳进赔率，是最难凭公开信息战胜的基准。Dixon 与 Coles（1997）建立了足球比分联合泊松分布的经典模型，专门修正了 0 比 0、1 比 0、1 比 1 等低比分场次的相关性，也是把单场比分预测映射为胜平负、让球和总进球概率的数理基础。

Forrest and Simmons (2000) evaluated long-run newspaper football tipster records in England and showed that public pundits fail to beat bookmaker prices once public information already embedded in odds is accounted for. Forrest, Goddard, and Simmons (2005) compared statistical forecasting models directly against closing bookmaker odds, demonstrating that odds-setters aggregate injury news, recent form, and money flow into a benchmark rarely beaten by public forecasts. Dixon and Coles (1997) formulated the classic bivariate Poisson model of football scorelines with dependence adjustments on low-scoring outcomes (`0-0`, `1-0`, `0-1`, `1-1`), providing the probabilistic foundation for mapping exact scorelines onto 1X2, handicap, and total-goals markets.

- Forrest 与 Simmons（2000）。[Forecasting sport, the behaviour and performance of football tipsters](https://www.sciencedirect.com/science/article/pii/S0169207000000509). *International Journal of Forecasting*, 16(3), 317-331.
- Forrest、Goddard 与 Simmons（2005）。[Odds-setters as forecasters, the case of English football](https://www.sciencedirect.com/science/article/pii/S0169207005000300). *International Journal of Forecasting*, 21(3), 551-564.
- Dixon 与 Coles（1997）。[Modelling association football scores and inefficiencies in the football betting market](https://doi.org/10.1111/1467-9876.00065). *Journal of the Royal Statistical Society, Series C*, 46(2), 265-280.

## 庄家怎么定赔率，盘口抽水如何吃掉长期收益？

How Do Bookmakers Set Prices, and How Does the Overround Erode Long-Run Returns?

Pope 与 Peel（1989）和 Kuypers（2000）奠定了英国足球固定赔率市场有效性的实证检验框架，指出哪怕买方对比赛胜率有合理判断，只要预测优势跨不过盘面的超额隐含概率（庄家抽水），长期期望回报依然为负。Levitt（2004）揭示了体育庄家与金融市场做市商的根本差异，庄家并不强求多空注额完全平衡，反而会顺着大众偏好主动压低热门方赔率来扩大净利。Angelini 与 De Angelis（2019）用欧洲在线博彩数据重验了这一结论，显示低抽水竞争盘口已高度有效，而在高抽水玩法（如本文超额隐含概率中位数高达 35.98% 的体彩精确比分盘）里，买方几乎没有长期盈利空间。

Pope and Peel (1989) and Kuypers (2000) established the empirical testing framework for fixed-odds football market efficiency, showing that even reasonably calibrated probability assessments yield negative expected returns whenever the forecaster’s edge is smaller than the bookmaker’s overround. Levitt (2004) showed why sportsbooks differ fundamentally from financial market-makers, deliberately shading prices against public favorites rather than balancing order flow passively. Angelini and De Angelis (2019) updated these efficiency tests across modern online bookmakers, confirming tight efficiency in low-margin markets and virtually insurmountable hurdles in high-overround boards such as Sporttery’s 35.98%-overround Correct Score market.

- Pope 与 Peel（1989）。[Information, prices and efficiency in a fixed-odds betting market](https://research.lancaster-university.uk/en/publications/information-prices-and-efficiency-in-a-fixed-odds-betting-market/). *Economica*, 56(223), 323-341.
- Kuypers（2000）。[Information and efficiency, an empirical study of a fixed odds betting market](https://doi.org/10.1080/00036840050151449). *Applied Economics*, 32(11), 1353-1363.
- Levitt（2004）。[Why are gambling markets organised so differently from financial markets?](https://doi.org/10.1111/j.1468-0297.2004.00207.x) *The Economic Journal*, 114(495), 223-246.
- Angelini 与 De Angelis（2019）。[Efficiency of online football betting markets](https://www.sciencedirect.com/science/article/pii/S0169207018301134). *International Journal of Forecasting*, 35(2), 712-721.

## 为什么豪门球迷在交情绪税，现实买彩操作又为什么往往亏得更多？

Why Do Big-Club Fans Pay a Sentiment Tax, and Why Do Real-World Retail Bettors Lose Even More?

第一层机制是支持热门强队带来的赔率挤压。Franck、Verbeek 与 Nüesch（2011）实证发现，面对球迷基数庞大的传统豪门，庄家会利用球迷看好自己的主队的情绪主动压低豪门获胜赔率；球迷越忠于热门强队，长期买主队赢球付出的“情绪税”越重，这也印证了本文回测中英超历年冠军球迷全部亏损、切尔西死忠累计亏掉 36.19% 的结果。

The first mechanism is price compression on popular clubs. Franck, Verbeek, and Nüesch (2011) demonstrated empirically that bookmakers shade win odds downward on high-profile clubs with large supporter bases to harvest optimistic fan money; the more popular the club, the heavier the sentiment tax paid by loyal flat-stake backers, consistent with every Premier League champion losing money in our sample and Chelsea backers losing 36.19%.

第二层机制是真实购彩操作与理论单场平注之间的落差。本文回测假定每场都能按单场平注购买，现实里真实购彩者的亏损幅度往往还要深得多。一方面，中国体彩大多数英超场次的普通胜平负并不开放单关，必须至少两场绑成“2串1”过关，单场约 88% 的返奖率两场相乘立刻跌到 77% 左右，三场串关只剩约 68%，抽水比例按乘法叠加上升；另一方面，Buhagiar、Cortis 与 Newall（2018）追踪真实足彩账户数据发现，现实中亏损最重的购彩者普遍热衷多场高倍串关，并频繁追买精确比分等高抽水冷门盘口，实际资金损耗显著高于单场平注模拟。

The second mechanism separates actual retail behavior from theoretical single-match flat staking. Whereas this backtest assumes every fixture can be backed as a single bet, China Sports Lottery restricts single-match wagering on standard 1X2 for most Premier League fixtures, forcing at least two-leg parlays (*2-chuan-1*) that compound an ~88% single-leg payout down to ~77% (and ~68% on three legs). Analyzing real account-level records, Buhagiar, Cortis, and Newall (2018) further showed that the heaviest-losing football bettors systematically favor multi-leg accumulators and high-margin longshot boards such as exact scorelines, suffering far steeper losses than flat-stake single-bet benchmarks.

- Franck、Verbeek 与 Nüesch（2011）。[Sentimental preferences and the organizational regime of betting markets](https://doi.org/10.4284/0038-4038-78.2.502). *Southern Economic Journal*, 78(2), 502-518.
- Buhagiar、Cortis 与 Newall（2018）。[Why do some soccer bettors lose more money than others?](https://www.sciencedirect.com/science/article/pii/S2214635018300285). *Journal of Behavioral and Experimental Finance*, 18, 85-93.
