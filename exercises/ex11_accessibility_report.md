# Exercise 11: Accessibility report

One block for each chart of my project work.

**Contrast tool.** The Python script [`ex11_contrast_check.py`](ex11_contrast_check.py) uses the formula of the Web Content Accessibility Guidelines (WCAG 2.x). References: 4.5:1 for text, 3:1 for the parts needed to understand the chart.

**Colour-blindness tool.** The same script simulates three kinds of colour-blindness with the matrices of Machado, Oliveira and Fernandes (2009), at full severity.

**Second tool: WebAIM Contrast Checker.** The AI tool (Claude Code) sent three pairs to the checker on 31/12/2026. The results agree with the script; the difference of 0.01 comes from rounding. I then opened the three links and read the ratios on the website myself.

| Pair | Script | WebAIM |
|---|---|---|
| Green #00806A on white | 4.89:1 | [4.88:1](https://webaim.org/resources/contrastchecker/?fcolor=00806A&bcolor=FFFFFF) |
| Orange #C2500F on white | 4.72:1 | [4.72:1](https://webaim.org/resources/contrastchecker/?fcolor=C2500F&bcolor=FFFFFF) |
| Red #EC4647 on white | 3.79:1 | [3.79:1](https://webaim.org/resources/contrastchecker/?fcolor=EC4647&bcolor=FFFFFF) |

## Chart 1: EU unemployment fell from 10.2% to 6.0%, and countries became more similar

### 1. The chart

[Before](ex11_before_01_trend_eu_countries.png) · After:

![Line chart of unemployment rates in the EU, 2015 to 2025](../outputs/charts/01_trend_eu_countries.png)

### 2. Contrast

| Pair | Colours | Ratio | Reference (WCAG) | Result |
|---|---|---|---|---|
| Title, names and values (text) | #191919 on #FFFFFF | 17.58:1 | 4.5:1 | passes |
| Subtitle, axis text and source (text) | #666666 on #FFFFFF | 5.74:1 | 4.5:1 | passes |
| EU-27 line | #257DE0 on #FFFFFF | 4.13:1 | 3:1 | passes |
| Lines of Greece, Spain and Czechia | #666666 → #191919 on #FFFFFF | 5.74:1 → 17.58:1 | 3:1 | passes |
| Thin lines of the other countries | #D4D4D4 → #8C8C8C on #FFFFFF | **1.48:1** → 3.36:1 | 3:1 | **did not pass**, now passes |
| Gridlines | #E7E7E7 on #FFFFFF | 1.24:1 | not needed: decorative | not changed |

### 3. Colour-blind safety

Only one line has a colour. The EU-27 line is also thicker, Spain is dashed, and four lines have their name at the end. The chart does not use red against green.

### 4. Alternative text

**Short description:** Line chart: unemployment rate in the 27 EU countries and the EU-27, 2015–2025. Details below.

**Long description:** The EU-27 unemployment rate fell from 10.2% in 2015 to 6.0% in 2025, with a small rise in 2020. The distance between the highest and the lowest country fell from 20.6 to 7.7 percentage points. Values in %. EU-27: 2015, 10.2; 2016, 9.3; 2017, 8.3; 2018, 7.4; 2019, 6.8; 2020, 7.2; 2021, 7.1; 2022, 6.2; 2023, 6.1; 2024, 6.0; 2025, 6.0. Greece: 2015, 25.0; 2016, 23.9; 2017, 21.8; 2018, 19.7; 2019, 17.9; 2020, 17.6; 2021, 14.7; 2022, 12.5; 2023, 11.1; 2024, 10.1; 2025, 8.9. Spain: 2015, 22.1; 2016, 19.6; 2017, 17.2; 2018, 15.3; 2019, 14.1; 2020, 15.5; 2021, 14.9; 2022, 13.0; 2023, 12.2; 2024, 11.4; 2025, 10.5. Czechia: 2015, 5.1; 2016, 4.0; 2017, 2.9; 2018, 2.2; 2019, 2.0; 2020, 2.6; 2021, 2.8; 2022, 2.2; 2023, 2.6; 2024, 2.6; 2025, 2.8.

### 5. What I changed

- Thin lines: darker grey. The three named countries became black, so that they still stand out.
- Gridlines: not changed, because they are decorative.

## Chart 2: Women have much higher unemployment in Greece and Spain, but not everywhere

### 1. The chart

[Before](ex11_before_02_gender_gap_2025.png) · After:

