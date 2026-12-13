"""离线逐场结算，核对原表，并输出分组结果。"""

from pathlib import Path
import re
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
D = ROOT / "data"
O = ROOT / "results"
O.mkdir(exist_ok=True)
KEY = ["season", "uk_date", "home", "away"]
P = ["had", "hhad", "crs", "ttg"]
OTHER = {"H": "胜其它", "D": "平其它", "A": "负其它"}


def save(df, name):
    df.to_csv(O / (name + ".csv"), index=False, float_format="%.9g")


def result(a, b):
    return "H" if a > b else "A" if a < b else "D"


def picks(a, b, line):
    c = result(a, b)
    exact = (a == b and a <= 3) or (a != b and max(a, b) <= 5 and min(a, b) <= 2)
    return dict(
        had=c,
        hhad=result(a + line, b),
        crs=f"{a}:{b}" if exact else "-1:-" + c,
        ttg=str(a + b) if a + b < 7 else "7+",
    )


def option(p, s):
    if p == "crs":
        return (
            "s-1s" + s[-1].lower()
            if s.startswith("-")
            else "".join("s0" + i for i in s.split(":"))
        )
    return "s" + s[0] if p == "ttg" else s.lower()


def display(s):
    return OTHER[s[-1]] if s.startswith("-") else s


def settle(r, score):
    a, b = map(int, score.split("-"))
    assert min(a, b) >= 0
    bet = picks(a, b, int(r.line))
    out = dict(pred_score=score, actual_score=f"{r.hg}-{r.ag}", goal_line=int(r.line))
    for p, k in bet.items():
        win = r[p + "_result"]
        offered = pd.notna(win)
        stake = 25 * int(offered)
        price = r[p + "_sp"]
        payout = round(25 * price, 2) if k == win else 0
        for field, val in dict(
            open=int(offered),
            pick=display(k) if offered else "",
            actual=display(win) if offered else "",
            win_sp=price,
            stake=stake,
            payout=payout,
            profit=payout - stake,
            pick_sp=r[p + "_" + option(p, k)] if offered else np.nan,
        ).items():
            out[p + "_" + field] = val
    for x in ("stake", "payout", "profit"):
        out["total_" + x] = sum(out[p + "_" + x] for p in P)
    return out


def clock(raw):
    if len(raw) == 10:
        return pd.NaT
    t = pd.Timestamp(raw)
    if t.tz is None:
        if "T" in raw:
            # 未标明时区的页面取全球最晚的可能时刻。
            return t.tz_localize("UTC") + pd.Timedelta(hours=12)
        return t.tz_localize("Asia/Shanghai").tz_convert("UTC")
    return t.tz_convert("UTC")


def fixtures():
    f = pd.read_csv(D / "fixtures.csv", dtype={"match_id": "Int64"})
    f["kick"] = pd.to_datetime(f.uk_date + " " + f.uk_time).dt.tz_localize(
        "Europe/London"
    )
    f = f.sort_values(["kick", "home"]).reset_index(drop=True)
    assert len(f) == 1900 and not f.duplicated(["season", "home", "away"]).any()
    assert f.groupby("season").size().eq(380).all()
    assert f.match_id.dropna().nunique() == f.match_id.count() == 1538
    f["day"] = f.kick.dt.day_name()
    f["slot"] = f.day.map(
        {"Saturday": "Sat", "Sunday": "Sun/Mon", "Monday": "Sun/Mon", "Friday": "Fri"}
    ).fillna("Tue-Thu")
    f["week"] = f.kick.dt.tz_localize(None).dt.to_period("W-MON").astype(str)
    cols = {
        p: [
            c
            for c in f
            if re.fullmatch(
                p + "_" + ({"crs": r"s.+", "ttg": r"s\d"}.get(p, "[hda]")), c
            )
            and c != p + "_sp"
        ]
        for p in P
    }
    cols["b365"] = ["bh", "bd", "ba"]
    for (p, keys), n in zip(cols.items(), [3, 3, 31, 8, 3]):
        assert len(keys) == n, (p, keys)
        f[p + "_over"] = (1 / f[keys]).sum(axis=1, min_count=n) * 100 - 100
    errors = []
    for _, r in f.dropna(subset=["match_id"]).iterrows():
        for p, k in picks(r.hg, r.ag, int(r.line)).items():
            if pd.isna(r[p + "_result"]):
                assert p == "had"
                continue
            assert r[p + "_result"] == k, (r.match_id, p, k, r[p + "_result"])
            sp = r[p + "_" + option(p, k)]
            dt = pd.Timestamp(r[p + "_time"], tz="Asia/Shanghai")
            if sp != r[p + "_sp"] or dt >= r.kick:
                errors.append([r.match_id, p, k, sp, r[p + "_sp"], dt, r.kick])
    save(
        pd.DataFrame(
            errors,
            columns=[
                "match_id",
                "pool",
                "option",
                "snapshot",
                "paid",
                "update",
                "kick",
            ],
        ),
        "odds_flags",
    )
    print(
        "odds flags",
        len(errors),
        "medians",
        f[f.match_id.notna()][[p + "_over" for p in cols]].median().round(3).to_dict(),
    )
    return f


