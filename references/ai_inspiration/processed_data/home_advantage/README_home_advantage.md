# Home advantage data package (Divya)

Built from the team's cleaned Olympics data (Kaggle, Olympic Summer & Winter Games 1896–2022) with `build_home_data.py`.
**Measure:** a host's share of all medals at those Games (`share_of_games_medals_pct`). Shares are used instead of raw counts because the number of events grew strongly over time.

## Files (CSV + Olympics_home_advantage_data.xlsx)
| File | One row = | What it shows |
|---|---|---|
| H1_host_performance | one host Games | host's medal share at home vs the 2 Games before and after, rank before / at home / after, boost factor |
| H2_host_timelines_window | host × Games (4 Games before to 4 after) | each host's medal share around its home Games, for timelines or before–during–after comparisons |
| H3_switzerland_all_games | Swiss team per Games | Switzerland's medals, share and rank in every Games, with host flag (St. Moritz 1928, 1948) |

## Key columns
- **share_home_pct:** host's share of all medals at its home Games
- **share_2_games_before_pct / share_2_games_after_pct:** average share in the 2 previous / next Games of the same season (0 if no medals)
- **boost_vs_before_x:** share at home ÷ share before (empty when the share before was 0)
- **change_vs_before_pct_points:** difference in percentage points
- **improved_at_home, dropped_after:** true/false
- **boycott_flag:** 1976, 1980, 1984 Summer (boycotts distort shares)
- **games_relative_to_home** (H2): -4 … 0 (home) … +4

## Headline facts (checked)
- **Improvement:** 44 of 49 hosts won a bigger share of medals at home than in their 2 previous Games. Median boost 1.6×.
- **Fall-back:** 45 of 49 hosts dropped back again in the 2 Games after (a before, peak, after pattern).
- **Exceptions** (no boost): Finland 1952, USA 1960 Winter, Austria 1976 Winter, USA 1996, Italy 2006 Winter.
- **Big jumps:** Spain 1992 (0.64% → 2.70%, about 4×); Great Britain 2012 (4.28% → 6.79%); China 2008 ranked 1st.
- **Switzerland:**
  - St. Moritz 1948: 10 medals (3 gold), 14.7% of all medals, vs 4.1% in the 2 Games before (about 3.6×) and 5.7% after.
  - St. Moritz 1928: 1 medal (no "before" comparison, first Games after 1924).

## Context (verify the latest before publishing)
- Switzerland is the only candidate in "privileged dialogue" with the IOC for the 2038 Winter Games and has until the end of 2027 to prepare its bid.
- The Federal Council backed hosting in June 2026.
- Parliament's vote on financial support was expected in December 2026.
- It would be the first Swiss Winter Games since St. Moritz 1948.

## Caveats
- **Correlation, not cause:** hosts also get automatic qualification places, more athletes, more funding before the Games, and sometimes choose new sports they are strong in. Home advantage isn't only the crowd.
- **Boycotts** (1976, 1980, 1984) inflate or deflate some hosts; they're flagged.
- **Early Games** (1896–1912) had few nations and very uneven participation; many hosts dominated by default.
- **Changing countries:** USSR / Russia, West Germany / Germany and Yugoslavia are kept as competed (country_group). Russia is grouped with ROC / OAR.
- **The 2-Games-before baseline** is a simple choice. Other baselines (e.g. 3 Games, or the same season only, which is what's used here) give slightly different numbers.
- **Ends with 2022:** Paris 2024 and Milano Cortina 2026 aren't included.
