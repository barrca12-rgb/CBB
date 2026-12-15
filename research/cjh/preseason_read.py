"""CJH preseason-disagreement read, Read 1 of research/cjh/PLAN.md (pre-registered Oct 29, 2026). Research only.

    python -m research.cjh.preseason_read

Reads the latest CJH snapshot taken before the first 2026-27 tip from the private data repo (../cbb-data), checks its
sha256 against research/cjh/snapshots.csv, and prints only our own numbers: counts, coefficients and records. CJH's
ratings are never written into this repo.

Definitions (PLAN.md, fixed before any game):
- Each source is centered on the mean of the teams both rate (points per 100 possessions).
- d = CJH proj_em - (our off + def); u = (CJH proj_adjo + proj_adjd) - (our off - def); tau = CJH proj_adjt - our tempo.
- G_m = (d_home - d_away) x 0.68; G_t = (u_home + u_away) x 0.68 + (tau_home + tau_away) x 2.1.
- Games: D-I vs D-I, Nov 3-Dec 12, 2026, both teams matched, with the protocol's primary close (cbb/clv_primary.py);
  openers from lines/openers.csv; live projections from reports/cbb_<date>.csv; final scores from ESPN's completed
  games (data.season_games; the card files hold the last run's snapshot, often pre-game).
- Primary: OLS of (home margin + closing home spread) on G_m with intercept, date-clustered SEs. Pass: slope > 0 and
  its 95% interval excludes 0.
"""
from __future__ import annotations

import hashlib
import json
import os

import numpy as np
import pandas as pd

from cbb import clv_primary, data, teams

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
PRIVATE = os.path.join(ROOT, "..", "cbb-data", "research", "cjh", "snapshots")
FIRST_TIP = pd.Timestamp("2026-11-01T14:34:14Z")   # first 2026-27 tip in lines/tipoffs.csv
START, END = "2026-11-03", "2026-12-12"
P = lambda *a: os.path.join(ROOT, *a)


def snapshot() -> tuple[str, dict]:
    led = pd.read_csv(P("research", "cjh", "snapshots.csv"))
    led["t"] = pd.to_datetime(led["snapshot"], format="%Y-%m-%dT%H%MZ", utc=True)
    f = "preseason_projections.json"
    snap = led[(led["t"] < FIRST_TIP) & (led["file"] == f)]["snapshot"].max()
    path = os.path.join(PRIVATE, snap, f)
    sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
    assert sha == led[(led["snapshot"] == snap) & (led["file"] == f)]["sha256"].iloc[0], "sha256 mismatch"
    return snap, json.load(open(path))["teams"]


def disagreements(cjh: dict) -> tuple[pd.DataFrame, list]:
    look = teams.id_lookup("kenpom")
    rows, unmatched = [], []
    for name, v in cjh.items():
        i = look.get(teams.norm(name))
        if i is None:
            unmatched.append(name)
            continue
        rows.append({"espn_id": i, "em": v["proj_em"], "sc": v["proj_adjo"] + v["proj_adjd"], "t": v["proj_adjt"]})
    c = pd.DataFrame(rows).drop_duplicates("espn_id")
    o = pd.read_csv(P("audit", "out", "frozen_preseason_prior_2027.csv"))
    o = o.assign(em=o["off"] + o["def"], sc=o["off"] - o["def"], t=o["tempo"])[["espn_id", "em", "sc", "t"]]
    both = c.merge(o, on="espn_id", suffixes=("_c", "_o"))
    for k in ("em", "sc", "t"):
        both[f"{k}_c"] -= both[f"{k}_c"].mean()
        both[f"{k}_o"] -= both[f"{k}_o"].mean()
    both["d"] = both["em_c"] - both["em_o"]
    both["u"] = both["sc_c"] - both["sc_o"]
    both["tau"] = both["t_c"] - both["t_o"]
    return both[["espn_id", "d", "u", "tau"]], unmatched


def openers() -> pd.DataFrame:
    o = pd.read_csv(P("lines", "openers.csv"))
    o["t"] = pd.to_datetime(o["first_seen"], utc=True, format="mixed", errors="coerce")
    k = o["game_key"].str.split("|", expand=True)
    o["date"] = k[0]
    o["lo"] = o[["home_id", "away_id"]].min(axis=1)
    o["hi"] = o[["home_id", "away_id"]].max(axis=1)
    first = o[o["t"] == o.groupby(["date", "lo", "hi"])["t"].transform("min")]
    return first.groupby(["date", "lo", "hi"]).agg(o_home=("home_id", "first"), o_spread=("open_home_spread", "median"),
                                                   o_total=("open_total", "median")).reset_index()


