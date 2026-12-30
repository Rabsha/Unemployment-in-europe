# AI usage log (draft)

This log records how generative AI was used in the project. It is the basis for Appendix A of the report and must be adapted to the official course template.

Items marked **TODO** must be completed by the student.

## Tools

| Tool | Used for | Conversation |
|---|---|---|
| Claude Code (Claude Opus 5.6, Anthropic) | Code, charts, checks and documentation | [Export of the conversation](conversation_claude_code.md) |
| ChatGPT (TODO: model) | Learning the concepts of the project | TODO: add link or export |

## Claude Code: what the AI produced

Dates of use: 30/12/2026 and 31/12/2026

| Task | AI contribution | Files |
|---|---|---|
| Data inspection | Identified the correct sheet, units, flags and missing values. Extended the student's three starting cells. | `notebooks/01_data_understanding.ipynb` |
| Data collection | Downloaded three additional datasets from the Eurostat API. | male, female and youth files in `data/raw/` |
| Data cleaning | Wrote the code and explanations. | `notebooks/02_data_cleaning.ipynb`, `data/processed/unemployment_clean.csv` |
| Analysis | Wrote the code, charts and first version of the findings. | `notebooks/03_analysis_and_charts.ipynb`, `outputs/charts/` |
| Documentation | Wrote the methodology and Power BI instructions, and updated the README. | `methodology/data_cleaning.md`, `powerbi/README.md`, `README.md` |
| Exercise 4 | Wrote the draft of the cleaning report from the notebooks. | `exercises/ex04_cleaning_report.md` |
| Exercises 1, 7 and 11 | Wrote the drafts and the contrast script, and changed the colours and shapes of charts 1 to 3. | `exercises/`, `notebooks/03_analysis_and_charts.ipynb` |
| Chart 5 | Prepared the data file, the texts and the instructions, and compared the published data with the file: no differences. The student made the chart in Datawrapper. | `outputs/charts/05_country_ranking_2025_data.csv` |
| Report | Wrote the draft of all sections, including the alternative texts, and built the slides. | `report/` |
| Conversation | Exported the real conversation from the saved file, removed the student ID and e-mail, and translated the student's messages into English. | `ai-usage/conversation_claude_code.md` |
| This log | Wrote the draft. | `ai-usage/ai_usage_log.md` |

## Checks made by the AI tool

- All values and flags in the cleaned table were compared with a separate Eurostat download: no differences.
- The notebooks were run from start to finish without errors.
- The numbers in the written findings were compared with the calculated tables.

## Errors found and corrected

- Pandas read some years as text and others as numbers. An automatic check stopped the notebook, and the code was corrected.
- One chart used colours that are hard to distinguish for colour-blind readers. They were changed.
- The AI first counted 9 non-EU countries in the workbook. The correct number is 8.

## Student contribution

- Chose the topic, dataset, period and initial research questions, and downloaded the original workbook.
- Set up the repository and environment, and wrote the first cells of notebook 01.
- Made and published Chart 5 in Datawrapper.
- Ran the notebooks and looked at the output, read the numbers in the charts and read the slides of the report.
- Changed the colours and the note of Chart 5, chose Datawrapper and not Power BI as the second tool, and chose the licence CC BY 4.0.
