# Power BI chart: unemployment rate by country, 2025

> **Not used.** The second visualization tool of the project is Datawrapper (Chart 5). These instructions are optional.

This chart ranks the 27 EU countries by unemployment rate in 2025. It complements the Python charts, which show changes over time and differences between groups.

**Data:** `data/processed/unemployment_clean.csv` (created by `notebooks/02_data_cleaning.ipynb`)
**Power BI file:** save as `powerbi/unemployment_europe.pbix`

## 1. Load the data

1. Open Power BI Desktop and choose **Get data → Text/CSV**.
2. Select `data/processed/unemployment_clean.csv` and click **Transform Data**.
3. Check the column types: `year` = Whole number, `unemployment_rate` = Decimal number, all others (including `age`) = Text.
4. Click **Close & Apply**. The table must have 1,232 rows.

## 2. Build the chart

1. Add a **Clustered bar chart**.
2. Drag `country` to **Y-axis** and `unemployment_rate` to **X-axis**.
3. Click the arrow on `unemployment_rate` and choose **Average**. Each bar uses only one value, so this shows the original rate.
4. In the **Filters** pane, under *Filters on this visual*, add these four filters:

| Field | Value |
|---|---|
| `year` | 2025 |
| `sex` | Total |
| `age` | 15-74 |
| `geo_type` | Country |

All four are necessary. Without them, Power BI averages different years and groups together.

5. Open the **…** menu of the chart and sort by `unemployment_rate`, descending.

## 3. Format the chart

- **Title:** Spain has the highest unemployment rate in the EU, Czechia the lowest (2025)
- **X-axis title:** Unemployment rate (% of labour force, ages 15–74). Start the axis at 0.
- **Data labels:** on, one decimal.
- **Reference line:** in the Analytics pane, add a constant line at 6.0 and name it "EU-27: 6.0%".
- **Text box below the chart:** Source: Eurostat, une_rt_a, accessed December 2026. Filtered and reshaped by the author.
- Make the chart tall enough to show all 27 countries without scrolling.

## 4. Check the result

- 27 bars, and no bar called "EU-27".
- Highest: Spain 10.5, Finland 9.7, Greece 8.9, Sweden 8.8, France 7.7.
- Lowest: Bulgaria 3.5, Poland 3.1, Malta 2.9, Czechia 2.8.
- 13 countries are above 6.0, Portugal is equal to it, and 13 are below.

If the numbers differ, check the four filters first.

## 5. Save

1. Save the file as `powerbi/unemployment_europe.pbix`.
2. Save an image of the chart as `outputs/charts/05_powerbi_country_ranking_2025.png` for the report.

## Limitation

Spain and France have the Eurostat flag `d` (definition differs) in 2025, so their comparison with other countries needs caution.