def primary_closes(g: pd.DataFrame) -> pd.DataFrame:
    """The protocol's primary close for every game, by passing each game through clv_primary.primary as a reference
    home-side spread and an over, so the close rule is the protocol's own code."""
    base = g[["game_id", "date", "home_id", "away_id"]].copy()
    base["logged_at"], base["line"], base["odds"], base["status"] = "2026-11-02T00:00:00Z", 0.0, -110, "ok"
    sp = base.assign(market="spread", side="home", bet_id=base["game_id"].astype(str) + "|spread")
    to = base.assign(market="total", side="over", bet_id=base["game_id"].astype(str) + "|total")
    r = clv_primary.primary(pd.concat([sp, to], ignore_index=True))
    r["game_id"] = r["bet_id"].str.split("|").str[0].astype(int)
    r["m"] = r["bet_id"].str.split("|").str[1]
    w = r.pivot_table(index="game_id", columns="m", values="close_primary", aggfunc="first")
    return w.rename(columns={"spread": "c_spread", "total": "c_total"}).reset_index()


def clustered(y: pd.Series, x: pd.Series, cl: pd.Series) -> dict:
    d = pd.DataFrame({"y": y, "x": x, "c": cl}).dropna()
    X = np.column_stack([np.ones(len(d)), d["x"].to_numpy()])
    b = np.linalg.lstsq(X, d["y"].to_numpy(), rcond=None)[0]
    e = d["y"].to_numpy() - X @ b
    bread = np.linalg.inv(X.T @ X)
    meat = sum(np.outer(X[i].T @ e[i], X[i].T @ e[i]) for i in d.groupby("c").indices.values())
    G = d["c"].nunique()
    V = bread @ meat @ bread * (G / (G - 1))
    se = np.sqrt(np.diag(V))
    return {"n": len(d), "dates": G, "a": b[0], "a_se": se[0], "b": b[1], "se": se[1],
            "lo": b[1] - 1.96 * se[1], "hi": b[1] + 1.96 * se[1]}


def fmt(name: str, r: dict) -> str:
    return (f"  {name}: slope {r['b']:+.3f} (SE {r['se']:.3f}), 95% [{r['lo']:+.3f}, {r['hi']:+.3f}]; "
            f"intercept {r['a']:+.3f} (SE {r['a_se']:.3f}); n {r['n']}, {r['dates']} dates")


def flat(r) -> float:
    if r["result"] == "W":
        return 100 / abs(r["odds"]) if r["odds"] < 0 else r["odds"] / 100
    return -1.0 if r["result"] == "L" else 0.0


