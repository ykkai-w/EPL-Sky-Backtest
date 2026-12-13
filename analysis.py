"""检验分时段的留存差异与资金回报，导出画图用表。"""

from backtest import D, O, save
import pandas as pd
import numpy as np
from scipy.stats import fisher_exact

f = pd.read_csv(D / "fixtures.csv").dropna(subset=["match_id"])
a = pd.read_csv(O / "changes.csv")
a["day"] = pd.to_datetime(a.uk_date).dt.day_name()
a["slot"] = a.day.map(
    {"Saturday": "Sat", "Sunday": "Sun/Mon", "Monday": "Sun/Mon", "Friday": "Fri"}
).fillna("Tue-Thu")
a["week"] = pd.to_datetime(a.uk_date).dt.to_period("W-MON").astype(str)
a["time_block"] = np.select(
    [
        a.day.eq("Saturday") & a.uk_time.le("15:00"),
        a.day.eq("Saturday"),
        a.slot.eq("Sun/Mon"),
        a.slot.eq("Tue-Thu") & a.uk_time.ge("18:00"),
        a.slot.eq("Tue-Thu"),
    ],
    ["Sat to 15", "Sat late", "Sun/Mon", "Tue-Thu eve", "Tue-Thu day"],
    default="Fri",
)
rng = np.random.default_rng(20261213)
rows = []
tests = []
for version, k in [("original", "old"), ("revised", "total")]:
    for s, g in a.groupby("season"):
        g = g.copy()
        g["stake"] = g[k + "_stake"].fillna(0)
        g["net"] = g[k + "_profit"].fillna(0)
        g["seen"] = g.stake.gt(0)
        for col in ["slot", "day", "time_block"]:
            for slot, h in g.groupby(col):
                st = h.stake.sum()
                rows.append(
                    [
                        version,
                        s,
                        col,
                        slot,
                        len(h),
                        h.seen.sum(),
                        100 * h.seen.mean(),
                        st,
                        h.net.sum(),
                        100 * h.net.sum() / st if st else np.nan,
                    ]
                )
        # 同一比赛周使用同一随机权重。按周二至周一分组，把周末和周一的比赛放在一起。
        weeks, idx = np.unique(g.week, return_inverse=True)
        w = np.vstack([np.ones(len(weeks)), rng.exponential(size=(20000, len(weeks)))])

        def totals(group):
            return (
                w
                @ group.groupby("week")[["net", "stake", "seen"]]
                .sum()
                .reindex(weeks, fill_value=0)
                .to_numpy()
            )

        def roi(vals):
            return 100 * vals[:, 0] / vals[:, 1]

        sat = g[g.slot == "Sat"]
        sun = g[g.slot == "Sun/Mon"]
        dif = roi(totals(sun)) - roi(totals(sat))
        gap = 100 * (sun.seen.mean() - sat.seen.mean())
        fisher = fisher_exact(
            [[x.seen.sum(), len(x) - x.seen.sum()] for x in [sat, sun]]
        )[1]
        cover = w @ np.column_stack(
            [
                x.groupby("week").seen.sum().reindex(weeks, fill_value=0)
                for x in [sun, sat]
            ]
        )
        den = w @ np.column_stack(
            [x.groupby("week").size().reindex(weeks, fill_value=0) for x in [sun, sat]]
        )
        delta = 100 * (cover[:, 0] / den[:, 0] - cover[:, 1] / den[:, 1])
        for scope, h in [("weekend", g[g.slot.isin(["Sat", "Sun/Mon"])]), ("all", g)]:
            std = np.zeros((len(w), 2))
            for slot, part in h.groupby("slot"):
                z = totals(part)
                std += len(part) * z[:, :2] / z[:, 2, None]
            raw = roi(totals(h))
            adj = roi(std)

            def ci(v):
                return list(np.quantile(v[1:], [0.025, 0.975]))

            tests.append(
                [
                    version,
                    s,
                    scope,
                    gap,
                    *ci(delta),
                    fisher,
                    dif[0],
                    *ci(dif),
                    raw[0],
                    adj[0],
                    adj[0] - raw[0],
                    *ci(adj - raw),
                ]
            )
b = pd.DataFrame(
    rows,
    columns="version season grouping slot eligible observed coverage stake net roi".split(),
)
save(b, "weekday")
c = pd.DataFrame(
    tests,
    columns="version season scope coverage_diff cov_lo cov_hi fisher_p roi_diff diff_lo diff_hi raw standard shift shift_lo shift_hi".split(),
)
save(c, "selection")
print(b[(b.grouping == "slot") & (b.season < "2023")].round(2).to_string(index=False))
print(c[c.season < "2023"].round(5).to_string(index=False))
s = pd.read_csv(O / "matches.csv")
v = s[s.had_open == 1].copy()
v["bin"] = pd.qcut(v.had_pick_sp, 5, labels=False)
v["hit"] = v.had_payout.gt(0)
v["break_even"] = 1 / v.had_pick_sp
v = v.merge(f[["match_id", "had_h", "had_d", "had_a"]], on="match_id")
v["normalized"] = v.break_even / (1 / v.had_h + 1 / v.had_d + 1 / v.had_a)
cal = (
    v.groupby("bin")
    .agg(
        low=("had_pick_sp", "min"),
        high=("had_pick_sp", "max"),
        n=("hit", "size"),
        hit=("hit", "mean"),
        threshold=("break_even", "mean"),
        normalized=("normalized", "mean"),
        roi=("had_profit", "mean"),
    )
    .reset_index()
)
cal.roi *= 4
save(cal, "odds_groups")
print(cal.round(4))
z = s.merge(f[["match_id", "hg", "ag"]], on="match_id")
z["pg"] = z.pred_score.map(lambda x: sum(map(int, x.split("-"))))
z["ag_total"] = z.hg + z.ag
print(
    "exact",
    (z.pred_score == z.actual_score).sum(),
    "2/3",
    z.pg.isin([2, 3]).sum(),
    z.ag_total.isin([2, 3]).sum(),
)
print(
    z.nlargest(4, "total_profit")[
        ["uk_date", "home", "away", "pred_score", "actual_score", "total_profit"]
    ]
)
m = pd.read_csv(D / "source_dates.csv")
updates = dict(zip(m.article_id, m.modified))
updates.update(
    {
        int(i.pred_url.split("/")[-2]): i.modified
        for i in pd.read_csv(D / "evidence.csv").itertuples()
        if i.pred_source == "Sky Sports"
    }
)
z["modified"] = pd.to_datetime(
    z.pred_url.str.extract(r"/(1[23]\d{6})/", expand=False).astype(float).map(updates),
    utc=True,
    format="mixed",
)
sky = z.pred_url.str.contains("skysports.com", regex=False)
strict = ~sky | (z.modified < pd.to_datetime(z.kick, utc=True))
flags = pd.read_csv(O / "odds_flags.csv")
early = ~z.match_id.isin(flags.match_id)
tight = strict & early & ~z.pred_source.eq("All Football")
checks = []
for label, which in [
    ("exclude_price_flags", early),
    ("sky_modified_before_kick", strict),
    ("tight", tight),
    ("no_new", z.action.ne("added")),
    ("omit_liverpool_opener", ~((z.uk_date == "2025-08-15") & (z.home == "Liverpool"))),
]:
    h = z[which]
    checks.append(
        [
            label,
            len(h),
            h.total_stake.sum(),
            h.total_profit.sum(),
            100 * h.total_profit.sum() / h.total_stake.sum(),
        ]
    )
save(pd.DataFrame(checks, columns="sample n stake profit roi".split()), "sensitivity")
print(checks)