![Dot chart of unemployment rates of men and women by country, 2025](../outputs/charts/02_gender_gap_2025.png)

### 2. Contrast

| Pair | Colours | Ratio | Reference (WCAG) | Result |
|---|---|---|---|---|
| Title, names and values (text) | #191919 on #FFFFFF | 17.58:1 | 4.5:1 | passes |
| Subtitle, axis text and source (text) | #666666 on #FFFFFF | 5.74:1 | 4.5:1 | passes |
| Men | #00B894 → #00806A on #FFFFFF | **2.54:1** → 4.89:1 | 3:1 | **did not pass**, now passes |
| Women | #6A4CE2 on #FFFFFF | 5.61:1 | 3:1 | passes |
| Line between the two points | #C2C2C2 → #8C8C8C on #FFFFFF | **1.78:1** → 3.36:1 | 3:1 | **did not pass**, now passes |
| Gridlines | #E7E7E7 on #FFFFFF | 1.24:1 | not needed: decorative | not changed |

### 3. Colour-blind safety

Before the check, only colour separated men and women. Now men are squares and women are circles, and the gap is written as a number with its sign. The chart does not use red against green.

| Kind of colour-blindness | Men (green) becomes | Women (violet) becomes |
|---|---|---|
| Protanopia | #7B7769 | #006CE7 |
| Deuteranopia | #6D6D6C | #0063DF |
| Tritanopia | #00827A | #387291 |

The colours stay above 3:1 on white. With tritanopia both become blue-green tones that are closer to each other, so the shapes are important.

### 4. Alternative text

**Short description:** Dot chart: unemployment rate of men and women in 27 EU countries, 2025. Details below.

**Long description:** In 2025 women had a higher unemployment rate than men in 11 countries, men had a higher rate in 15, and Denmark was equal at 6.4%. The largest gaps are in Greece (women 11.2%, men 7.0%) and Spain (women 11.9%, men 9.3%). The largest gap in the other direction is in Lithuania (women 5.8%, men 7.9%). All values are in the table at the end.

### 5. What I changed

- Shapes: squares for men, circles for women.
- Colours: darker green, darker connecting lines.
- In Ireland, Sweden and Denmark the symbols overlap because the rates are almost equal. I did not change this: the gap column gives the difference, and a note explains Denmark.

## Chart 3: Youth unemployment is higher than the overall rate in every EU country

### 1. The chart

[Before](ex11_before_03_youth_vs_overall.png) · After:

![Two panels comparing youth and overall unemployment rates](../outputs/charts/03_youth_vs_overall.png)

### 2. Contrast

| Pair | Colours | Ratio | Reference (WCAG) | Result |
|---|---|---|---|---|
| Title, names and values (text) | #191919 on #FFFFFF | 17.58:1 | 4.5:1 | passes |
| Subtitle, axis text and source (text) | #666666 on #FFFFFF | 5.74:1 | 4.5:1 | passes |
| Youth | #F47230 → #C2500F on #FFFFFF | **2.88:1** → 4.72:1 | 3:1 | **did not pass**, now passes |
| Overall | #257DE0 on #FFFFFF | 4.13:1 | 3:1 | passes |
| Line between the two points | #C2C2C2 → #8C8C8C on #FFFFFF | **1.78:1** → 3.36:1 | 3:1 | **did not pass**, now passes |
| Gridlines | #E7E7E7 on #FFFFFF | 1.24:1 | not needed: decorative | not changed |

### 3. Colour-blind safety

Before the check, only colour separated the two groups. Now youth has diamonds and overall has circles, and the two lines have their names. The chart does not use red against green.

| Kind of colour-blindness | Youth (orange) becomes | Overall (blue) becomes |
|---|---|---|
| Protanopia | #716300 | #4986E4 |
| Deuteranopia | #8D7D06 | #1F75DE |
| Tritanopia | #D63345 | #0095A3 |

In all three simulations the two colours stay different and above 3:1 on white.

### 4. Alternative text

**Short description:** Two charts: youth (15–24) and overall (15–74) unemployment rates, EU-27 trend 2015–2025 and 27 countries in 2025. Details below.

