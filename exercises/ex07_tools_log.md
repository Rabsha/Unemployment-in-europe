# Exercise 7: Log of my tests with tools

## Paper sketch

![Hand-drawn bar chart of the unemployment rate in Spain, Greece, the EU-27, Germany and Czechia, 2025](ex07_sketch.jpg)

I drew this sketch by hand on 31/12/2026, **after** Chart 5 and not before it, following a simple layout suggested by the AI tool. It shows the idea of Chart 5 with four countries and the EU-27, from the highest to the lowest rate. The heights show the order, not the exact scale; the values are written below the names.

## Tests

Data for all tests: `data/processed/unemployment_clean.csv` (Eurostat, `une_rt_a`).

| Date | Tool or library | What I tried (chart and data) | Result | Kept or dropped, and why |
|---|---|---|---|---|
| 30/12/2026 | Matplotlib 3.11.2 | Line chart: rate of all EU countries, 2015–2025. Four colours for EU-27, Greece, Spain and Czechia | Image not kept | **Dropped.** The blue and violet lines were too similar for colour-blind readers |
| 30/12/2026 | Matplotlib 3.11.2 | Same line chart: only the EU-27 in blue, three countries in dark grey, Spain dashed | [Image](ex11_before_01_trend_eu_countries.png) | **Dropped.** The thin lines of the other countries were too light (contrast 1.48:1) |
| 30/12/2026 | Matplotlib 3.11.2 | Same line chart: darker thin lines, three countries in black | [Chart 1](../outputs/charts/01_trend_eu_countries.png) | **Kept.** It shows the EU trend and that countries became more similar |
| 30/12/2026 | Matplotlib 3.11.2 | Dot chart: men and women by country, 2025. Circles for both groups | [Image](ex11_before_02_gender_gap_2025.png) | **Dropped.** Only colour separated the groups, and the green was too light (2.54:1) |
| 30/12/2026 | Matplotlib 3.11.2 | Same dot chart: squares for men, circles for women, darker green | [Chart 2](../outputs/charts/02_gender_gap_2025.png) | **Kept.** It shows the size and the direction of the gap in each country |
| 30/12/2026 | Matplotlib 3.11.2 | Two panels: youth and overall rate, EU-27 trend and countries in 2025. Circles for both groups | [Image](ex11_before_03_youth_vs_overall.png) | **Dropped.** Only colour separated the groups, and the orange was too light (2.88:1) |
| 30/12/2026 | Matplotlib 3.11.2 | Same two panels: diamonds for youth, circles for overall, darker orange, names on the lines | [Chart 3](../outputs/charts/03_youth_vs_overall.png) | **Kept.** It shows the trend and that the result is the same in every country |
| 30/12/2026 | Matplotlib 3.11.2 | Bar chart: change in the rate by country, 2015–2025 and 2019–2025 | [Chart 4](../outputs/charts/04_change_by_country.png) | **Kept.** Two periods show that the result depends on the starting year |
| 30/12/2026 | Datawrapper (online) | Column chart: ranking of the 27 countries and the EU-27 by unemployment rate, 2025. All bars in light blue. [Data file](../outputs/charts/05_country_ranking_2025_data.csv) | [Image](ex11_before_05_country_ranking_2025.png) | **Dropped.** The blue was slightly too light (contrast 2.99:1) and the EU-27 did not stand out |
| 31/12/2026 | Datawrapper (online) | Same column chart: grey bars, Spain and the EU-27 in dark blue, clearer note | [Chart 5](../outputs/charts/05_datawrapper_country_ranking_2025.png), [online version](https://datawrapper.dwcdn.net/KTYAe/3/) | **Kept.** It shows the position of each country in 2025 compared with the EU-27 |

## Use of AI

Claude Code (Claude Opus 5.6) wrote the chart code and suggested the changes. The code is in `notebooks/03_analysis_and_charts.ipynb`. I made the Datawrapper chart myself on the website; Claude Code prepared the data file, the texts and the step-by-step instructions.
