# Exercise 4: Cleaning report

**Project:** Unemployment in Europe (2015–2025)

**My question:** How has unemployment changed across EU countries between 2015 and 2025, and how does it differ between men and women and between young people and the overall labour force?

**My data:** four files from the Eurostat dataset [`une_rt_a`](https://ec.europa.eu/eurostat/databrowser/view/une_rt_a/default/table?lang=en), annual unemployment rates.

| Short name | File in `data/raw/` | Group | Format |
|---|---|---|---|
| Total | `unemployment_total_15_74_2015_2025.xlsx` | Both sexes, 15–74 | Excel, one column per year |
| Male | `unemployment_male_15_74_2015_2025.csv` | Men, 15–74 | CSV, one row per area and year |
| Female | `unemployment_female_15_74_2015_2025.csv` | Women, 15–74 | CSV, one row per area and year |
| Youth | `unemployment_youth_15_24_2015_2025.csv` | Both sexes, 15–24 | CSV, one row per area and year |

## 1. Cleaning plan

> **Note on timing.** I inspected the Excel file before cleaning, but I did not write a formal plan at that time. I wrote this table afterwards, from the problems found during the inspection (`notebooks/01_data_understanding.ipynb`) and the cleaning (`notebooks/02_data_cleaning.ipynb`).

**What was looked at.** The inspection covered the sheets, units, years, areas, data types, missing values, duplicates and flags. The data fits the question: it has all 27 EU countries, all years from 2015 to 2025, and the groups that I compare.

| Problem | Task | Priority |
|---|---|---|
| The workbook has three data sheets with different units. Only one contains the unemployment rate. | Fit for the question: choose the right sheet | 1 |
| The workbook has one column per year, each followed by a flag column. The CSV files have one row per area and year. | Structure: one row per observation | 2 |
| When Python reads the workbook, 6 of the 11 years are text and 5 are numbers. | Type and format | 3 |
| Missing values are written as `:`. There are 6, all for Bosnia and Herzegovina (2015–2020). | NULL values | 4 |
| The workbook uses country names and the CSV files use codes, for example "Greece" and `EL`. | Spelling: one name and one code per country | 5 |
| The files contain areas outside the EU-27, and the EU-27 aggregate looks like a country. | Fit for the question: select and label areas | 6 |
| The same area, year and group could appear twice. | Duplicates: check, then remove if needed | Last |

## 2. Cleaning log

The original files (v1) are untouched. The steps are code in `notebooks/02_data_cleaning.ipynb`, so they can be repeated from the raw files at any time. For this reason, only the raw files and the final file are saved. The intermediate versions exist only while the notebook runs.

| Step | What changed | Rows or cells affected | Version |
|---|---|---|---|
| 1 | Total: selected `Sheet 3`, unit "Percentage of population in the labour force" | 1 of 3 data sheets kept | v1 → v2 |
| 2 | Total: years converted to whole numbers | 11 header cells (6 were text, 5 were numbers) | v2 → v3 |
| 3 | All files: kept the 27 EU countries and the EU-27 aggregate. Removed 8 non-EU countries, and the euro area aggregate `EA21` from the CSV files | Total: 36 → 28 areas. Each CSV file: 401 → 308 rows | v3 → v4 |
| 4 | Total: changed from one column per year to one row per area and year | 28 areas × 11 years = 308 rows | v4 → v5 |
| 5 | All files: same column names, country names and codes; added `geo_type` (`Country` or `EU aggregate`) | 4 × 308 rows | v5 → v6 |
| 6 | The four files were put into one table. Empty flags are stored as empty text; the flags `b` and `d` are kept | 1,232 rows | v6 → v7 |
| 7 | Duplicates checked on country, year, sex and age | 0 found, 0 removed | v7 (final) |

No unemployment rate was changed. No missing value was filled or estimated: the 6 missing values belong to a country removed in step 3.

## 3. Before and after

**Before:** the four files in `data/raw/`. **After:** `data/processed/unemployment_clean.csv`.

| | Before | After |
|---|---|---|
| Files | 4 (1 Excel, 3 CSV) | 1 CSV |
| Areas | 36 (Excel), 37 (each CSV) | 28 (27 countries + EU-27) |
| Rows | Excel: 36, with 11 years side by side. CSV: 401 each | 1,232 (28 areas × 11 years × 4 groups) |
| Missing values | 6 (written as `:`) | 0 |
| Duplicates | 0 | 0 |
| Highest rate in 2025, total | Bosnia and Herzegovina, 12.2% | Spain, 10.5% |

The last row shows why the selection matters. Without it, a ranking of "EU countries" would start with a country that is not in the EU.

**Checks**

- The notebook stops if there are missing values, duplicates, rates outside 0–100, unknown flags or a wrong number of rows.
- For every country and year, the total rate lies between the male and female rates (tolerance 0.1, because of rounding).
- All 1,232 values and flags were compared with a separate download from Eurostat: no differences.

**Random check of entire rows.** Five rows were drawn at random from the final file. The AI tool (Claude Code) requested the same five values again from the Eurostat website (data API) on 31/12/2026: no differences. I then looked at the five values on the Eurostat website myself.

| Country | Year | Sex | Age | Rate in my file | Rate in Eurostat |
|---|---|---|---|---|---|
| Greece | 2023 | Total | 15–24 | 26.7 | 26.7 |
| Netherlands | 2022 | Male | 15–74 | 3.3 | 3.3 |
| Netherlands | 2022 | Total | 15–74 | 3.5 | 3.5 |
| Belgium | 2020 | Total | 15–24 | 15.9 | 15.9 |
| Germany | 2017 | Total | 15–74 | 3.5 | 3.5 |

## 4. Limits of my data

- **Estimates from a sample.** The source is the EU Labour Force Survey, a household sample survey. Its results have sampling errors, and my files do not say how large they are. I do not over-interpret small differences.
- **People not covered.** The survey covers private households. People who live in collective or institutional households are excluded.
- **Changes of method.** Eurostat marks 22 of the 297 country values of the total group:
  - `b`, break in time series (12 values): Belgium, Bulgaria, Denmark, Germany, Hungary, Ireland, Italy, Luxembourg and Poland.
  - `d`, definition differs (10 values): Spain and France, 2021–2025. My files do not explain the difference.

  Changes over time in these countries may partly come from the method. The survey also has a new legal basis since 1 January 2021.
- **The youth rate is easy to misread.** It is a percentage of the labour force aged 15–24, not of all young people. Students who do not look for work are not counted.
- **The groups overlap.** The 15–74 group includes people aged 15–24.
- **Rounding.** The rates have one decimal, so differences of about 0.1 may only be rounding.
- **What is missing.** The data does not show why unemployment changed. It has no information on long-term unemployment, education or people who stopped looking for work.

## Sources

- Data: Eurostat, [`une_rt_a`](https://ec.europa.eu/eurostat/databrowser/view/une_rt_a/default/table?lang=en), accessed 21/12/2026 and 30/12/2026. Filtered, reshaped and combined by the author. Eurostat is not responsible for these changes.
- Survey method: Eurostat, [Employment and unemployment (Labour force survey), metadata](https://ec.europa.eu/eurostat/cache/metadata/EN/employ_esms.htm).

## Use of AI

Claude Code (Claude Opus 5.6) wrote the cleaning code, ran the checks and drafted this report. The code transforms the data; the AI did not edit any value by hand. The details are in `ai-usage/ai_usage_log.md` and will be declared in the Generative AI Usage appendix.