**Long description:** Left: the EU-27 youth rate fell from 22.4% to 15.2%, and the overall rate from 10.2% to 6.0%. Youth values in %: 2015, 22.4; 2016, 20.7; 2017, 18.6; 2018, 16.7; 2019, 15.7; 2020, 17.6; 2021, 16.7; 2022, 14.6; 2023, 14.6; 2024, 15.0; 2025, 15.2. The overall values are in the description of Chart 1. Right: in 2025 the youth rate is higher in all 27 countries. The highest youth rate is in Romania (26.1%) and the lowest in Germany (7.1%). All values are in the table at the end.

### 5. What I changed

- Shapes: diamonds for youth, circles for overall. Names added to the two lines.
- Colours: darker orange, darker connecting lines.

## Chart 4: Large falls since 2015, but unemployment has risen in 13 countries since 2019

### 1. The chart

The image is the same before and after the check.

![Two bar charts of the change in unemployment rate by country](../outputs/charts/04_change_by_country.png)

### 2. Contrast

| Pair | Colours | Ratio | Reference (WCAG) | Result |
|---|---|---|---|---|
| Title, names and values (text) | #191919 on #FFFFFF | 17.58:1 | 4.5:1 | passes |
| Subtitle, axis text and source (text) | #666666 on #FFFFFF | 5.74:1 | 4.5:1 | passes |
| Bars: rate fell | #257DE0 on #FFFFFF | 4.13:1 | 3:1 | passes |
| Bars: rate rose | #EC4647 on #FFFFFF | 3.79:1 | 3:1 | passes |
| Gridlines | #E7E7E7 on #FFFFFF | 1.24:1 | not needed: decorative | not changed |

### 3. Colour-blind safety

Colour is not the only way: falls go to the left and rises to the right, and each bar has its value with a sign. The chart uses blue and red, not red against green.

| Kind of colour-blindness | Fell (blue) becomes | Rose (red) becomes |
|---|---|---|
| Protanopia | #4986E4 | #756C45 |
| Deuteranopia | #1F75DE | #9F9042 |
| Tritanopia | #0095A3 | #FF0248 |

In all three simulations the two colours stay different and above 3:1 on white.

### 4. Alternative text

**Short description:** Two bar charts: change in unemployment rate by EU country, 2015–2025 and 2019–2025. Details below.

**Long description:** From 2015 to 2025 the rate fell in 23 countries and rose in 4: Sweden, Estonia, Finland and Denmark. The largest falls are in Greece (−16.1 percentage points), Spain (−11.6), Croatia (−11.3) and Cyprus (−10.6). From 2019 to 2025 the rate fell in 14 countries and rose in 13. The largest rises are in Estonia (+3.0) and Finland (+2.9). An asterisk marks countries with a change of method after the starting year. All values are in the table at the end.

### 5. What I changed

Nothing: all the necessary parts pass, and direction and signs already carry the meaning without colour.

## Chart 5: Spain has the highest unemployment rate in the EU, Czechia the lowest (2025)

### 1. The chart

