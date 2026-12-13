"""英超五季数据图。正文使用缩略图，点击可查看矢量版。"""

from pathlib import Path
import sys
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager, colors
from matplotlib.text import Text
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
dst = root / "figures"
small = dst / "web"
small.mkdir(exist_ok=True, parents=True)
draft = "--proof" in sys.argv


def get(name):
    return pd.read_csv(root / "results" / (name + ".csv"))


B = "#2171b5"
D = "#08519c"
A = "#ef8a62"
G = "#969696"
K = "#2f2f2f"
blue = colors.LinearSegmentedColormap.from_list(
    "blue", ["#f6f9fc", "#9acbee", B, D, "#08306b"]
)
split = colors.LinearSegmentedColormap.from_list(
    "return", ["#bb491d", A, "#fffdfa", "#6baed6", D]
)
font_manager.findfont("Times New Roman", fallback_to_default=False)
plt.rcParams.update(
    {
        "font.family": "serif",
        "font.serif": ["Times New Roman", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 9,
        "axes.labelsize": 10,
        "axes.labelweight": "bold",
        "axes.labelpad": 6,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 1,
        "axes.grid": False,
        "xtick.direction": "out",
        "ytick.direction": "out",
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "xtick.major.size": 4,
        "ytick.major.size": 4,
        "legend.frameon": False,
        "legend.fontsize": 8,
        "figure.figsize": (3.5, 2.5),
        "figure.dpi": 600,
        "savefig.dpi": 1200,
        "savefig.bbox": "tight",
        "pdf.fonttype": 42,
        "text.color": K,
        "axes.labelcolor": K,
        "axes.edgecolor": K,
        "axes.unicode_minus": True,
    }
)


def fig(size=(3.5, 2.5), grid=True):
    f, ax = plt.subplots(figsize=size)
    f.patch.set_facecolor("white")
    ax.set_axisbelow(True)
    if grid:
        ax.grid(axis="y", ls="--", lw=0.5, alpha=0.22)
    return f, ax


def zero(a, v=False):
    (a.axvline if v else a.axhline)(0, ls=(0, (5, 3)), color=G, lw=1, zorder=1)


def legend(a, n=2):
    a.legend(
        loc="lower center",
        bbox_to_anchor=(0.5, 1.01),
        ncol=n,
        handlelength=1.55,
        handletextpad=0.4,
        columnspacing=1.2,
        borderaxespad=0,
    )


def save(f, name):
    f.tight_layout(pad=0.3)
    f.canvas.draw()
    r = f.canvas.get_renderer()
    labels = [
        (t.get_text(), t.get_window_extent(r))
        for t in f.findobj(Text)
        if t.get_visible() and t.get_text().strip() and t.get_window_extent(r).width > 0
    ]
    for i, (s, b) in enumerate(labels):
        for t, c in labels[i + 1 :]:
            if b.overlaps(c):
                if draft:
                    print("Overlap", name, s, t)
                else:
                    raise ValueError((name, s, t))
    f.savefig(small / (name + ".png"), dpi=250, facecolor="white", pad_inches=0.055)
    if not draft:
        f.savefig(dst / (name + ".pdf"), facecolor="white", pad_inches=0.055)
        f.savefig(dst / (name + ".png"), dpi=1200, facecolor="white", pad_inches=0.055)
    plt.close(f)
    print(name, flush=True)


def heat(a, d, norm, cmap, fmt, fs=8):
    x = d.to_numpy(dtype=float)
    a.imshow(x, cmap=cmap, norm=norm, aspect="auto", interpolation="none")
    a.set_xticks(range(len(d.columns)), d.columns)
    a.set_yticks(range(len(d)), d.index)
    a.tick_params(length=0, pad=4)
    a.set_xticks(np.arange(0.5, len(d.columns)), minor=True)
    a.set_yticks(np.arange(0.5, len(d)), minor=True)
    a.grid(which="minor", color="white", lw=1.25)
    a.tick_params(which="minor", length=0)
    for spine in a.spines.values():
        spine.set_visible(False)
    for i, j in np.ndindex(x.shape):
        v = x[i, j]
        if not np.isfinite(v):
            continue
        fg = "white" if np.dot(cmap(norm(v))[:3], [0.299, 0.587, 0.114]) < 0.53 else K
        a.text(j, i, fmt(v), ha="center", va="center", color=fg, fontsize=fs)


def paired(a, one, two, labels, names, xlabel):
    y = np.arange(len(labels))
    off = 0.125 if names[0] == "Revised" else 0
    for j, (l, r) in enumerate(zip(one, two)):
        a.plot([l, r], [j - off, j + off], lw=1.5, color="#c0c0c0", zorder=1)
    for v, marker, c, name in [(one, "o", B, names[0]), (two, "D", A, names[1])]:
        a.scatter(
            v,
            y + (-off if marker == "o" else off),
            s=30,
            marker=marker,
            color=c,
            edgecolor="white",
            lw=0.6,
            zorder=3,
            label=name,
        )
    a.set_yticks(y, labels)
    a.set_ylim(len(y) - 0.55, -0.55)
    a.set_xlabel(xlabel)
    legend(a)


s = get("matches")
u = get("summary")
t = get("clubs")
clubs = get("clubs_all")
v = get("club_matches")
w = get("weekday")
c = get("selection")
f0 = pd.read_csv(root / "data/fixtures.csv")
j = f0.dropna(subset=["match_id"])
s[["ph", "pa"]] = s.pred_score.str.split("-", expand=True).astype(int)
s[["ah", "aa"]] = s.actual_score.str.split("-", expand=True).astype(int)
ss = s.season.unique()
years = [x[2:] for x in ss]
P = ["had", "hhad", "crs", "ttg"]
names = ["1X2", "Handicap", "Score", "Goals"]


def pathaxes(a):
    a.set_xticks(np.arange(5) + 0.5, years)
    a.tick_params(axis="x", length=0, pad=5)
    for p in range(1, 5):
        a.axvline(p, ls=(0, (5, 3)), lw=1, c=G, alpha=0.55, zorder=1)
    a.set_xlim(0, 5)


def trajectory(df, k):
    z = df.groupby(["season", "uk_date"], sort=True)[k].sum().reset_index()
    all_days = pd.to_datetime(f0.uk_date).groupby(f0.season).agg(["min", "max"])
    x = (
        pd.Categorical(z.season, categories=ss, ordered=True).codes
        + (pd.to_datetime(z.uk_date) - z.season.map(all_days["min"])).dt.days
        / (z.season.map(all_days["max"]) - z.season.map(all_days["min"])).dt.days
    )
    return np.r_[0, x], np.r_[0, z[k].cumsum() / 1000]


def drawline(a, df, k, color, label=None, style="-"):
    x, y = trajectory(df, k)
    a.plot(x, y, color=color, label=label, lw=1.8, ls=style, zorder=3)
    return x, y


f, a = fig(grid=False)
ch = s[(s.home == "Chelsea") & (s.away == "Man United")]
h = ch[[p + "_profit" for p in P] + ["total_profit"]].copy()
h.index = years
h.columns = ["1X2", "Hcap", "Score", "Goals", "Net"]
heat(
    a,
    h,
    colors.TwoSlopeNorm(0, -75, 30),
    split,
    lambda v: f"{v:+.2f}".rstrip("0").rstrip("."),
)
save(f, "01_bridge")

f, a = fig()
pathaxes(a)
zero(a)
x, y = drawline(a, s, "total_profit", D)
a.fill_between(x, 0, y, where=y < 0, color=B, alpha=0.14, interpolate=True)
a.fill_between(x, 0, y, where=y > 0, color=A, alpha=0.46, interpolate=True)
a.set(ylim=(-21, 3), ylabel="Net return (CNY thousands)")
save(f, "02_balance")

f, axes = plt.subplots(2, 2, figsize=(7, 4.4), sharey=True, sharex=True)
for ax, p, n in zip(axes.flat, P, names):
    ax.set_axisbelow(True)
    ax.grid(axis="y", ls="--", alpha=0.22, lw=0.5)
    pathaxes(ax)
    zero(ax)
    x, y = drawline(ax, s, p + "_profit", B)
    ax.fill_between(x, 0, y, color=B, alpha=0.12)
    ax.text(0.03, 0.06, n, transform=ax.transAxes, weight="bold", size=10, color=D)
    ax.set_ylim(-7.6, 2.1)
    ax.set_yticks([-6, -4, -2, 0, 2])
for ax in axes[:, 0]:
    ax.set_ylabel("Net (CNY thousands)")
for ax in axes[0, :]:
    ax.tick_params(labelbottom=False)
save(f, "03_markets")

f, a = fig(grid=False)
h = u.query('season!="All"').pivot(index="season", columns="pool", values="roi")[
    P + ["total"]
]
h.index = years
h.columns = ["1X2", "Hcap", "Score", "Goals", "Net"]
heat(a, h, colors.TwoSlopeNorm(0, -50, 25), split, lambda v: f"{v:+.1f}")
save(f, "04_seasons")

f, a = fig()
q = s[s.season == "2023/24"].copy()
q["less"] = q.total_profit.mask(q.index.isin(q.total_profit.nlargest(3).index), 0)
for k, n, col in [("total_profit", "All matches", B), ("less", "Without top three", A)]:
    y = q.groupby("uk_date")[k].sum().cumsum() / 1000
    a.plot(
        np.r_[0, q.groupby("uk_date").size().cumsum()],
        np.r_[0, y],
        color=col,
        lw=1.8,
        label=n,
    )
zero(a)
legend(a)
a.set(xlabel="Matches in 2023/24", ylabel="Net (CNY thousands)", xlim=(0, len(q)))
a.margins(y=0.13)
save(f, "05_three_matches")


def matrix(h, g):
    z = pd.crosstab(h.clip(upper=5), g.clip(upper=5)).reindex(
        index=range(6), columns=range(6), fill_value=0
    )
    z.columns = z.index = ["0", "1", "2", "3", "4", "5+"]
    return z


pred = matrix(s.ph, s.pa)
actual = matrix(s.ah, s.aa)
f, axes = plt.subplots(1, 2, figsize=(6.8, 3.05))
for a, d, n in zip(axes, [pred, actual], ["Sky", "Result"]):
    heat(
        a,
        d,
        colors.PowerNorm(
            0.58, vmin=0, vmax=max(pred.values.max(), actual.values.max())
        ),
        blue,
        lambda v: str(int(v)) if v else "",
    )
    a.set_ylabel("Home goals")
    a.set_xlabel("Away goals")
    a.text(0, 1.03, n, ha="left", va="bottom", transform=a.transAxes, weight="bold")
save(f, "06_scorelines")

f, a = fig(grid=False)
d = pred - actual
heat(
    a,
    d,
    colors.CenteredNorm(halfrange=np.abs(d.values).max()),
    split,
    lambda v: f"{v:+.0f}" if v else "·",
)
a.set(xlabel="Away goals", ylabel="Home goals")
save(f, "07_score_gap")

f, a = fig()
for g, c1, n, mk in [(s.ph + s.pa, B, "Sky", "o"), (s.ah + s.aa, A, "Result", "D")]:
    counts = (
        g.clip(upper=7).value_counts(normalize=True).reindex(range(8), fill_value=0)
        * 100
    )
    a.plot(
        counts.index,
        counts,
        marker=mk,
        color=c1,
        label=n,
        lw=1.8,
        markersize=4,
        mec="white",
        mew=0.5,
    )
a.set_xticks(range(8), ["0", "1", "2", "3", "4", "5", "6", "7+"])
a.set(xlabel="Total goals", ylabel="Matches (%)", ylim=(-1, 36))
legend(a)
save(f, "08_goals")

f, a = fig(grid=False)


def odds(p):
    import re

    keys = (
        ["bh", "bd", "ba"]
        if p == "b365"
        else [
            c
            for c in j
            if re.fullmatch(
                p + "_" + ({"crs": r"s.+", "ttg": r"s\d"}.get(p, "[hda]")), c
            )
            and c != p + "_sp"
        ]
    )
    return ((1 / j[keys].dropna()).sum(axis=1) - 1) * 100


for i, key in enumerate(["b365", "had", "hhad", "ttg", "crs"]):
    x = odds(key)
    lo, med, hi = np.percentile(x, [5, 50, 95])
    a.hlines(i, lo, hi, lw=2, color="#b0b0b0")
    a.scatter(med, i, c=B if i else G, s=30, edgecolors="white", lw=0.5, zorder=3)
    a.text(53, i, f"{med:.1f}", ha="right", va="center", color=K)
a.set_yticks(range(5), ["B365", "1X2", "Handicap", "Goals", "Score"])
a.set(xlabel="Overround (%)", xlim=(0, 55), ylim=(4.6, -0.6))
save(f, "09_prices")

f, a = fig()
d = get("odds_groups")
i = np.arange(5)
a.plot([i - 0.05, i + 0.04], [d.hit * 100, d.threshold * 100], color="#bebebe", lw=1.4)
for col, c1, mark, n in [
    ("hit", B, "o", "Hit rate"),
    ("threshold", A, "D", "Mean 1/SP"),
    ("normalized", K, "_", "Normalized"),
]:
    a.scatter(
        i + (0.18 if col == "normalized" else -0.05 if col == "hit" else 0.04),
        d[col] * 100,
        marker=mark,
        color=c1,
        s=32 if mark == "_" else 24,
        label=n,
        zorder=3,
    )
legend(a, 3)
a.set_xticks(i, ["Q1", "Q2", "Q3", "Q4", "Q5"])
a.set(
    xlabel="Odds quintile", ylabel="Probability (%)", ylim=(0, 90), xlim=(-0.35, 4.35)
)
save(f, "10_calibration")

f, a = fig(grid=False)
champs = t[t.league_rank == 1].sort_values("season")
top = t[t.profit_rank == 1].sort_values("season")
paired(
    a,
    champs.jc_profit / 1000,
    top.jc_profit / 1000,
    years,
    ["Champion", "Highest net"],
    "Net (CNY thousands)",
)
zero(a, True)
a.set_xlim(-0.65, 2.06)
save(f, "11_champions")

f, a = fig()
zero(a)
for r, c1, mk, n in [
    (t[(t.league_rank != 1) & (t.profit_rank != 1)], G, "o", "Other"),
    (champs, B, "o", "Champion"),
    (top, A, "D", "Highest net"),
]:
    a.scatter(
        r.league_rank + (r.season.map(dict(zip(ss, [-0.32, -0.16, 0, 0.16, 0.32])))),
        r.jc_roi_pct,
        c=c1,
        s=15 if n == "Other" else 27,
        alpha=0.68 if n == "Other" else 1,
        marker=mk,
        label=n,
        edgecolor="white",
        lw=0.4,
        zorder=3,
    )
a.set(
    xlabel="Final league position", ylabel="Return (%)", xlim=(0, 21), ylim=(-110, 65)
)
a.set_xticks([1, 5, 10, 15, 20])
legend(a, 3)
save(f, "12_rank")

f, a = fig((4.7, 3.45), False)
e = clubs[clubs.seasons.eq(5)]
y = np.arange(len(e))
a.hlines(y, e.low, e.high, color="#c4c4c4", lw=1.6)
a.scatter(e.roi, y, c=B, s=23, zorder=3, edgecolor="white", lw=0.45)
zero(a, True)
a.set_yticks(y, e.team)
a.invert_yaxis()
a.set_xlabel("Return (%)")
save(f, "13_ever_present")

f, a = fig((5.5, 6.3), False)
tab = t.pivot(index="team", columns="season", values="jc_roi_pct").loc[
    clubs.sort_values(["seasons", "roi"], ascending=False).team
]
tab.columns = years
heat(a, tab, colors.TwoSlopeNorm(0, -65, 55), split, lambda x: f"{x:+.1f}", 8)
save(f, "14_all_clubs")

f, a = fig()
pathaxes(a)
zero(a)
for n, c1 in [("Chelsea", B), ("Aston Villa", A)]:
    drawline(a, v[(v.team == n) & v.bet], "profit", c1, n)
a.set_ylabel("Net (CNY thousands)")
legend(a)
a.set_ylim(-7, 3.5)
save(f, "15_club_paths")

f, a = fig(grid=False)
g = t.groupby((t.league_rank - 1) // 4)[["jc_profit", "common_b365", "jc_bets"]].sum()
paired(
    a,
    g.jc_profit / g.jc_bets,
    g.common_b365 / g.jc_bets,
    ["1–4", "5–8", "9–12", "13–16", "17–20"],
    ["Sporttery", "B365"],
    "Return (%)",
)
zero(a, True)
a.set_ylabel("League position")
save(f, "16_common")

f, a = fig(grid=False)
e = u[(u.pool == "total") & (u.season != "All")]
paired(
    a,
    e.n / e.eligible * 100,
    e.original / e.eligible * 100,
    years,
    ["Revised", "Original"],
    "Forecast coverage (%)",
)
a.set_xlim(37, 104)
save(f, "17_coverage")

f, a = fig(grid=False)
e = w.query('version=="revised" and grouping=="slot"').pivot(
    index="season", columns="slot", values="coverage"
)[["Fri", "Sat", "Sun/Mon", "Tue-Thu"]]
e.index = years
heat(a, e, colors.Normalize(0, 100), blue, lambda x: f"{x:.1f}")
save(f, "18_slots")

f, a = fig(grid=False)
e = c[c.season.lt("2023")].sort_values(["season", "scope"])
for k, delta, co, n, mk in [
    ("revised", -0.12, B, "Revised", "o"),
    ("original", 0.12, A, "Original", "D"),
]:
    z = e[e.version.eq(k)]
    y = np.arange(4) + delta
    a.hlines(y, z.shift_lo, z.shift_hi, lw=1.6, color=co)
    a.scatter(
        z["shift"],
        y,
        marker=mk,
        color=co,
        s=24,
        edgecolor="white",
        lw=0.6,
        label=n,
        zorder=3,
    )
zero(a, True)
a.set_yticks(range(4), ["21/22  All", "21/22  Sat–Mon", "22/23  All", "22/23  Sat–Mon"])
a.set_ylim(3.45, -0.45)
a.set_xlabel("Reweighted minus raw (pp)")
legend(a)
save(f, "19_selection")

f, a = fig((5.5, 2.15), False)
q = t[t.team == "Chelsea"].sort_values("season")
r = v[v.team.eq("Chelsea")].copy()
r["n"] = r.groupby("season").cumcount()
for y, (_, g) in enumerate(r.groupby("season")):
    for mask, c1, mark in [
        (~g.bet, "#e9e9e9", "s"),
        (g.hit, B, "s"),
        (g.bet & ~g.hit, A, "s"),
    ]:
        a.scatter(g.n[mask] + 1, np.full(mask.sum(), y), marker=mark, c=c1, s=51, lw=0)
a.set_yticks(range(5), years)
a.set_xticks([1, 5, 10, 15, 20, 25, 30, 35, 38])
a.set(xlim=(0.1, 38.9), ylim=(4.55, -0.55), xlabel="Chelsea match number")
for label, co in [("Win", B), ("Draw or loss", A), ("No price", "#e9e9e9")]:
    a.scatter([], [], marker="s", color=co, label=label)
legend(a, 3)
a.spines[["left", "bottom"]].set_visible(False)
a.tick_params(length=0)
save(f, "20_chelsea")

f, a = fig((5.5, 2.8), False)
for i, (season, df) in enumerate(f0.groupby("season")):
    g = df.sort_values(["uk_date", "uk_time", "home"])
    for k, h1 in enumerate(np.array_split(g.index, 5)):
        h = g.loc[h1]
        levels = np.select(
            [
                h.match_id.isna(),
                h.match_id.isin(s[s.action.eq("added")].match_id),
                h.match_id.isin(s.match_id),
            ],
            ["#e9e9e9", A, B],
            default="#8f8f8f",
        )
        a.scatter(
            np.arange(76) + 1,
            np.full(76, i * 6 + k),
            marker="s",
            s=11.2,
            c=levels,
            lw=0,
        )
a.set_yticks(np.arange(5) * 6 + 2, years)
a.set_xticks([])
a.set_ylim(29, -1)
a.set_xlim(0, 77)
for label, co in [
    ("Kept", B),
    ("Added", A),
    ("Missing", "#8f8f8f"),
    ("No settlement", "#e9e9e9"),
]:
    a.scatter([], [], marker="s", color=co, label=label, s=18)
legend(a, 4)
a.spines[["left", "bottom"]].set_visible(False)
a.tick_params(length=0)
save(f, "21_fixtures")

# 切尔西官网赛报中的进球分钟。横坐标按进球顺序排列。
f, a = fig(grid=False)
goals = pd.read_csv(root / "data/bridge.csv")
diff = (goals.Chelsea - goals.United).to_numpy()
x = np.arange(len(goals))
zero(a)
for i in range(1, len(diff)):
    a.plot(
        x[i - 1 : i + 1],
        diff[i - 1 : i + 1],
        lw=2.1,
        c=B if diff[i] > diff[i - 1] else A,
        zorder=2,
    )
for k, c1, n in [(1, B, "Chelsea"), (-1, A, "Man Utd")]:
    sel = np.diff(diff) == k
    a.scatter(
        x[1:][sel],
        diff[1:][sel],
        s=22,
        color=c1,
        label=n,
        zorder=3,
        edgecolor="white",
        lw=0.5,
    )
for i, (_, r) in enumerate(goals.iterrows()):
    a.text(
        i + [-0.13, -0.17, 0, 0.17, -0.17, 0, 0.17, 0.04][i],
        diff[i] + (0.37 if i in (0, 1, 2, 3, 7) else -0.37),
        str(r.Chelsea) + "–" + str(r.United),
        size=8,
        ha="center",
        va="center",
    )
a.set_xticks(x, goals.minute)
a.set_yticks([-1, 0, 1, 2])
a.set(
    xlabel="Scoring minute",
    ylabel="Chelsea goal difference",
    ylim=(-1.8, 2.8),
    xlim=(-0.52, 7.53),
)
legend(a)
save(f, "22_comeback")

f, a = fig()
s23 = s.loc[s.season.eq("2023/24")].reset_index(drop=True)
y = s23.total_profit.to_numpy()
a.vlines(np.arange(1, len(y) + 1), 0, y, color=np.where(y > 0, B, A), lw=0.76)
zero(a)
a.set(
    xlabel="Match number in 2023/24",
    ylabel="Net per match (CNY)",
    ylim=(-175, 1100),
    xlim=(0, len(y) + 2),
)
save(f, "23_single_matches")

f, a = fig(grid=False)
h = s[s.pred_score == "1-1"]
d = matrix(h.ah, h.aa)
heat(
    a,
    d,
    colors.PowerNorm(0.65, vmin=0, vmax=d.values.max()),
    blue,
    lambda v: str(int(v)) if v else "",
)
a.set(xlabel="Away goals", ylabel="Home goals")
save(f, "24_one_all")