def build(f):
    o = pd.read_csv(D / "original.csv", keep_default_na=False)
    new = pd.read_csv(D / "additions.csv")
    patch = pd.read_csv(D / "corrections.csv")
    lost = pd.read_csv(D / "missing_sky_predictions_299.csv")
    keys = lambda df: set(df[KEY].itertuples(index=False, name=None))
    assert keys(lost) == keys(f.dropna(subset=["match_id"])) - keys(o)
    assert keys(new) <= keys(lost) and keys(patch) <= keys(o)
    ext = pd.concat([new, patch], ignore_index=True)
    assert not ext.duplicated(KEY).any()
    assert set(ext.pred_url.str.startswith("https://")) == {True}
    ext["pred_score"] = ext.pred_home.astype(str) + "-" + ext.pred_away.astype(str)
    x = f.dropna(subset=["match_id"]).merge(
        o[KEY + ["pred_score", "pred_source", "pred_url", "pred_time"]],
        on=KEY,
        how="left",
        validate="1:1",
    )
    base = o.set_index(KEY)
    ext = ext.set_index(KEY)
    records = []
    failed = []
    for i, r in x.iterrows():
        key = tuple(r[KEY])
        old = key in base.index
        data = {
            k: r[k]
            for k in KEY
            + [
                "uk_time",
                "jc_date",
                "jc_num",
                "match_id",
                "day",
                "slot",
                "week",
                "kick",
                "single_flag",
            ]
        }
        data["old"] = old
        if old:
            given = base.loc[key]
            raw = settle(r, r.pred_score)
            for field, v in raw.items():
                if field not in given:
                    continue
                g = given[field]
                if isinstance(v, str):
                    ok = str(g) == v
                else:
                    ok = (pd.isna(v) and g == "") or (
                        g != "" and np.isclose(float(g), v)
                    )
                if not ok:
                    failed.append([r.match_id, field, g, v])
            assert (given.uk_time, given.jc_date, given.jc_num) == (
                r.uk_time,
                r.jc_date,
                r.jc_num,
            )
            data.update(
                {"old_" + k: r[k] for k in ["pred_time", "pred_score", "pred_url"]}
            )
            data["old_profit"] = raw["total_profit"]
            data["old_stake"] = raw["total_stake"]
        if key in ext.index:
            q = ext.loc[key]
            reason = (
                "added"
                if not old
                else (
                    "score_changed"
                    if q.pred_score != r.pred_score
                    else "source_replaced"
                )
            )
        elif not old:
            q = None
            reason = "missing"
        elif pd.isna(clock(r.pred_time)):
            q = None
            reason = "unverified_date"
        elif clock(r.pred_time) >= r.kick:
            q = None
            reason = "late"
        else:
            q = r
            reason = "kept"
        data["action"] = reason
        if q is not None:
            assert pd.notna(clock(q.pred_time)) and clock(q.pred_time) < r.kick, key
            data.update({k: q[k] for k in ["pred_source", "pred_url", "pred_time"]})
            data.update(settle(r, q.pred_score))
        records.append(data)
    save(
        pd.DataFrame(failed, columns=["match_id", "field", "given", "computed"]),
        "arithmetic_flags",
    )
    assert not failed, failed[:4]
    a = pd.DataFrame(records)
    assert a.old_profit.sum() == -18056 and a.old_stake.sum() == 122425
    a["valid"] = a.total_stake.notna()
    print(
        a.groupby("action").agg(
            {"match_id": "size", "old_profit": "sum", "total_profit": "sum"}
        )
    )
    save(
        a[
            KEY
            + [
                "uk_time",
                "match_id",
                "old_pred_score",
                "old_pred_time",
                "old_pred_url",
                "action",
                "pred_score",
                "pred_time",
                "pred_url",
                "old_stake",
                "old_profit",
                "total_stake",
                "total_profit",
            ]
        ],
        "changes",
    )
    save(a[~a.valid][KEY + ["uk_time", "match_id", "action"]], "unresolved")
    save(a[a.valid].drop(columns=[k for k in a if k.startswith("old")]), "matches")
    return a


def summarize(a):
    rows = []
    for s, g in [("All", a), *a.groupby("season")]:
        z = g[g.valid]
        for p in P + ["total"]:
            st = z[p + "_stake"]
            win = z[p + "_payout"]
            u = z[p + "_profit"]
            path = np.r_[0, u.groupby(z.kick).sum().cumsum().to_numpy()]
            rows.append(
                [
                    s,
                    p,
                    len(g),
                    g.old.sum(),
                    g.action.eq("added").sum(),
                    (g.old & ~g.valid).sum(),
                    int((st > 0).sum()),
                    int((win > 0).sum()) if p != "total" else None,
                    st.sum(),
                    win.sum(),
                    u.sum(),
                    100 * u.sum() / st.sum(),
                    max(np.maximum.accumulate(path) - path),
                    u.sum() - u.nlargest(3).sum(),
                ]
            )
    df = pd.DataFrame(
        rows,
        columns="season pool eligible original added removed n hits stake payout profit roi drawdown net_without_top3".split(),
    )
    save(df, "summary")
    print(
        df[(df.season == "All") | (df.pool == "total")].round(2).to_string(index=False)
    )
    variants = []
    for name, g in [
        ("original", a[a.old]),
        ("verified_old", a[a.valid & a.old]),
        ("added", a[a.action == "added"]),
        ("revised", a[a.valid]),
        ("flag_1", a[a.valid & a.single_flag.eq(1)]),
    ]:
        for season, z in [("All", g), *g.groupby("season")]:
            k = "old" if name == "original" else "total"
            cost = z[k + "_stake"].sum()
            net = z[k + "_profit"].sum()
            variants.append([name, season, len(z), cost, net, 100 * net / cost])
    save(
        pd.DataFrame(variants, columns="version season n stake profit roi".split()),
        "variants",
    )