Made with Datawrapper ([online version](https://datawrapper.dwcdn.net/KTYAe/3/)).

[Before](ex11_before_05_country_ranking_2025.png) · After:

![Column chart of the unemployment rate by country, 2025](../outputs/charts/05_datawrapper_country_ranking_2025.png)

### 2. Contrast

The colours were measured in the exported image.

| Pair | Colours | Ratio | Reference (WCAG) | Result |
|---|---|---|---|---|
| Title (text) | #000000 on #FFFFFF | 21.00:1 | 4.5:1 | passes |
| Description and country names (text) | #181818 on #FFFFFF | 17.76:1 | 4.5:1 | passes |
| Note (text) | #656565 on #FFFFFF | 5.83:1 | 4.5:1 | passes |
| Source (text) | #888888 on #FFFFFF | 3.54:1 | 4.5:1 | **does not pass** |
| Numbers on the axis (text) | #A2A2A2 on #FFFFFF | 2.55:1 | 4.5:1 | **does not pass** |
| Bars of the countries | #18A1CD → #767676 on #FFFFFF | **2.99:1** → 4.54:1 | 3:1 | **did not pass**, now passes |
| Bars of Spain and the EU-27 | #18A1CD → #12365C on #FFFFFF | **2.99:1** → 12.30:1 | 3:1 | **did not pass**, now passes |
| Gridlines | #E7E7E7 on #FFFFFF | 1.24:1 | not needed: decorative | not changed |

### 3. Colour-blind safety

The chart uses grey and dark blue, not red against green. The two colours also differ in lightness. Each bar has its name and the bars are in order, so the chart can be read without colours.

### 4. Alternative text

**Short description:** Column chart: unemployment rate in the 27 EU countries and the EU-27, 2025. Details below.

**Long description:** Spain has the highest rate with 10.5%, then Finland 9.7% and Greece 8.9%. Czechia has the lowest with 2.8%. Spain and the EU-27 are in dark blue, the other bars in grey. The EU-27 rate is 6.0%: 13 countries are above it, Portugal is equal and 13 are below. All values are in the table at the end, in the column "Overall 15–74".

### 5. What I changed

- Bars: grey instead of light blue. Dark blue marks the highest country (Spain) and the EU-27.
- Note: it now says that the asterisk refers to Spain and France.
- Not changed: the axis numbers and the source line are still too light. The exact values are in the table at the end, and the source is also written under the chart in the report.

## Values of charts 2, 3, 4 and 5

Rates in % of the labour force, 2025. Changes in percentage points, total 15–74.

| Country | Men | Women | Overall 15–74 | Youth 15–24 | Change 2015–2025 | Change 2019–2025 |
|---|---|---|---|---|---|---|
| Austria | 6.0 | 5.3 | 5.7 | 11.5 | −0.4 | +0.9 |
| Belgium | 6.7 | 5.6 | 6.2 | 17.4 | −2.5 | +0.7 |
| Bulgaria | 3.7 | 3.4 | 3.5 | 13.1 | −6.6 | −1.7 |
| Croatia | 5.4 | 4.3 | 4.9 | 18.3 | −11.3 | −1.7 |
| Cyprus | 4.0 | 4.8 | 4.4 | 13.5 | −10.6 | −2.8 |
| Czechia | 2.5 | 3.1 | 2.8 | 10.4 | −2.3 | +0.8 |
| Denmark | 6.4 | 6.4 | 6.4 | 13.8 | +0.1 | +1.4 |
| Estonia | 8.3 | 6.6 | 7.5 | 20.7 | +1.1 | +3.0 |
| Finland | 10.2 | 9.1 | 9.7 | 21.8 | +0.3 | +2.9 |
| France | 7.8 | 7.6 | 7.7 | 19.8 | −2.7 | −0.8 |
| Germany | 4.2 | 3.5 | 3.8 | 7.1 | −0.6 | +0.9 |
| Greece | 7.0 | 11.2 | 8.9 | 19.1 | −16.1 | −9.0 |
| Hungary | 4.6 | 4.3 | 4.4 | 13.9 | −2.2 | +1.1 |
| Ireland | 4.7 | 4.6 | 4.7 | 11.8 | −5.2 | −0.3 |
| Italy | 5.7 | 6.8 | 6.1 | 20.6 | −5.9 | −3.8 |
| Latvia | 7.7 | 6.1 | 6.9 | 14.8 | −3.0 | +0.6 |
| Lithuania | 7.9 | 5.8 | 6.9 | 14.1 | −2.2 | +0.6 |
| Luxembourg | 6.3 | 6.8 | 6.5 | 19.4 | −0.2 | +0.9 |
| Malta | 3.0 | 2.7 | 2.9 | 10.7 | −2.5 | −1.2 |
| Netherlands | 3.8 | 4.0 | 3.9 | 8.8 | −4.0 | −0.5 |
| Poland | 2.9 | 3.4 | 3.1 | 12.2 | −4.6 | −0.2 |
| Portugal | 5.6 | 6.5 | 6.0 | 19.5 | −7.0 | −0.6 |
| Romania | 6.2 | 6.0 | 6.1 | 26.1 | −2.3 | +1.2 |
| Slovakia | 5.1 | 5.8 | 5.4 | 15.3 | −6.1 | −0.3 |
| Slovenia | 3.6 | 4.3 | 3.9 | 12.1 | −5.1 | −0.5 |
| Spain | 9.3 | 11.9 | 10.5 | 24.9 | −11.6 | −3.6 |
| Sweden | 8.9 | 8.8 | 8.8 | 24.3 | +1.3 | +1.9 |
| EU-27 | 5.8 | 6.2 | 6.0 | 15.2 | −4.2 | −0.8 |

Source: Eurostat, `une_rt_a`, accessed December 2026. Filtered and reshaped by the author.

## Use of AI

Claude Code (Claude Opus 5.6) wrote the script, the chart changes and the draft of this report, including the alternative texts. I made Chart 5 in Datawrapper with a data file and texts prepared by Claude Code.
