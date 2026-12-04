"""
Build tidy team tables from the Kaggle dataset
"Olympic Summer & Winter Games, 1896-2022" (piterfm / Ferman).
Usage: python build_team_data.py <raw_folder> <out_folder>
"""
import sys, os
import pandas as pd
import numpy as np

RAW, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)

hosts = pd.read_csv(f"{RAW}/olympic_hosts.csv")
medals = pd.read_csv(f"{RAW}/olympic_medals.csv")
results = pd.read_csv(f"{RAW}/olympic_results.csv", low_memory=False)

# ---------- Games lookup ----------
hosts["city"] = hosts.game_name.str.replace(r"\s\d{4}$", "", regex=True)
hosts["start_date"] = hosts.game_start_date.str[:10]
hosts["end_date"] = hosts.game_end_date.str[:10]
# host location -> country_name as used in medals file
HOST_FIX = {
    "United States": "United States of America", "China": "People's Republic of China",
    "USSR": "Soviet Union", "Australia, Sweden": "Australia",
}
hosts["host_country"] = hosts.game_location.replace(HOST_FIX)
games = hosts[["game_slug", "game_year", "game_season", "game_name", "city",
               "game_location", "host_country", "start_date", "end_date"]]

# ---------- Country harmonisation ----------
# country_name = as competed (kept untouched); country_group = harmonised label for long-run comparisons
GROUP = {
    "ROC": "Russia (incl. ROC/OAR)", "Olympic Athletes from Russia": "Russia (incl. ROC/OAR)",
    "Russian Federation": "Russia (incl. ROC/OAR)",
    "Federal Republic of Germany": "West Germany (FRG)",
    "German Democratic Republic (Germany)": "East Germany (GDR)",
    "Czech Republic": "Czechia",
    "People's Republic of China": "China", "United States of America": "United States",
    "Republic of Korea": "South Korea", "Democratic People's Republic of Korea": "North Korea",
    "Islamic Republic of Iran": "Iran", "Hong Kong, China": "Hong Kong",
    "MIX": "Mixed teams (multi-nation)",
}
SHORT = {"People's Republic of China": "China", "United States of America": "United States",
         "Republic of Korea": "South Korea", "Democratic People's Republic of Korea": "North Korea",
         "German Democratic Republic (Germany)": "East Germany (GDR)",
         "Federal Republic of Germany": "West Germany (FRG)", "Islamic Republic of Iran": "Iran",
         "Hong Kong, China": "Hong Kong", "Czech Republic": "Czechia", "MIX": "Mixed teams (multi-nation)"}

def add_country_cols(df):
    df["country_group"] = df.country_name.map(GROUP).fillna(df.country_name)
    df["country_display"] = df.country_name.map(SHORT).fillna(df.country_name)
    return df

# ---------- Discipline names: harmonise renames (original kept) ----------
DISC = {
    "Gymnastics Artistic": "Artistic Gymnastics", "Gymnastics Rhythmic": "Rhythmic Gymnastics",
    "Trampoline": "Trampoline Gymnastics", "Synchronized Swimming": "Artistic Swimming",
    "Cycling BMX": "Cycling BMX Racing",
    "Equestrian Dressage": "Equestrian", "Equestrian Eventing": "Equestrian",
    "Equestrian Jumping": "Equestrian", "Equestrian  Vaulting": "Equestrian",
    "Baseball": "Baseball/Softball", "Softball": "Baseball/Softball",
    "Short Track": "Short Track Speed Skating",
    "Speed skating": "Speed Skating", "Figure skating": "Figure Skating",
    "Cross Country Skiing": "Cross-Country Skiing",
}
for df in (medals, results):
    df["discipline_original"] = df.discipline_title
    df["discipline_title"] = df.discipline_title.replace(DISC)

# ---------- Medals: one row per medal ----------
KEY = ["slug_game", "discipline_original", "event_title", "event_gender", "medal_type"]
ath = medals[medals.participant_type == "Athlete"].drop_duplicates(
    KEY + ["athlete_url", "athlete_full_name", "country_name"])
