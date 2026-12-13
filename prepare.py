"""从已有的赛果和开奖快照提取本次分析用到的字段。"""

import json, sys
from pathlib import Path
import pandas as pd

D = Path(__file__).resolve().parent / "data"
src = Path(sys.argv[1])


def read(name):
    return json.loads((src / "data" / name).read_text())


matches = read("jingcai_pl_matches_2021_2026.json")
bonus = read("jingcai_pl_bonuses_2021_2026.json")
merged = read("merged_5seasons_dataset.json")
teams = dict(
    zip(
        "伯恩利 埃弗顿 诺维奇 纽卡斯尔 热刺 维拉 伍尔弗 阿森纳 西汉姆联 利物浦 莱切斯特 南安普敦 利兹联 切尔西 水晶宫 布伦特 曼联 沃特福德 布赖顿 曼城 富勒姆 伯恩茅斯 诺丁汉 谢菲联 卢顿 伊普斯 桑德兰".split(),
        "Burnley|Everton|Norwich|Newcastle|Tottenham|Aston Villa|Wolves|Arsenal|West Ham|Liverpool|Leicester|Southampton|Leeds|Chelsea|Crystal Palace|Brentford|Man United|Watford|Brighton|Man City|Fulham|Bournemouth|Nott'm Forest|Sheffield United|Luton|Ipswich|Sunderland".split(
            "|"
        ),
    )
)
fixtures = {}
for y in range(21, 26):
    season = f"20{y}/{y+1}"
    for t in pd.read_csv(src / f"data/E0_{y}{y+1}.csv").itertuples():
        key = season, t.HomeTeam, t.AwayTeam
        assert key not in fixtures
        fixtures[key] = dict(
            season=season,
            home=t.HomeTeam,
            away=t.AwayTeam,
            uk_date=pd.to_datetime(t.Date, dayfirst=True).date().isoformat(),
            uk_time=t.Time,
            hg=t.FTHG,
            ag=t.FTAG,
            bh=t.B365H,
            bd=t.B365D,
            ba=t.B365A,
        )
lookup = {str(t["matchId"]): t for t in matches}
seen = set()
for t in merged:
    r = fixtures[t["season"], t["home"], t["away"]]
    assert (r["hg"], r["ag"], r["uk_date"], r["uk_time"]) == (
        t["fthg"],
        t["ftag"],
        t["uk_date"],
        t["uk_time"],
    )
    if "jingcai" not in t:
        continue
    mid = str(t["jingcai"]["matchId"])
    assert mid not in seen
    seen.add(mid)
    j = lookup[mid]
    b = bonus[mid]
    assert (teams[j["homeTeam"]], teams[j["awayTeam"]]) == (r["home"], r["away"])
    assert b["sectionsNo999"] == f"{r['hg']}:{r['ag']}" == j["sectionsNo999"]
    assert abs((pd.Timestamp(j["matchDate"]) - pd.Timestamp(r["uk_date"])).days) <= 1
    r.update(
        match_id=mid,
        jc_date=j["matchDate"],
        jc_num=j["matchNumStr"],
        single_flag=j["bettingSingle"],
        line=int(j["goalLine"]),
    )
    for a in b["matchResultList"]:
        p = a["code"].lower()
        if p not in ["had", "hhad", "crs", "ttg"] or str(a["refundStatus"]) == "1":
            continue
        if p == "hhad":
            assert int(a["goalLine"]) == r["line"]
        r[p + "_result"] = a["combination"]
        r[p + "_sp"] = float(a["odds"])
        c = b["closingOdds"].get(p + "List") or {}
        if c:
            r[p + "_time"] = c["updateDate"] + " " + c["updateTime"]
            for key, value in c.items():
                if key in ["a", "h", "d"] or (
                    key.startswith("s") and not key.endswith("f")
                ):
                    r[p + "_" + key] = float(value)
pd.DataFrame(fixtures.values()).to_csv(D / "fixtures.csv", index=False)
pd.DataFrame(
    [
        {
            k: x[k]
            for k in [
                "matchDate",
                "matchId",
                "homeTeam",
                "awayTeam",
                "poolStatus",
                "matchResultStatus",
            ]
        }
        for x in matches
        if str(x["matchId"]) not in seen
    ]
).to_csv(D / "unsettled.csv", index=False)
assert (
    len(merged) == len(fixtures) == 1900
    and len(matches) == len(lookup) == 1554
    and len(seen) == 1538
)
