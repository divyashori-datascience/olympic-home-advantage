# Olympics 1896–2022: team data package

**Source:** Kaggle, "Olympic Summer & Winter Games, 1896–2022" (author: piterfm / Petro Ferman), downloaded 23 Nov 2026. The author scraped the data from olympics.com.
**Raw files:** olympic_hosts.csv (53 Games), olympic_medals.csv (21,697 rows), olympic_results.csv (162,804 rows), olympic_athletes.csv (75,904 athletes). The .pkl file duplicates results.csv and is not used.
**Coverage:** 53 Games, Athens 1896 to Beijing 2022 (30 Summer, 23 Winter). Milano Cortina 2026 and Paris 2024 are **not** included.
**Rebuild:** `python build_team_data.py <raw_folder> <out_folder>` (pandas, openpyxl)

---

## Files for the team
All tables are also in **Olympics_1896-2022_team_data.xlsx**, one tab each.

| File | One row = | Use it for |
|---|---|---|
| 01_medal_table_by_country_and_games | country × Games | medal tables, rankings, dynasties, host effect |
| 02_games_overview | one Games | size of Games over time, # countries, women's share of events, host performance |
| 03_events_by_games_and_discipline | Games × discipline | evolving sports, debuts, disciplines dropped |
| 04_gender_by_games | Games × event gender | gender participation over time |
| 05_participation_by_country_and_games | country × Games (all countries that competed) | who competes vs who wins, zero-medal nations |
| 06_alltime_medals_by_country | country group × season | all-time leaders (Summer / Winter) |
| 07_medals_long_one_row_per_medal | one medal | custom cuts (by discipline, event, athlete) |

---

## Data dictionary (main columns)

**01_medal_table_by_country_and_games**
- game_year, game_season, game_slug: which Games (slug = e.g. `beijing-2022`)
- country_display: short readable name (e.g. "United States", "China")
- country_name: name exactly as competed (e.g. "Soviet Union", "ROC")
- country_group: harmonised label for long-run comparisons (see cleaning decisions)
- country_code: 3-letter code
- is_host: country hosted these Games
- Gold, Silver, Bronze, Total: medal counts (team medals counted once)
- share_of_games_medals_pct: country's share of all medals at those Games
- rank_official: ordering by gold, then silver, then bronze (ties get consecutive ranks)
- rank_by_total: rank by total medals (ties share a rank)

**02_games_overview**
- city, game_location / host_country, start_date, end_date
- n_events, n_disciplines, n_medals
- n_countries_with_medal, n_countries_in_results (countries appearing in results), pct_countries_with_medal
- events_men / events_women / events_mixed / events_open, pct_events_women_or_mixed
- host_medals, host_rank_official

**03_events_by_games_and_discipline**
- discipline, n_events, is_debut (first appearance in this dataset), first_year_in_data, last_year_in_data

**04_gender_by_games**
- event_gender (Men / Women / Mixed / Open), n_events, n_medals, pct_of_games_events

**05_participation_by_country_and_games**
- entries: result rows (an athlete or a team entered in an event)
- events_entered: distinct events entered
- named_athletes: distinct athlete profiles linked (undercounts team sports, see caveats)
- medals_total, won_medal, medals_per_100_entries

**06_alltime_medals_by_country**
- games_with_medal, Gold, Silver, Bronze, Total, first_medal_year, last_medal_year (per season)

**07_medals_long_one_row_per_medal**
- discipline, event, event_gender, medal_type, participant_type (Athlete / GameTeam), athlete_name (empty for teams), country columns, is_host

---

## Cleaning decisions
1. **Team medals are counted once.** In the raw medals file, team events are sometimes stored as one row per team member (e.g. 2 rows for a 2-man bobsleigh gold). Team medals were deduplicated per Games, event, medal and country. Check: totals match the official tables (e.g. Tokyo 2020: 1,080 medals, USA 39/41/33; Beijing 2022: 327 medals, Norway 16/8/13; Vancouver 2010: Canada 14/7/5).
2. **Country names are kept as competed** (`country_name`), plus two helper columns:
   - `country_display`: shorter names only (no merging).
   - `country_group`: merges only Russia / ROC / Olympic Athletes from Russia into "Russia (incl. ROC/OAR)" and relabels FRG / GDR as "West Germany (FRG)" / "East Germany (GDR)".
   - **Not merged:** Soviet Union, Unified Team, Czechoslovakia, Yugoslavia, unified Germany. ⚠️ **Team decision needed** if anyone wants long-run lines such as "USSR → Russia" or "all Germanys".
3. **Host country:** "Australia, Sweden" (Melbourne 1956, where equestrian events were held in Stockholm) is treated as Australia.
4. **4 duplicate athlete-medal rows** in the raw file were removed.
5. **Renamed sports are harmonised** so they form one continuous line over time. Examples: Gymnastics Artistic → Artistic Gymnastics, Synchronized Swimming → Artistic Swimming, Equestrian Dressage / Eventing / Jumping / Vaulting → Equestrian, Baseball + Softball → Baseball/Softball, Short Track → Short Track Speed Skating, plus spelling fixes (Speed skating → Speed Skating). The original name is kept in `discipline_original`, and events are still identified by their original discipline, so no events or medals are merged. Rugby is left as in the raw data. "Rugby" covers 1900–1924 (15-a-side) **and** 2016 (actually sevens), while "Rugby Sevens" is 2020 only. Treat 2016 as sevens if you analyse rugby. The rename list was inspired by a public Kaggle notebook on the same dataset and checked against the data.

---

## Caveats and risks (for section 1.2)
- **Medal counts reflect olympics.com today,** including later reallocations after doping cases. So some numbers differ from what was announced at the time (e.g. London 2012 USA: 47/27/30 in this data vs 46/29/29 at the Games).
- **The number of events grew massively** (Summer: 43 in 1896 to 339 in 2020; Winter: 16 in 1924 to 109 in 2022). Raw medal totals aren't comparable over time, so use shares (`share_of_games_medals_pct`) for long-run comparisons.
- **Changing countries:** the Soviet Union, Unified Team (1992), East/West Germany, Czechoslovakia and Yugoslavia no longer exist. Russia competed as "Olympic Athletes from Russia" (2018) and "ROC" (2020/2022).
- **Participation data is partial:** `n_countries_in_results` and `05_participation` only include countries present in the results file. For early Games and team sports, athlete names are often missing, so `named_athletes` undercounts. Use it for broad patterns, not exact delegation sizes.
- **No population, GDP or other context** in this dataset. Adding it would require merging external data (e.g. World Bank).
- **Gender** is only available at event level (Men / Women / Mixed / Open), not per athlete.
- **Boycotts** (1976, 1980, 1984) distort individual Games.

---

## Draft text for team section 1.2 (edit freely)
> We use the Kaggle dataset "Olympic Summer & Winter Games, 1896–2022" (Ferman, 2022), which was scraped from the official olympics.com results pages. It covers all 53 modern Olympic Games from Athens 1896 to Beijing 2022 and consists of four linked tables: host Games, medals, full event results and athlete profiles. No external data was merged. We restructured the raw files into tidy tables (medals per country and Games, Games overview, events per discipline, gender split and participation), and counted team medals once per team, since the raw data partly stores one row per team member. Our totals match the official medal tables. Risks: the number of events and nations grew strongly over time, so raw counts are not comparable without normalising. Several countries changed or no longer exist (USSR, GDR/FRG, ROC). Medal counts include later doping reallocations. Participation data is incomplete for early Games and team sports. The dataset ends in 2022, so the most recent Games (Paris 2024, Milano Cortina 2026) are not included.