team = medals[medals.participant_type == "GameTeam"].drop_duplicates(KEY + ["country_name"])
medal_rows = pd.concat([ath, team], ignore_index=True)
medal_rows["medal_type"] = medal_rows.medal_type.str.title()
medal_rows = medal_rows.merge(games[["game_slug", "game_year", "game_season", "host_country"]],
                              left_on="slug_game", right_on="game_slug", how="left")
medal_rows = add_country_cols(medal_rows)
medal_rows["is_host"] = medal_rows.country_name == medal_rows.host_country

medals_long = medal_rows[["game_year", "game_season", "slug_game", "discipline_title", "discipline_original", "event_title",
                          "event_gender", "medal_type", "participant_type", "athlete_full_name",
                          "country_name", "country_display", "country_group",
                          "country_3_letter_code", "is_host"]].rename(columns={
    "slug_game": "game_slug", "discipline_title": "discipline", "event_title": "event",
    "athlete_full_name": "athlete_name", "country_3_letter_code": "country_code"})
medals_long = medals_long.sort_values(["game_year", "game_season", "discipline", "event", "medal_type"])

# ---------- T1: medal table per country per Games ----------
t1 = (medal_rows.pivot_table(index=["game_slug", "game_year", "game_season", "country_name",
                                    "country_display", "country_group", "country_3_letter_code"],
                             columns="medal_type", values="discipline_title", aggfunc="size",
                             fill_value=0).reset_index())
for c in ["Gold", "Silver", "Bronze"]:
    if c not in t1: t1[c] = 0
t1["Total"] = t1[["Gold", "Silver", "Bronze"]].sum(axis=1)
t1["share_of_games_medals_pct"] = (t1.Total / t1.groupby("game_slug").Total.transform("sum") * 100).round(2)
t1 = t1.sort_values(["game_year", "game_season", "Gold", "Silver", "Bronze"],
                    ascending=[True, True, False, False, False])
t1["rank_official"] = t1.groupby("game_slug").cumcount() + 1   # gold-first ordering
t1["rank_by_total"] = t1.groupby("game_slug").Total.rank(ascending=False, method="min").astype(int)
t1 = t1.merge(games[["game_slug", "host_country"]], on="game_slug")
t1["is_host"] = t1.country_name == t1.host_country
t1 = t1.drop(columns="host_country").rename(columns={"country_3_letter_code": "country_code"})
t1 = t1[["game_year", "game_season", "game_slug", "country_display", "country_name", "country_group",
         "country_code", "is_host", "Gold", "Silver", "Bronze", "Total",
         "share_of_games_medals_pct", "rank_official", "rank_by_total"]]

# ---------- Participation from results ----------
res = results.merge(games[["game_slug", "game_year", "game_season"]], left_on="slug_game",
                    right_on="game_slug", how="left")
res = add_country_cols(res)
part = (res.groupby(["game_slug", "game_year", "game_season", "country_name", "country_display",
                     "country_group"])
        .agg(entries=("event_title", "size"),
             events_entered=("event_title", lambda s: s.nunique()),
             named_athletes=("athlete_url", "nunique"))
        .reset_index())
part = part.merge(t1[["game_slug", "country_name", "Total"]], on=["game_slug", "country_name"], how="left")
part["Total"] = part.Total.fillna(0).astype(int)
part["won_medal"] = part.Total > 0
part["medals_per_100_entries"] = (part.Total / part.entries * 100).round(2)
t5 = part.rename(columns={"Total": "medals_total"}).sort_values(["game_year", "game_season", "country_display"])

# ---------- T2: Games overview ----------
ev = medal_rows.drop_duplicates(["slug_game", "discipline_original", "event_title", "event_gender"])
ov = games.copy()
ov["n_events"] = ov.game_slug.map(ev.groupby("slug_game").size())
ov["n_disciplines"] = ov.game_slug.map(ev.groupby("slug_game").discipline_title.nunique())
ov["n_medals"] = ov.game_slug.map(medal_rows.groupby("slug_game").size())
ov["n_countries_with_medal"] = ov.game_slug.map(t1.groupby("game_slug").size())
ov["n_countries_in_results"] = ov.game_slug.map(part.groupby("game_slug").size())
ov["pct_countries_with_medal"] = (ov.n_countries_with_medal / ov.n_countries_in_results * 100).round(1)
g = ev.groupby(["slug_game", "event_gender"]).size().unstack(fill_value=0)
for c in ["Men", "Women", "Mixed", "Open"]:
    ov[f"events_{c.lower()}"] = ov.game_slug.map(g[c] if c in g else pd.Series(dtype=int)).fillna(0).astype(int)
