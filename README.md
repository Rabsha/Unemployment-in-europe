
# Unemployment in Europe

## 1. Project Overview

This project explores unemployment trends across European Union countries between 2015 and 2025.

The main objective is to understand how unemployment has changed over time and how it differs between countries and population groups.

## 2. Research Questions

- How has unemployment changed across EU countries from 2015 to 2025?
- How does unemployment differ between males and females?
- Are young people more affected by unemployment than the overall labour force?
- Which countries have experienced the largest changes?

These questions will be evaluated using the available data.

## 3. Data Source

The data is collected from Eurostat.

Dataset: Annual unemployment statistics (une_rt_a)

Source:
https://ec.europa.eu/eurostat/databrowser/view/une_rt_a/default/table?lang=en

Period: 2015–2025

Geographical focus: the 27 European Union countries (EU-27).

Four files are used: total, male and female (ages 15–74) and youth (ages 15–24). Download details, cleaning decisions and limitations are in [methodology/data_cleaning.md](methodology/data_cleaning.md).

**Data licence:** Eurostat authorises reuse if the source is acknowledged and changes are indicated ([copyright notice](https://ec.europa.eu/eurostat/help/copyright-notice)). The data was filtered, reshaped and combined for this project. Eurostat is not responsible for these changes or for the results.

## 4. Tools and Technologies

- Python
- Pandas
- Matplotlib
- Datawrapper
- Jupyter Notebook
- Microsoft Excel

## 5. Project Structure

- `data/raw/`: Original downloaded datasets.
- `data/processed/`: Cleaned datasets.
- `notebooks/`: Data analysis and Python code.
- `outputs/charts/`: Generated visualizations.
- `methodology/`: Data sources, cleaning decisions and limitations.
- `exercises/`: Course exercises.
- `powerbi/`: Instructions for an optional Power BI chart (not used in the project).
- `report/`: Project report and draft.
- `ai-usage/`: AI usage documentation.

## 6. How to Run the Project

### Step 1: Clone or download the repository.

### Step 2: Create a virtual environment.

```bash
python -m venv .venv
```

### Step 3: Activate the environment.

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies.

```bash
pip install -r requirements.txt
```

### Step 5: Open Jupyter Notebook.

```bash
jupyter notebook
```

Open the notebooks folder and run the notebooks in this order:

1. `01_data_understanding.ipynb`: inspects the original workbook.
2. `02_data_cleaning.ipynb`: creates `data/processed/unemployment_clean.csv`.
3. `03_analysis_and_charts.ipynb`: answers the research questions and creates the charts.

If `import pandas` fails, select the `.venv` environment as the notebook kernel.

## 7. Main Results

- The EU-27 unemployment rate fell from 10.2% in 2015 to 6.0% in 2025.
- In 2025 women had the higher rate in 11 countries and men in 15; Denmark was equal.
- The youth rate was higher than the overall rate in every EU country and every year.
- The largest fall since 2015 was in Greece (−16.1 percentage points). Since 2019 the rate has risen in 13 countries.

![Unemployment trend in EU countries](outputs/charts/01_trend_eu_countries.png)

## 8. Project Status

- [x] Data collection and cleaning
- [x] Analysis and Python charts
- [x] Chart 5 with a second tool: [Datawrapper](https://datawrapper.dwcdn.net/KTYAe/3/) ([image](outputs/charts/05_datawrapper_country_ranking_2025.png), [data](outputs/charts/05_country_ranking_2025_data.csv))
- [ ] Course exercises (drafts): [1 AI statement](exercises/ex01_personal_statement.md), [4 cleaning report](exercises/ex04_cleaning_report.md), [7 tools log](exercises/ex07_tools_log.md), [11 accessibility report](exercises/ex11_accessibility_report.md)
- [ ] Project report ([draft PDF](report/unemployment_europe_draft.pdf))