def main() -> None:
    snap, cjh = snapshot()
    print(f"CJH snapshot {snap} (latest before the first tip {FIRST_TIP:%Y-%m-%d %H:%M} UTC); sha256 verified")
    dis, unmatched = disagreements(cjh)
    print(f"teams: CJH {len(cjh)}, matched to our prior {len(dis)}; unmatched CJH names: {unmatched}")
    print(f"team disagreement SD (pts/100): d {dis['d'].std():.2f}, u {dis['u'].std():.2f}, tau {dis['tau'].std():.2f}")

    # games: card rows Nov 3-Dec 12 joined to ESPN's completed D-I games
    cards = []
    for d in pd.date_range(START, END).strftime("%Y-%m-%d"):
        f = P("reports", f"cbb_{d}.csv")
        if os.path.exists(f):
            cards.append(pd.read_csv(f, usecols=["game_id", "home_id", "away_id", "model_margin", "model_total"]).assign(date=d))
    c = pd.concat(cards).drop_duplicates("game_id", keep="last")
    fin, _ = data.season_games(2027)
    fin = fin[(fin["date"] >= START) & (fin["date"] <= END)].assign(date=lambda x: x["date"].dt.strftime("%Y-%m-%d"))
    excl = {}
    g = fin[["game_id", "date", "home_id", "away_id", "home_pts", "away_pts"]].merge(
        c.drop(columns=["date", "away_id"]).rename(columns={"home_id": "c_home"}), on=["game_id"], how="left")
    print(f"D-I vs D-I completed games {START} to {END}: {len(g)}")
    excl["no live projection (not on a card)"] = int(g["model_margin"].isna().sum())
    g = g[g["model_margin"].notna()].copy()
    flip = g["c_home"] != g["home_id"]          # card orientation differs from ESPN's: re-orient the projection
    excl["card home/away swapped vs ESPN (re-oriented, kept)"] = int(flip.sum())
    g.loc[flip, "model_margin"] = -g.loc[flip, "model_margin"]
    m = g.merge(dis.add_prefix("h_"), left_on="home_id", right_on="h_espn_id", how="left") \
         .merge(dis.add_prefix("a_"), left_on="away_id", right_on="a_espn_id", how="left")
    excl["a team not matched to CJH"] = int((m["h_d"].isna() | m["a_d"].isna()).sum())
    m = m[m["h_d"].notna() & m["a_d"].notna()].copy()
    m["G_m"] = (m["h_d"] - m["a_d"]) * 0.68
    m["G_t"] = (m["h_u"] + m["a_u"]) * 0.68 + (m["h_tau"] + m["a_tau"]) * 2.1
    m = m.merge(primary_closes(m), on="game_id", how="left")
    excl["no primary close (spread)"] = int(m["c_spread"].isna().sum())
    m = m[m["c_spread"].notna()].copy()
    o = openers()
    m["lo"], m["hi"] = m[["home_id", "away_id"]].min(axis=1), m[["home_id", "away_id"]].max(axis=1)
    m = m.merge(o, on=["date", "lo", "hi"], how="left")
    m["o_spread"] = np.where(m["o_home"] == m["home_id"], m["o_spread"], -m["o_spread"])
    m["margin"] = m["home_pts"] - m["away_pts"]
    m["total"] = m["home_pts"] + m["away_pts"]
    print(f"exclusions: {excl}")
    print(f"games in the primary test: {len(m)}; with a primary close total {int(m['c_total'].notna().sum())}; "
          f"with an opener spread {int(m['o_spread'].notna().sum())}, total {int(m['o_total'].notna().sum())}")
    print(f"G_m: mean {m['G_m'].mean():+.2f}, SD {m['G_m'].std():.2f}; G_t: mean {m['G_t'].mean():+.2f}, SD {m['G_t'].std():.2f}")

    print("\nPRIMARY")
    pr = clustered(m["margin"] + m["c_spread"], m["G_m"], m["date"])
    print(fmt("(home margin + closing home spread) on G_m", pr))
    ok = pr["b"] > 0 and pr["lo"] > 0
    print(f"  result: {'PASS' if ok else 'FAIL'} (pass needs slope > 0 and the 95% interval above 0)")

    print("\nSECONDARY (never decisive)")
    print(fmt("totals: (total - closing total) on G_t", clustered(m["total"] - m["c_total"], m["G_t"], m["date"])))
    print(fmt("opener: (home margin + opening home spread) on G_m", clustered(m["margin"] + m["o_spread"], m["G_m"], m["date"])))
    print(fmt("opener: (total - opening total) on G_t", clustered(m["total"] - m["o_total"], m["G_t"], m["date"])))
    print(fmt("our model: (home margin - live projected margin) on G_m", clustered(m["margin"] - m["model_margin"], m["G_m"], m["date"])))
    print(fmt("our model: (total - live projected total) on G_t", clustered(m["total"] - m["model_total"], m["G_t"], m["date"])))

    # our logged main plays, split by whether CJH's disagreement points the play's way
    b = pd.read_csv(P("bets", "bets.csv"))
    b = b[(b["status"] != "void") & b["bet_type"].isna() & (b["date"] >= START) & (b["date"] <= END)].copy()
    b["game_id"] = b["bet_id"].str.split("|").str[1].astype(int)
    b = b.merge(m[["game_id", "home_id", "G_m", "G_t"]], on="game_id", how="inner")
    side = b["bet_id"].str.split("|").str[3]
    b["agree"] = np.where(b["market"] == "spread", np.where(side == "home", b["G_m"], -b["G_m"]) > 0,
                          np.where(side == "over", b["G_t"], -b["G_t"]) > 0)
    cl = pd.read_csv(P("bets", "clv_primary.csv"))[["bet_id", "clv_primary"]]
    b = b.merge(cl, on="bet_id", how="left")
    b = b[b["result"].isin(["W", "L", "P"])]
    b["flat"] = b.apply(flat, axis=1)
    print("\nOUR MAIN PLAYS on test games, by whether CJH's disagreement agrees with the play")
    for (mk, ag), x in b.groupby(["market", "agree"]):
        w, l, p = (x["result"] == "W").sum(), (x["result"] == "L").sum(), (x["result"] == "P").sum()
        print(f"  {mk:6s} {'agrees  ' if ag else 'disagrees'}: {len(x)} plays, {w}-{l}-{p}, win {w / max(w + l, 1):.1%}, "
              f"flat {x['flat'].sum():+.2f}u at recorded prices, primary CLV {x['clv_primary'].mean():+.2f} pts "
              f"(n {x['clv_primary'].notna().sum()})")
    for ag, x in b.groupby("agree"):
        w, l = (x["result"] == "W").sum(), (x["result"] == "L").sum()
        print(f"  all    {'agrees  ' if ag else 'disagrees'}: {len(x)} plays, {w}-{l}, win {w / max(w + l, 1):.1%}, "
              f"flat {x['flat'].sum():+.2f}u, primary CLV {x['clv_primary'].mean():+.2f} pts")


if __name__ == "__main__":
    main()