ov["pct_events_women_or_mixed"] = ((ov.events_women + ov.events_mixed) / ov.n_events * 100).round(1)
hostrow = t1[t1.is_host].set_index("game_slug")
ov["host_medals"] = ov.game_slug.map(hostrow.Total).fillna(0).astype(int)
ov["host_rank_official"] = ov.game_slug.map(hostrow.rank_official)
t2 = ov.sort_values(["game_year", "game_season"])

# ---------- T3: events by Games x discipline ----------
t3 = (ev.groupby(["slug_game", "discipline_title"]).size().rename("n_events").reset_index()
      .merge(games[["game_slug", "game_year", "game_season"]], left_on="slug_game", right_on="game_slug"))
first = t3.groupby(["game_season", "discipline_title"]).game_year.min().rename("first_year_in_data")
last = t3.groupby(["game_season", "discipline_title"]).game_year.max().rename("last_year_in_data")
t3 = t3.merge(first, on=["game_season", "discipline_title"]).merge(last, on=["game_season", "discipline_title"])
t3["is_debut"] = t3.game_year == t3.first_year_in_data
t3 = t3[["game_year", "game_season", "game_slug", "discipline_title", "n_events", "is_debut",
         "first_year_in_data", "last_year_in_data"]].rename(columns={"discipline_title": "discipline"})
t3 = t3.sort_values(["game_year", "game_season", "discipline"])

# ---------- T4: gender by Games ----------
t4e = ev.groupby(["slug_game", "event_gender"]).size().rename("n_events")
t4m = medal_rows.groupby(["slug_game", "event_gender"]).size().rename("n_medals")
t4 = pd.concat([t4e, t4m], axis=1).reset_index().merge(
    games[["game_slug", "game_year", "game_season"]], left_on="slug_game", right_on="game_slug")
t4["pct_of_games_events"] = (t4.n_events / t4.groupby("slug_game").n_events.transform("sum") * 100).round(1)
t4 = t4[["game_year", "game_season", "game_slug", "event_gender", "n_events", "n_medals",
         "pct_of_games_events"]].sort_values(["game_year", "game_season", "event_gender"])

# ---------- T6: all-time per country & season ----------
t6 = (t1.groupby(["game_season", "country_group"])
      .agg(games_with_medal=("game_slug", "nunique"), Gold=("Gold", "sum"), Silver=("Silver", "sum"),
           Bronze=("Bronze", "sum"), Total=("Total", "sum"), first_medal_year=("game_year", "min"),
           last_medal_year=("game_year", "max"))
      .reset_index().sort_values(["game_season", "Gold", "Total"], ascending=[True, False, False]))

# ---------- Save ----------
tables = {
    "01_medal_table_by_country_and_games": t1,
    "02_games_overview": t2,
    "03_events_by_games_and_discipline": t3,
    "04_gender_by_games": t4,
    "05_participation_by_country_and_games": t5,
    "06_alltime_medals_by_country": t6,
    "07_medals_long_one_row_per_medal": medals_long,
}
for name, df in tables.items():
    df.to_csv(f"{OUT}/{name}.csv", index=False)
with pd.ExcelWriter(f"{OUT}/Olympics_1896-2022_team_data.xlsx") as xw:
    short = ["01_medal_table", "02_games_overview", "03_events_by_discipline", "04_gender",
             "05_participation", "06_alltime_by_country", "07_medals_long"]
    for (name, df), sn in zip(tables.items(), short):
        df.to_excel(xw, sheet_name=sn, index=False)
for name, df in tables.items():
    print(f"{name}: {df.shape}")
