# Data sources and cleaning

## Raw files

All files come from Eurostat dataset `une_rt_a` (annual data, 2015–2025). Eurostat last updated the data on 10/12/2026.
Files in `data/raw/` are kept exactly as downloaded.

| File in `data/raw/` | Sex | Age | Downloaded | Method |
|---|---|---|---|---|
| `unemployment_total_15_74_2015_2025.xlsx` | Total | 15–74 | 21/12/2026 | Eurostat Data Browser |
| `unemployment_male_15_74_2015_2025.csv` | Male | 15–74 | 30/12/2026 | Eurostat API |
| `unemployment_female_15_74_2015_2025.csv` | Female | 15–74 | 30/12/2026 | Eurostat API |
| `unemployment_youth_15_24_2015_2025.csv` | Total | 15–24 | 30/12/2026 | Eurostat API |

API address (male file):

`https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/une_rt_a/A.Y15-74.PC_ACT.M.?format=SDMX-CSV&startPeriod=2015&endPeriod=2025`

For the other files, replace `Y15-74.PC_ACT.M` with `Y15-74.PC_ACT.F` (female) or `Y15-24.PC_ACT.T` (youth).

## Cleaning decisions

The code is in `notebooks/02_data_cleaning.ipynb`.

| Decision | Reason |
|---|---|
| Use the workbook sheet with unit "Percentage of population in the labour force" (`Sheet 3`) | This is the unemployment rate. `Sheet 2` divides by the total population instead. |
| Keep the 27 EU countries and the EU-27 aggregate; remove other areas | The project covers the EU-27. |
| Label the aggregate as `EU aggregate` in `geo_type` | It must not be counted or ranked as a country. |
| Reshape the workbook from one column per year to one row per country and year | All groups then share one structure for analysis, Matplotlib and Datawrapper. |
| Keep Eurostat flags in their own column | Flagged values need care when compared over time. |
| No values estimated, filled or changed | There are no missing values for the EU-27. |

## Output: `data/processed/unemployment_clean.csv`

1,232 rows = 28 areas × 11 years × 4 groups.

| Column | Meaning |
|---|---|
| `country_code` | Eurostat code (`EL` = Greece, `EU27_2020` = EU-27) |
| `country` | Country name |
| `geo_type` | `Country` or `EU aggregate` |
| `year` | 2015–2025 |
| `sex` | `Total`, `Male` or `Female` |
| `age` | `15-74` or `15-24` |
| `unemployment_rate` | Unemployed people as % of the labour force of the same sex and age group |
| `flag` | `b` = break in time series, `d` = definition differs, empty = no flag |

## Limitations

- **Flags:** 22 of the 297 country values for the total group are flagged. Breaks (`b`) occur in Belgium, Bulgaria, Denmark, Germany, Ireland, Italy, Luxembourg, Hungary and Poland. Spain and France have `d` for 2021–2025. Changes over time in these countries need caution.
- **Youth rate:** its denominator is the labour force aged 15–24, not all young people. Students who are not looking for work are not counted.
- **Overlap:** the 15–74 group includes people aged 15–24, so the two groups are not separate populations.
- **Rounding:** rates are published to one decimal, so very small differences should not be over-interpreted.

## Licence

Eurostat authorises reuse of its data if the source is acknowledged and changes are indicated
([copyright notice](https://ec.europa.eu/eurostat/help/copyright-notice)).

Source: Eurostat, [`une_rt_a`](https://ec.europa.eu/eurostat/databrowser/view/une_rt_a/default/table?lang=en), accessed 21/12/2026 and 30/12/2026.
The data was filtered, reshaped and combined by the author. Eurostat is not responsible for these changes or for the results.
