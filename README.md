# The Home Bonus

**Do Olympic host nations win more medals at home?**
A data story for *Data Visualisation & Narration* · MSc Applied Information and Data Science · HSLU · HS26

<!-- Add a preview of your final page here: outputs/final/<file>.png -->

---

## Key findings

| | |
|---|---|
| **42 of 47** | host nations won a bigger share of medals at home |
| **1.6×** | the typical host's medal share at home, compared with its two previous Games |
| **0.8×** | one Games later – the bonus is gone |
| **≈ 22** | Swiss medals at a 2038 home Winter Games, if the typical bonus held (14 in 2022) |

---

## Project structure

```
data/
  raw/                 course dataset (not committed – see data/raw/README.md)
  processed/           my cleaned data
src/                   my data preparation and analysis
outputs/final/         final A4 page
docs/                  AI disclosure
references/
  ai_inspiration/      AI sketches and exploratory code (not part of the submission)
```

---

## Reproduce

<!-- Add the commands for your own scripts here. -->

---

## Method

- **Medal share** – a country's medals ÷ all medals awarded at those Games
- **Home bonus** – medal share at home ÷ average share in the two previous Games of the same season
- **Scope** – 47 hosts, 1904–2022 (1896 and 1900 lack two earlier Games)
- **Team events** – counted once per team


---

## Data

*Olympic Summer & Winter Games, 1896–2022* – Kaggle (piterfm), the dataset recommended by the course.

## AI use

AI was used for ideation and research only. See [`docs/AI_DISCLOSURE.md`](docs/AI_DISCLOSURE.md).

## Author

Divya · HSLU MSc IDS · 2026
