"""
Home-advantage data package (Divya).
Input: team_data folder (01_medal_table..., 02_games_overview...)
Usage: python build_home_data.py <team_data_folder> <out_folder>
"""
import sys, os
import pandas as pd

TEAM, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
t = pd.read_csv(f"{TEAM}/01_medal_table_by_country_and_games.csv")
o = pd.read_csv(f"{TEAM}/02_games_overview.csv").sort_values(["game_season", "game_year"])

def share(country, slugs):
    """mean medal share of a country over a list of Games (0 if no medals; None if no Games)"""
    if len(slugs) == 0:
        return None
    s = t[(t.game_slug.isin(slugs)) & (t.country_group == country)].set_index("game_slug").share_of_games_medals_pct
    return round(sum(s.get(g, 0.0) for g in slugs) / len(slugs), 2)

def rank(country, slug):
    r = t[(t.game_slug == slug) & (t.country_group == country)].rank_official
    return int(r.iloc[0]) if len(r) else None

rows, long = [], []
for season, og in o.groupby("game_season"):
    og = og.reset_index(drop=True)
    for i, g in og.iterrows():
        h = t[(t.game_slug == g.game_slug) & (t.is_host)]
        if h.empty:
            continue
        c = h.country_group.iloc[0]
        before = og.iloc[max(0, i - 2):i].game_slug.tolist()
        after = og.iloc[i + 1:i + 3].game_slug.tolist()
        rows.append({
            "game_year": g.game_year, "game_season": season, "city": g.city, "host_country": c,
            "medals_home": int(h.Total.iloc[0]), "gold_home": int(h.Gold.iloc[0]),
            "share_home_pct": h.share_of_games_medals_pct.iloc[0],
            "share_2_games_before_pct": share(c, before) if len(before) == 2 else None,
            "share_2_games_after_pct": share(c, after) if len(after) == 2 else None,
            "rank_home": int(h.rank_official.iloc[0]),
            "rank_games_before": rank(c, before[-1]) if before else None,
            "rank_games_after": rank(c, after[0]) if after else None,
            "boycott_flag": g.game_year in (1976, 1980, 1984) and season == "Summer",
        })
        # long: host's share over a window of +-4 Games, for timeline / slope charts
        for j in range(max(0, i - 4), min(len(og), i + 5)):
            gg = og.iloc[j]
            long.append({"host_game_year": g.game_year, "game_season": season, "host_country": c,
                         "game_year": gg.game_year, "games_relative_to_home": j - i,
                         "is_home_games": j == i,
                         "share_pct": share(c, [gg.game_slug]),
                         "rank_official": rank(c, gg.game_slug)})

h1 = pd.DataFrame(rows).sort_values(["game_year", "game_season"])
h1["boost_vs_before_x"] = (h1.share_home_pct / h1.share_2_games_before_pct).round(2)
h1.loc[h1.share_2_games_before_pct == 0, "boost_vs_before_x"] = None
h1["change_vs_before_pct_points"] = (h1.share_home_pct - h1.share_2_games_before_pct).round(2)
h1["improved_at_home"] = h1.share_home_pct > h1.share_2_games_before_pct
h1["dropped_after"] = h1.share_2_games_after_pct < h1.share_home_pct
h2 = pd.DataFrame(long).sort_values(["game_season", "host_game_year", "game_year"])
h3 = t[t.country_group == "Switzerland"][["game_year", "game_season", "Gold", "Silver", "Bronze", "Total",
                                          "share_of_games_medals_pct", "rank_official", "is_host"]]

tables = {"H1_host_performance": h1, "H2_host_timelines_window": h2, "H3_switzerland_all_games": h3}
for n, df in tables.items():
    df.to_csv(f"{OUT}/{n}.csv", index=False)
with pd.ExcelWriter(f"{OUT}/Olympics_home_advantage_data.xlsx") as xw:
    for n, df in tables.items():
        df.to_excel(xw, sheet_name=n, index=False)
v = h1.dropna(subset=["share_2_games_before_pct"])
print(len(h1), "host Games;", int(v.improved_at_home.sum()), "of", len(v), "improved vs 2 Games before")
print("median boost:", v.boost_vs_before_x.median())
a = h1.dropna(subset=["share_2_games_after_pct"])
print(int(a.dropped_after.sum()), "of", len(a), "dropped again in the 2 Games after")
print(h1[h1.host_country == "Switzerland"].to_string(index=False))
print(h1[~h1.improved_at_home & h1.share_2_games_before_pct.notna()][["game_year", "game_season", "host_country", "share_home_pct", "share_2_games_before_pct"]].to_string(index=False))
