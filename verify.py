"""对随文发布的样本、账本、图件和相对链接做一致性检查。"""

import re
import pandas as pd
import numpy as np
from PIL import Image
from backtest import D, O, ROOT, P, KEY, clock, picks


def keys(t):
    assert not t.duplicated(KEY).any()
    return set(t[KEY].itertuples(index=False, name=None))


def check_forecasts():
    inc = pd.read_csv(D / "additions.csv")
    fix = pd.read_csv(D / "corrections.csv")
    pending = pd.read_csv(O / "unresolved.csv")
    raw = pd.read_csv(D / "original.csv")
    lost = pd.read_csv(D / "missing_sky_predictions_299.csv")
    z = pd.read_csv(O / "matches.csv")
    f = pd.read_csv(D / "fixtures.csv")
    assert len(inc) == 73 and len(fix) == 37 and len(pending) == 232 and len(z) == 1306
    assert inc.columns.tolist() == KEY + [
        "pred_home",
        "pred_away",
        "pred_source",
        "pred_url",
        "pred_time",
    ]
    assert keys(inc) <= keys(lost) and keys(fix) <= keys(raw)
    assert keys(lost) - keys(inc) == keys(pending[pending.action == "missing"])
    assert not keys(z) & keys(pending)
    assert keys(z) | keys(pending) == keys(f.dropna(subset=["match_id"]))
    patch = pd.concat([inc, fix])
    ev = pd.read_csv(D / "evidence.csv")
    pd.testing.assert_frame_equal(
        patch.sort_values(KEY).reset_index(drop=True),
        ev[patch.columns].sort_values(KEY).reset_index(drop=True),
    )
    assert z.pred_url.str.startswith("https://").all() and z.match_id.is_unique
    assert all(clock(row.pred_time) < pd.Timestamp(row.kick) for row in z.itertuples())
    assert pd.read_csv(O / "arithmetic_flags.csv").empty
    assert (z.had_stake.eq(0)).sum() == 67
    assert (z.pred_score == z.actual_score).sum() == 111
    assert (z.total_stake.sum(), z.total_payout.sum(), z.total_profit.sum()) == (
        128925,
        110921.75,
        -18003.25,
    )
    for p in P:
        hit = z[p + "_pick"].eq(z[p + "_actual"]) & z[p + "_open"].eq(1)
        assert np.allclose(z.loc[hit, p + "_pick_sp"], z.loc[hit, p + "_win_sp"])
        assert np.allclose(np.where(hit, z[p + "_pick_sp"] * 25, 0), z[p + "_payout"])
        assert np.allclose(z[p + "_payout"] - z[p + "_stake"], z[p + "_profit"])
    for part in ("stake", "payout", "profit"):
        assert np.allclose(
            z[[p + "_" + part for p in P]].sum(axis=1), z["total_" + part]
        )
    for a, b, crs in [
        (5, 3, "-1:-H"),
        (3, 4, "-1:-A"),
        (0, 5, "0:5"),
        (4, 4, "-1:-D"),
        (3, 3, "3:3"),
    ]:
        assert picks(a, b, -1)["crs"] == crs
    assert len({picks(i, j, 0)["crs"] for i in range(8) for j in range(8)}) == 31
    teams = pd.read_csv(O / "clubs.csv")
    assert teams.jc_bets.sum() == 2914 and len(teams) == 100
    assert (
        len(teams.groupby("team")) == 27
        and teams.groupby("team").size().eq(5).sum() == 14
    )
    assert teams.groupby("season").league_rank.nunique().eq(20).all()
    assert teams.loc[teams.league_rank == 1, "jc_profit"].lt(0).all()


def check_files():
    figs = ROOT / "figures"
    pdfs = sorted(figs.glob("*.pdf"))
    assert len(pdfs) == 24
    for i, pdf in enumerate(pdfs, 1):
        assert pdf.stem.startswith(f"{i:02d}_") and pdf.read_bytes().startswith(b"%PDF")
        for img in [pdf.with_suffix(".png"), figs / "web" / (pdf.stem + ".png")]:
            with Image.open(img) as f:
                assert abs(f.info["dpi"][0] - (1200 if img.parent == figs else 250)) < 1
                f.verify()
    for img in ["stamford-bridge.png", "press-box.png", "terrace-fan.png"]:
        with Image.open(figs / img) as f:
            assert f.width > f.height
            f.verify()
    for md in [ROOT / "README.md", *(ROOT / "docs").glob("*.md")]:
        source = md.read_text(encoding="utf8")
        targets = re.findall(r"\]\(([^)]+)\)", source) + re.findall(
            r"^\[.+?\]: (\S+)", source, re.M
        )
        for target in targets:
            if not target.startswith(("https://", "http://", "#")):
                assert (md.parent / target).exists(), (md, target)


if __name__ == "__main__":
    check_forecasts()
    check_files()
    print(
        "核对通过。1,306 场预测、100 个球队赛季、24 组图表、三幅插画和文内相对链接均通过检查。"
    )