def fans(f):
    frames = []
    for side, opp, goal, against, b, win in [
        ("home", "away", "hg", "ag", "bh", "H"),
        ("away", "home", "ag", "hg", "ba", "A"),
    ]:
        z = f[["season", "uk_date", "kick", "match_id"]].copy()
        z["team"] = f[side]
        z["opponent"] = f[opp]
        z["ground"] = side
        z["gf"] = f[goal]
        z["gd"] = f[goal] - f[against]
        z["won"] = z.gd > 0
        z["points"] = 3 * z.won + (z.gd == 0).astype(int)
        z["listed"] = f.match_id.notna()
        z["bet"] = f.had_sp.notna()
        z["hit"] = z.bet & z.won
        z["price"] = f["had_" + win.lower()]
        z["profit"] = np.where(
            z.bet, 100 * (np.where(z.hit, z.price, 0) - 1), np.nan
        ).round(2)
        z["b365"] = np.where(z.won, 100 * f[b] - 100, -100).round(2)
        z["same_b365"] = z.b365.where(z.bet)
        frames.append(z)
    v = pd.concat(frames).sort_values(["kick", "team"])
    save(v, "club_matches")
    t = (
        v.groupby(["season", "team"])
        .agg(
            games=("won", "size"),
            pts=("points", "sum"),
            gd=("gd", "sum"),
            gf=("gf", "sum"),
            pl_wins=("won", "sum"),
            listed=("listed", "sum"),
            jc_bets=("bet", "sum"),
            jc_wins=("hit", "sum"),
            jc_profit=("profit", "sum"),
            b365_profit=("b365", "sum"),
            common_b365=("same_b365", "sum"),
        )
        .reset_index()
    )
    assert len(t) == 100 and t.games.eq(38).all()
    t["deduct"] = (
        t.team.map({"Everton": 8, "Nott'm Forest": 4})
        .fillna(0)
        .where(t.season == "2023/24", 0)
    )
    t.pts -= t.deduct
    t = t.sort_values(
        ["season", "pts", "gd", "gf"], ascending=[True, False, False, False]
    )
    t["league_rank"] = t.groupby("season").cumcount() + 1
    t["profit_rank"] = t.groupby("season").jc_profit.rank(method="min", ascending=False)
    t["jc_roi_pct"] = t.jc_profit / t.jc_bets
    t["jc_stake"] = 100 * t.jc_bets
    t["jc_no_had"] = t.listed - t.jc_bets
    t["jc_no_open"] = 38 - t.listed
    t["jc_payout"] = t.jc_stake + t.jc_profit
    old = pd.read_csv(D / "original_fans.csv").set_index(["season", "team"])
    now = t.set_index(["season", "team"]).loc[old.index]
    for col in [
        "jc_bets",
        "jc_wins",
        "jc_profit",
        "jc_stake",
        "jc_payout",
        "jc_no_had",
        "jc_no_open",
        "b365_profit",
        "pl_wins",
        "jc_roi_pct",
    ]:
        assert np.allclose(now[col], old[col], atol=0.00501), col
    save(t, "clubs")
    print("rank changes", sum(now.league_rank != old.league_rank))
    print(t[t.league_rank.eq(1)][["team", "season", "jc_profit", "profit_rank"]])
    agg = (
        t.groupby("team")
        .agg(
            seasons=("season", "size"),
            bets=("jc_bets", "sum"),
            wins=("jc_wins", "sum"),
            net=("jc_profit", "sum"),
            low=("jc_roi_pct", "min"),
            high=("jc_roi_pct", "max"),
        )
        .reset_index()
    )
    agg["roi"] = agg.net / agg.bets
    save(agg.sort_values("roi", ascending=False), "clubs_all")


if __name__ == "__main__":
    assert [
        picks(i, j, 0)["crs"]
        for i, j in [(4, 3), (5, 2), (2, 5), (3, 3), (4, 4), (0, 6)]
    ] == ["-1:-H", "5:2", "2:5", "3:3", "-1:-D", "-1:-A"]
    assert (
        picks(2, 1, -1)["hhad"] == "D"
        and picks(0, 2, 1)["hhad"] == "A"
        and picks(4, 3, -1)["ttg"] == "7+"
    )
    f = fixtures()
    a = build(f)
    summarize(a)
    fans(f)
