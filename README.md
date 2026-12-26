<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img src="assets/banner-light.svg" width="100%" alt="Mohammed Shaarif. Data Analyst: SQL, BI, statistics. Data you can trust. Explained so you can act. Hyderabad, India. Open to Data Analyst and BI roles, available to join now.">
</picture>

<p>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/mail-dark.svg"><img src="assets/mail-light.svg" height="16" alt="Email"></picture>
<a href="mailto:mo.shaarif01@gmail.com">mo.shaarif01@gmail.com</a>
<br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/icon-linkedin-dark.svg"><img src="assets/icon-linkedin-light.svg" height="16" alt=""></picture> <a href="https://www.linkedin.com/in/mohammed-shaarif">LinkedIn</a> &nbsp;·&nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/icon-web-dark.svg"><img src="assets/icon-web-light.svg" height="16" alt=""></picture> <a href="https://shaarif-mohammed.github.io">Portfolio</a> &nbsp;·&nbsp;
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/icon-credly-dark.svg"><img src="assets/icon-credly-light.svg" height="16" alt=""></picture> <a href="https://www.credly.com/users/shaarif-mohammed">Credly</a>
</p>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-about-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/h-about-light.svg">
  <img src="assets/h-about-light.svg" width="100%" alt="About my work">
</picture>

Most of the effort in analytics goes into the parts a dashboard never shows: settling the grain of every table, reconciling sources that disagree and testing a figure before anyone reads it. That's the part I enjoy most. When it's done well, the number at the end is one a non-technical team can act on without second-guessing it.

The three projects below are public proof of that way of working, each built end to end. They connect: QueryLens leads because it runs on the warehouse from the second project, and the third is a focused Power BI investigation.

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-projects-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/h-projects-light.svg">
  <img src="assets/h-projects-light.svg" width="100%" alt="Featured projects">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-querylens-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/h-querylens-light.svg">
  <img src="assets/h-querylens-light.svg" width="78%" alt="Project 01: QueryLens, an AI analytics copilot">
</picture>

**[Repository](https://github.com/Shaarif-Mohammed/QueryLens)** · [Live demo](https://querylens-ai-copilot.streamlit.app) · [Ask it whether late deliveries hurt reviews](https://querylens-ai-copilot.streamlit.app/?q=Do+late+deliveries+get+worse+reviews+than+on-time+ones%3F)

**Ask a database a business question in plain English and get an answer you can check.**

Type a question and QueryLens returns the SQL it ran, the result, a chart and a short explanation. The LLM only drafts the query. Code decides whether it runs and checks every number in the explanation against the real result, so a confident wrong figure never reaches the user.

- **Guardrails:** allow-list validator for every query · read-only connection with a time limit · each figure in the explanation matched to the result, with one automatic rewrite on a mismatch
- **Semantic layer:** 33 business metric definitions · one follow-up question kept in context · a list of questions the data can't answer, so it says so instead of guessing
- **Tested:** 309 automated tests (290 offline, 19 against live services) · 57 issues from live testing fixed · 31 of 31 correct on a question set verified directly in SQL
- **Example:** late orders average 2.57 stars, against 4.29 for on-time ones

<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" /> <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL" /> <img src="https://img.shields.io/badge/Gemini_on_Vertex_AI-8E75B2?style=flat-square&logo=googlegemini&logoColor=white" alt="Gemini on Vertex AI" /> <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit" /> <img src="https://img.shields.io/badge/sqlparse-65A30D?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjZmZmIiBzdHJva2Utd2lkdGg9IjIiPjxwYXRoIGQ9Ik04IDZsLTYgNiA2IDZNMTYgNmw2IDYtNiA2Ii8%2BPC9zdmc%2B" alt="sqlparse" /> <img src="https://img.shields.io/badge/Plotly-7A5CFA?style=flat-square&logo=plotly&logoColor=white" alt="Plotly" /> <img src="https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest" />

<details>
<summary><b>How a question becomes an answer</b></summary>
<br>

```mermaid
flowchart LR
    A[Question] --> B[Gemini drafts SQL]
    B --> C{Allow-list<br/>validator}
    C -->|rejected| X[Blocked, never run]
    C -->|ok| D[(Read-only Postgres<br/>with time limit)]
    D --> E[Result facts + chart]
    E --> F[Gemini explains]
    F --> G{Every figure<br/>matches the result?}
    G -->|no| F2[One automatic rewrite]
    G -->|yes| H[Answer]
```

</details>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-marketplace-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/h-marketplace-light.svg">
  <img src="assets/h-marketplace-light.svg" width="78%" alt="Project 02: Marketplace Analytics Platform">
</picture>

**[Repository](https://github.com/Shaarif-Mohammed/Marketplace-Analytics-Platform)** · [Live dashboard on Tableau Public](https://public.tableau.com/views/MarketplaceAnalyticsPlatform/ExecutiveOverview?:language=en-US&:display_count=n&:origin=viz_share_link)

**A full BI platform on a real Brazilian marketplace's public data, from raw CSVs to live dashboards.**

Olist, a Brazilian marketplace, published ~100K anonymised orders from 2016–2018 as 9 linked tables. This project turns them into a PostgreSQL warehouse, reusable SQL analyses, statistical and machine-learning models, and a live Tableau workbook. The whole thing reloads from scratch and gives the same results every time.

- **Key findings:** only 3% of customers ever ordered again, and the rate barely changed from one cohort to the next · delivery speed carried 81% of the Random Forest's feature importance for review scores
- **Under the hood:** multi-fact star schema with the grain stated per table · idempotent two-layer ETL bulk-loaded with `COPY` · 12 data-quality findings written up · 13 SQL views (RFM, CLV, cohort retention, seller scorecards) and 4 materialised tables

<img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL" /> <img src="https://img.shields.io/badge/SQL-0EA5E9?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjZmZmIiBzdHJva2Utd2lkdGg9IjIiPjxlbGxpcHNlIGN4PSIxMiIgY3k9IjUiIHJ4PSI4IiByeT0iMyIvPjxwYXRoIGQ9Ik00IDV2MTRjMCAxLjcgMy42IDMgOCAzczgtMS4zIDgtM1Y1Ii8%2BPHBhdGggZD0iTTQgMTJjMCAxLjcgMy42IDMgOCAzczgtMS4zIDgtMyIvPjwvc3ZnPg%3D%3D" alt="SQL" /> <img src="https://img.shields.io/badge/pandas-E70488?style=flat-square&logo=pandas&logoColor=white" alt="pandas" /> <img src="https://img.shields.io/badge/SciPy-0054A6?style=flat-square&logo=scipy&logoColor=white" alt="SciPy" /> <img src="https://img.shields.io/badge/statsmodels-16A34A?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjZmZmIiBzdHJva2Utd2lkdGg9IjIiPjxwYXRoIGQ9Ik0zIDN2MThoMTgiLz48cGF0aCBkPSJNNyAxNWw0LTUgMyAzIDUtNiIvPjwvc3ZnPg%3D%3D" alt="statsmodels" /> <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn" /> <img src="https://img.shields.io/badge/Tableau-E97627?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU%2BVGFibGVhdTwvdGl0bGU%2BPHBhdGggZmlsbD0iI2ZmZiIgZD0iTTExLjY1NC4xNzRWMi4zNzdIOS42ODJ2LjU4aDEuOTcyVjUuMTZoLjY5NlYyLjk1N2gxLjk3di0uNThoLTEuOTdWLjE3NGgtLjM0OHptNi4wMyAyLjI2MmwtLjAwMiAxLjYyM3YxLjYyM2gtMi45NTd2LjkyN2gyLjk1N3YzLjE4OEgxOC43MjVsLjAxMS0xLjU4Mi4wMi0xLjU3NiAxLjQ2NS0uMDIgMS40Ni0uMDF2LS45MjdIMTguNzI4VjIuNDM2aC0uNTIyem0tMTIuNDA3LjA2VjUuNjg2SDIuMjkxdi45MjVINS4yNzdWOS44MDFoLjk4NVY2LjYxaDMuMDEzdi0uOTI1SDYuMjYyVjIuNDk2SDUuNzd6bTYuMDg2IDUuMjd2My41OTNIOC4wNnYxLjE4OGgzLjMwNHYzLjU5NmgxLjI4di0zLjU5NkgxNS45NTN2LTEuMTg4SDEyLjY0M1Y3Ljc2NmgtLjYzN3ptOS43MjEgMS41NXYyLjIyMWgtMi4wMTJ2LjgxMWgyLjAxMnYyLjI2MWguODg3di0yLjI2MUgyNHYtLjgxMWgtMi4wMjlWOS4zMTdoLS40MjJ6bS0xOS4xMTEuMTMxVjExLjYyMUgwdi42MjFIMS45NzN2Mi4xOTRIMi42NHYtMi4xOTRoMnYtLjYySDIuNjA5VjkuNDQ2aC0uMzE4em0xNS43MDkgNC41MTZ2My4yNTRoLTMuMDE2di45MjdoMy4wMTZ2My4yMTdoMS4wNzJ2LTMuMjE2SDIxLjc0di0uOTI4SDE4Ljc1NHYtMy4yNTRoLS41MzN6bS0xMi40NjMuMDA4djMuMjQ2SDIuMjYydi45MjhoMi45NTd2My4xODlINi4zMnYtMy4xODloMi45NTV2LS45MjhINi4zMlYxMy45N2gtLjU1em02LjMxNiA0LjU3OGwuMDAyIDEuMTAzdjEuMUg5LjU2NnYuODEyaDEuOTcxdjIuMjYyaC45MjhsLjAxMi0xLjExOS4wMTctMS4xNDNIMTQuNDYzdi0uODEyaC0yVjE4LjU0OWgtLjQ2NXoiLz48L3N2Zz4%3D" alt="Tableau" />

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-retail-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/h-retail-light.svg">
  <img src="assets/h-retail-light.svg" width="78%" alt="Project 03: Retail Profit Leakage Analysis">
</picture>

**[Repository and report screenshots](https://github.com/Shaarif-Mohammed/Retail-Profit-Leakage-Analysis)**

**Finding out where a retailer selling well is still quietly losing money.**

The Sample Superstore dataset shows a retailer with ~$2.33M in sales and ~$292K in profit, yet many of its order lines lose money. This project models 10K+ order lines in PostgreSQL. A 6-page Power BI report then traces those losses from the overall picture down to a single product.

- **Key findings:** $157K in gross losses · sales discounted above 30% bring in about 11% of revenue but cause roughly 82% of the losses · Binders, Tables, Machines and Bookcases make up ~72% of them · losses grew from $32.2K to $54.2K over the years in the data
- **Under the hood:** one sales fact and five dimensions, built in 7 ordered SQL scripts · DAX measures for profit and margin, plus time intelligence (YTD, prior year, YoY) · drill-through, synced slicers, custom tooltips and button navigation

<img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL" /> <img src="https://img.shields.io/badge/SQL-0EA5E9?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjZmZmIiBzdHJva2Utd2lkdGg9IjIiPjxlbGxpcHNlIGN4PSIxMiIgY3k9IjUiIHJ4PSI4IiByeT0iMyIvPjxwYXRoIGQ9Ik00IDV2MTRjMCAxLjcgMy42IDMgOCAzczgtMS4zIDgtM1Y1Ii8%2BPHBhdGggZD0iTTQgMTJjMCAxLjcgMy42IDMgOCAzczgtMS4zIDgtMyIvPjwvc3ZnPg%3D%3D" alt="SQL" /> <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" /> <img src="https://img.shields.io/badge/EDA-C026D3?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjZmZmIiBzdHJva2Utd2lkdGg9IjIiPjxjaXJjbGUgY3g9IjEwIiBjeT0iMTAiIHI9IjYiLz48cGF0aCBkPSJNMTQuNSAxNC41TDIxIDIxIi8%2BPHBhdGggZD0iTTcgMTJ2LTJtMyAyVjhtMyA0di0zIi8%2BPC9zdmc%2B" alt="EDA" /> <img src="https://img.shields.io/badge/Jupyter_Notebook-F37626?style=flat-square&logo=jupyter&logoColor=white" alt="Jupyter Notebook" /> <img src="https://img.shields.io/badge/Power_BI-F2C811?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU%2BUG93ZXIgQkk8L3RpdGxlPjxwYXRoIGZpbGw9IiNmZmYiIGQ9Ik0xMCAxMmExIDEgMCAwIDEgMSAxdjExSDRhMSAxIDAgMCAxLTEtMVYxM2ExIDEgMCAwIDEgMS0xaDZabS0yLS41VjdhMSAxIDAgMCAxIDEtMWg2YTEgMSAwIDAgMSAxIDF2MTdoLTQuNVYxM2ExLjUgMS41IDAgMCAwLTEuNS0xLjVIOFptNS02VjFhMSAxIDAgMCAxIDEtMWg2YTEgMSAwIDAgMSAxIDF2MjJhMSAxIDAgMCAxLTEgMWgtMy41VjdBMS41IDEuNSAwIDAgMCAxNSA1LjVoLTJaIi8%2BPC9zdmc%2B" alt="Power BI" /> <img src="https://img.shields.io/badge/DAX-D97706?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU%2BUG93ZXIgQkk8L3RpdGxlPjxwYXRoIGZpbGw9IiNmZmYiIGQ9Ik0xMCAxMmExIDEgMCAwIDEgMSAxdjExSDRhMSAxIDAgMCAxLTEtMVYxM2ExIDEgMCAwIDEgMS0xaDZabS0yLS41VjdhMSAxIDAgMCAxIDEtMWg2YTEgMSAwIDAgMSAxIDF2MTdoLTQuNVYxM2ExLjUgMS41IDAgMCAwLTEuNS0xLjVIOFptNS02VjFhMSAxIDAgMCAxIDEtMWg2YTEgMSAwIDAgMSAxIDF2MjJhMSAxIDAgMCAxLTEgMWgtMy41VjdBMS41IDEuNSAwIDAgMCAxNSA1LjVoLTJaIi8%2BPC9zdmc%2B" alt="DAX" />

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-activity-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/h-activity-light.svg">
  <img src="assets/h-activity-light.svg" width="100%" alt="Contribution activity">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Shaarif-Mohammed/Shaarif-Mohammed/output/activity-dark.svg?v=2">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Shaarif-Mohammed/Shaarif-Mohammed/output/activity-light.svg?v=2">
  <img src="https://raw.githubusercontent.com/Shaarif-Mohammed/Shaarif-Mohammed/output/activity-light.svg?v=2" width="100%" alt="My GitHub contributions since June 2026, by day, redrawn daily">
</picture>

<br><br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-repofiles-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/h-repofiles-light.svg">
  <img src="assets/h-repofiles-light.svg" width="100%" alt="What&#x27;s in my repositories">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Shaarif-Mohammed/Shaarif-Mohammed/output/repo-files-dark.svg?v=2">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Shaarif-Mohammed/Shaarif-Mohammed/output/repo-files-light.svg?v=2">
  <img src="https://raw.githubusercontent.com/Shaarif-Mohammed/Shaarif-Mohammed/output/repo-files-light.svg?v=2" width="100%" alt="Files across my public repositories: SQL scripts, Python files, notebooks, dashboards, app files, test files, config files and docs, counted daily">
</picture>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-toolkit-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/h-toolkit-light.svg">
  <img src="assets/h-toolkit-light.svg" width="100%" alt="What I build with">
</picture>

<p align="center">
<img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL" /> <img src="https://img.shields.io/badge/SQL-0EA5E9?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjZmZmIiBzdHJva2Utd2lkdGg9IjIiPjxlbGxpcHNlIGN4PSIxMiIgY3k9IjUiIHJ4PSI4IiByeT0iMyIvPjxwYXRoIGQ9Ik00IDV2MTRjMCAxLjcgMy42IDMgOCAzczgtMS4zIDgtM1Y1Ii8%2BPHBhdGggZD0iTTQgMTJjMCAxLjcgMy42IDMgOCAzczgtMS4zIDgtMyIvPjwvc3ZnPg%3D%3D" alt="SQL" /> <img src="https://img.shields.io/badge/Dimensional_modelling-8B5CF6?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjZmZmIiBzdHJva2Utd2lkdGg9IjIiPjxyZWN0IHg9IjkiIHk9IjkiIHdpZHRoPSI2IiBoZWlnaHQ9IjYiIHJ4PSIxIi8%2BPGNpcmNsZSBjeD0iNCIgY3k9IjQiIHI9IjIiLz48Y2lyY2xlIGN4PSIyMCIgY3k9IjQiIHI9IjIiLz48Y2lyY2xlIGN4PSI0IiBjeT0iMjAiIHI9IjIiLz48Y2lyY2xlIGN4PSIyMCIgY3k9IjIwIiByPSIyIi8%2BPHBhdGggZD0iTTYgNmwzIDNNMTggNmwtMyAzTTYgMThsMy0zTTE4IDE4bC0zLTMiLz48L3N2Zz4%3D" alt="Dimensional modelling" /> <img src="https://img.shields.io/badge/ETL-14B8A6?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjZmZmIiBzdHJva2Utd2lkdGg9IjIiPjxlbGxpcHNlIGN4PSI2IiBjeT0iNiIgcng9IjQiIHJ5PSIyIi8%2BPHBhdGggZD0iTTIgNnY1YzAgMS4xIDEuOCAyIDQgMnM0LS45IDQtMlY2Ii8%2BPHBhdGggZD0iTTEyIDEyaDZtLTMtM2wzIDMtMyAzIi8%2BPHJlY3QgeD0iMTgiIHk9IjE2IiB3aWR0aD0iNCIgaGVpZ2h0PSI2IiByeD0iMSIvPjwvc3ZnPg%3D%3D" alt="ETL" /> <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" /> <img src="https://img.shields.io/badge/pandas-E70488?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas" /> <img src="https://img.shields.io/badge/NumPy-4DABCF?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" /> <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn" /> <img src="https://img.shields.io/badge/SciPy-0054A6?style=for-the-badge&logo=scipy&logoColor=white" alt="SciPy" /> <img src="https://img.shields.io/badge/statsmodels-16A34A?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjZmZmIiBzdHJva2Utd2lkdGg9IjIiPjxwYXRoIGQ9Ik0zIDN2MThoMTgiLz48cGF0aCBkPSJNNyAxNWw0LTUgMyAzIDUtNiIvPjwvc3ZnPg%3D%3D" alt="statsmodels" /> <img src="https://img.shields.io/badge/Plotly-7A5CFA?style=for-the-badge&logo=plotly&logoColor=white" alt="Plotly" /> <img src="https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest" /> <img src="https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU%2BUG93ZXIgQkk8L3RpdGxlPjxwYXRoIGZpbGw9IiNmZmYiIGQ9Ik0xMCAxMmExIDEgMCAwIDEgMSAxdjExSDRhMSAxIDAgMCAxLTEtMVYxM2ExIDEgMCAwIDEgMS0xaDZabS0yLS41VjdhMSAxIDAgMCAxIDEtMWg2YTEgMSAwIDAgMSAxIDF2MTdoLTQuNVYxM2ExLjUgMS41IDAgMCAwLTEuNS0xLjVIOFptNS02VjFhMSAxIDAgMCAxIDEtMWg2YTEgMSAwIDAgMSAxIDF2MjJhMSAxIDAgMCAxLTEgMWgtMy41VjdBMS41IDEuNSAwIDAgMCAxNSA1LjVoLTJaIi8%2BPC9zdmc%2B" alt="Power BI" /> <img src="https://img.shields.io/badge/DAX-D97706?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU%2BUG93ZXIgQkk8L3RpdGxlPjxwYXRoIGZpbGw9IiNmZmYiIGQ9Ik0xMCAxMmExIDEgMCAwIDEgMSAxdjExSDRhMSAxIDAgMCAxLTEtMVYxM2ExIDEgMCAwIDEgMS0xaDZabS0yLS41VjdhMSAxIDAgMCAxIDEtMWg2YTEgMSAwIDAgMSAxIDF2MTdoLTQuNVYxM2ExLjUgMS41IDAgMCAwLTEuNS0xLjVIOFptNS02VjFhMSAxIDAgMCAxIDEtMWg2YTEgMSAwIDAgMSAxIDF2MjJhMSAxIDAgMCAxLTEgMWgtMy41VjdBMS41IDEuNSAwIDAgMCAxNSA1LjVoLTJaIi8%2BPC9zdmc%2B" alt="DAX" /> <img src="https://img.shields.io/badge/Tableau-E97627?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU%2BVGFibGVhdTwvdGl0bGU%2BPHBhdGggZmlsbD0iI2ZmZiIgZD0iTTExLjY1NC4xNzRWMi4zNzdIOS42ODJ2LjU4aDEuOTcyVjUuMTZoLjY5NlYyLjk1N2gxLjk3di0uNThoLTEuOTdWLjE3NGgtLjM0OHptNi4wMyAyLjI2MmwtLjAwMiAxLjYyM3YxLjYyM2gtMi45NTd2LjkyN2gyLjk1N3YzLjE4OEgxOC43MjVsLjAxMS0xLjU4Mi4wMi0xLjU3NiAxLjQ2NS0uMDIgMS40Ni0uMDF2LS45MjdIMTguNzI4VjIuNDM2aC0uNTIyem0tMTIuNDA3LjA2VjUuNjg2SDIuMjkxdi45MjVINS4yNzdWOS44MDFoLjk4NVY2LjYxaDMuMDEzdi0uOTI1SDYuMjYyVjIuNDk2SDUuNzd6bTYuMDg2IDUuMjd2My41OTNIOC4wNnYxLjE4OGgzLjMwNHYzLjU5NmgxLjI4di0zLjU5NkgxNS45NTN2LTEuMTg4SDEyLjY0M1Y3Ljc2NmgtLjYzN3ptOS43MjEgMS41NXYyLjIyMWgtMi4wMTJ2LjgxMWgyLjAxMnYyLjI2MWguODg3di0yLjI2MUgyNHYtLjgxMWgtMi4wMjlWOS4zMTdoLS40MjJ6bS0xOS4xMTEuMTMxVjExLjYyMUgwdi42MjFIMS45NzN2Mi4xOTRIMi42NHYtMi4xOTRoMnYtLjYySDIuNjA5VjkuNDQ2aC0uMzE4em0xNS43MDkgNC41MTZ2My4yNTRoLTMuMDE2di45MjdoMy4wMTZ2My4yMTdoMS4wNzJ2LTMuMjE2SDIxLjc0di0uOTI4SDE4Ljc1NHYtMy4yNTRoLS41MzN6bS0xMi40NjMuMDA4djMuMjQ2SDIuMjYydi45MjhoMi45NTd2My4xODlINi4zMnYtMy4xODloMi45NTV2LS45MjhINi4zMlYxMy45N2gtLjU1em02LjMxNiA0LjU3OGwuMDAyIDEuMTAzdjEuMUg5LjU2NnYuODEyaDEuOTcxdjIuMjYyaC45MjhsLjAxMi0xLjExOS4wMTctMS4xNDNIMTQuNDYzdi0uODEyaC0yVjE4LjU0OWgtLjQ2NXoiLz48L3N2Zz4%3D" alt="Tableau" /> <img src="https://img.shields.io/badge/Gemini_on_Vertex_AI-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini on Vertex AI" /> <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" /> <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git" /> <img src="https://img.shields.io/badge/Azure_Data_Factory-0078D4?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU%2BTWljcm9zb2Z0IEF6dXJlPC90aXRsZT48cGF0aCBmaWxsPSIjZmZmIiBkPSJNMjIuMzc5IDIzLjM0M2ExLjYyIDEuNjIgMCAwIDAgMS41MzYtMi4xNHYuMDAyTDE3LjM1IDEuNzZBMS42MiAxLjYyIDAgMCAwIDE1LjgxNi42NTdIOC4xODRBMS42MiAxLjYyIDAgMCAwIDYuNjUgMS43NkwuMDg2IDIxLjIwNGExLjYyIDEuNjIgMCAwIDAgMS41MzYgMi4xMzloNC43NDFhMS42MiAxLjYyIDAgMCAwIDEuNTM1LTEuMTAzbC45NzctMi44OTIgNC45NDcgMy42NzVjLjI4LjIwOC42MTguMzIuOTY2LjMybS0zLjA4NC0xMi41MzEgMy42MjQgMTAuNzM5YS41NC41NCAwIDAgMS0uNTEuNzEzdi0uMDAxaC0uMDNhLjU0LjU0IDAgMCAxLS4zMjItLjEwNmwtOS4yODctNi45aDQuODUzbTYuMzEzIDcuMDA2Yy4xMTYtLjMyNi4xMy0uNjk0LjAwNy0xLjA1OEw5Ljc5IDEuNzZhMS43MjIgMS43MjIgMCAwIDAtLjAwNy0uMDJoNi4wMzRhLjU0LjU0IDAgMCAxIC41MTIuMzY2bDYuNTYyIDE5LjQ0NWEuNTQuNTQgMCAwIDEtLjMzOC42ODQiLz48L3N2Zz4%3D" alt="Azure Data Factory" /> <img src="https://img.shields.io/badge/ADLS_Gen2-0EA5E9?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU%2BTWljcm9zb2Z0IEF6dXJlPC90aXRsZT48cGF0aCBmaWxsPSIjZmZmIiBkPSJNMjIuMzc5IDIzLjM0M2ExLjYyIDEuNjIgMCAwIDAgMS41MzYtMi4xNHYuMDAyTDE3LjM1IDEuNzZBMS42MiAxLjYyIDAgMCAwIDE1LjgxNi42NTdIOC4xODRBMS42MiAxLjYyIDAgMCAwIDYuNjUgMS43NkwuMDg2IDIxLjIwNGExLjYyIDEuNjIgMCAwIDAgMS41MzYgMi4xMzloNC43NDFhMS42MiAxLjYyIDAgMCAwIDEuNTM1LTEuMTAzbC45NzctMi44OTIgNC45NDcgMy42NzVjLjI4LjIwOC42MTguMzIuOTY2LjMybS0zLjA4NC0xMi41MzEgMy42MjQgMTAuNzM5YS41NC41NCAwIDAgMS0uNTEuNzEzdi0uMDAxaC0uMDNhLjU0LjU0IDAgMCAxLS4zMjItLjEwNmwtOS4yODctNi45aDQuODUzbTYuMzEzIDcuMDA2Yy4xMTYtLjMyNi4xMy0uNjk0LjAwNy0xLjA1OEw5Ljc5IDEuNzZhMS43MjIgMS43MjIgMCAwIDAtLjAwNy0uMDJoNi4wMzRhLjU0LjU0IDAgMCAxIC41MTIuMzY2bDYuNTYyIDE5LjQ0NWEuNTQuNTQgMCAwIDEtLjMzOC42ODQiLz48L3N2Zz4%3D" alt="ADLS Gen2" /> <img src="https://img.shields.io/badge/Azure_PostgreSQL-336791?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU%2BTWljcm9zb2Z0IEF6dXJlPC90aXRsZT48cGF0aCBmaWxsPSIjZmZmIiBkPSJNMjIuMzc5IDIzLjM0M2ExLjYyIDEuNjIgMCAwIDAgMS41MzYtMi4xNHYuMDAyTDE3LjM1IDEuNzZBMS42MiAxLjYyIDAgMCAwIDE1LjgxNi42NTdIOC4xODRBMS42MiAxLjYyIDAgMCAwIDYuNjUgMS43NkwuMDg2IDIxLjIwNGExLjYyIDEuNjIgMCAwIDAgMS41MzYgMi4xMzloNC43NDFhMS42MiAxLjYyIDAgMCAwIDEuNTM1LTEuMTAzbC45NzctMi44OTIgNC45NDcgMy42NzVjLjI4LjIwOC42MTguMzIuOTY2LjMybS0zLjA4NC0xMi41MzEgMy42MjQgMTAuNzM5YS41NC41NCAwIDAgMS0uNTEuNzEzdi0uMDAxaC0uMDNhLjU0LjU0IDAgMCAxLS4zMjItLjEwNmwtOS4yODctNi45aDQuODUzbTYuMzEzIDcuMDA2Yy4xMTYtLjMyNi4xMy0uNjk0LjAwNy0xLjA1OEw5Ljc5IDEuNzZhMS43MjIgMS43MjIgMCAwIDAtLjAwNy0uMDJoNi4wMzRhLjU0LjU0IDAgMCAxIC41MTIuMzY2bDYuNTYyIDE5LjQ0NWEuNTQuNTQgMCAwIDEtLjMzOC42ODQiLz48L3N2Zz4%3D" alt="Azure PostgreSQL" /> <img src="https://img.shields.io/badge/R-276DC3?style=for-the-badge&logo=r&logoColor=white" alt="R" /> <img src="https://img.shields.io/badge/SPSS-1F70C1?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU%2BSUJNPC90aXRsZT48cGF0aCBmaWxsPSIjZmZmIiBkPSJNMjMuNTQ0IDE1Ljk5M2MuMDM4IDAgLjA2LS4wMTcuMDYtLjA1M3YtLjAzNmMwLS4wMzUtLjAyMi0uMDUyLS4wNi0uMDUyaC0uMDl2LjE0em0tLjA5LjI2MmgtLjEyMXYtLjQ5OGguMjI1Yy4xMTIgMCAuMTY5LjA2Ni4xNjkuMTU3IDAgLjA3OS0uMDM2LjEyOS0uMDkuMTVsLjExMS4xOWgtLjEzM2wtLjA5Mi0uMTdoLS4wN3ptLjQzNC0uMjIydi0uMDYyYzAtLjItLjE1Ny0uMzU3LS4zNjMtLjM1N2EuMzU1LjM1NSAwIDAwLS4zNjMuMzU3di4wNjJjMCAuMi4xNTYuMzU4LjM2My4zNThhLjM1NS4zNTUgMCAwMC4zNjMtLjM1OHptLS44MzgtLjAzYzAtLjI4LjIxMi0uNDkyLjQ3NS0uNDkyLjI2NCAwIC40NzUuMjEzLjQ3NS40OTEgMCAuMjc5LS4yMTEuNDkxLS40NzUuNDkxYS40NzcuNDc3IDAgMDEtLjQ3NS0uNDl6TTE2LjIxIDguMTNsLS4yMTYtLjYyNGgtMy41NnYuNjI0em0uNDEzIDEuMTlsLS4yMTYtLjYyM2gtMy45NzN2LjYyNHptMi42NSA3LjE0N2gzLjEwN3YtLjYyNGgtMy4xMDh6bTAtMS4xOTJoMy4xMDd2LS42MjNoLTMuMTA4em0wLTEuMTloMS44NjR2LS42MjRoLTEuODY1em0wLTEuMTkxaDEuODY0di0uNjI0aC0xLjg2NXptMC0xLjE5MWgxLjg2NHYtLjYyNGgtMy41NTVsLS4xNzUuNTA0LS4xNzUtLjUwNGgtMy41NTV2LjYyNGgxLjg2NXYtLjU3NGwuMi41NzRoMy4zM2wuMi0uNTc0em0xLjg2NC0xLjgxNWgtMy4xNDJsLS4yMTcuNjI0aDMuMzU5em0tNy40NiAzLjAwNmgxLjg2NXYtLjYyNGgtMS44NjV6bTAgMS4xOWgxLjg2NXYtLjYyM2gtMS44NjV6bS0xLjI0MyAxLjE5MWgzLjEwOHYtLjYyM2gtMy4xMDh6bTAgMS4xOTJoMy4xMDh2LS42MjRoLTMuMTA4em02LjM4Ni04Ljk2MWwtLjIxNi42MjRoMy43NzZ2LS42MjR6bS0uNjI5IDEuODE1aDQuMTl2LS42MjRoLTMuOTc0em0tNC41MTQgMS4xOWgzLjM1OWwtLjIxNi0uNjIzaC0zLjE0M3ptMi40ODIgMi4zODNoMi40OTZsLjIxOC0uNjI0aC0yLjkzMnptLjQxNyAxLjE5aDEuNjYybC4yMTgtLjYyM2gtMi4wOTh6bS40MTYgMS4xOTFoLjgzbC4yMTgtLjYyM2gtMS4yNjZ6bS40MTQgMS4xOTJsLjIxNy0uNjI0aC0uNDMyem0tMTIuNDMzLS4wMDZsNC41NzguMDA2Yy42MjIgMCAxLjE4LS4yMzcgMS42MDItLjYyNGgtNi4xOHptNC44Ni0zdi42MjRoMi4wOTJjMC0uMjE2LS4wMy0uNDI1LS4wODMtLjYyNHptLTMuNjE2LjYyNGgxLjg2NXYtLjYyNEg2LjIxN3ptMy42MTctMy41NzNoMi4wMDhjLjA1My0uMTk5LjA4My0uNDA4LjA4My0uNjI0SDkuODM0em0tMy42MTcgMGgxLjg2NXYtLjYyNEg2LjIxN3pNOS41NSA3LjUwN0g0Ljk3M3YuNjI0aDYuMThhMi4zNiAyLjM2IDAgMDAtMS42MDItLjYyNHptMi4wNTYgMS4xOTFINC45NzN2LjYyNGg2Ljg4NGEyLjM4MiAyLjM4MiAwIDAwLS4yNS0uNjI0em0tNS4zOSAyLjM4MnYuNjI0aDQuODdjLjIwNy0uMTc2LjM4Mi0uMzg3LjUxOS0uNjI0em00Ljg3IDEuMTkxaC00Ljg3di42MjRoNS4zODlhMi4zOSAyLjM5IDAgMDAtLjUxOS0uNjI0em0tNi4xMTQgMy4wMDZoNi42MzRjLjExLS4xOTMuMTk2LS40MDIuMjUtLjYyNEg0Ljk3M3pNMCA4LjEzaDQuMzUydi0uNjI0SDB6bTAgMS4xOTFoNC4zNTJ2LS42MjRIMHptMS4yNDMgMS4xOTFoMS44NjV2LS42MjRIMS4yNDN6bTAgMS4xOTFoMS44NjV2LS42MjRIMS4yNDN6bTAgMS4xOWgxLjg2NXYtLjYyM0gxLjI0M3ptMCAxLjE5MmgxLjg2NXYtLjYyNEgxLjI0M3pNMCAxNS4yNzZoNC4zNTJ2LS42MjNIMHptMCAxLjE5Mmg0LjM1MnYtLjYyNEgwWiIvPjwvc3ZnPg%3D%3D" alt="SPSS" /> <img src="https://img.shields.io/badge/Excel-217346?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU%2BTWljcm9zb2Z0IEV4Y2VsPC90aXRsZT48cGF0aCBmaWxsPSIjZmZmIiBkPSJNMjMgMS41cS40MSAwIC43LjMuMy4yOS4zLjd2MTlxMCAuNDEtLjMuNy0uMjkuMy0uNy4zSDdxLS40MSAwLS43LS4zLS4zLS4yOS0uMy0uN1YxOEgxcS0uNDEgMC0uNy0uMy0uMy0uMjktLjMtLjdWN3EwLS40MS4zLS43US41OCA2IDEgNmg1VjIuNXEwLS40MS4zLS43LjI5LS4zLjctLjN6TTYgMTMuMjhsMS40MiAyLjY2aDIuMTRsLTIuMzgtMy44NyAyLjM0LTMuOEg3LjQ2bC0xLjMgMi40LS4wNS4wOC0uMDQuMDktLjY0LTEuMjgtLjY2LTEuMjlIMi41OWwyLjI3IDMuODItMi40OCAzLjg1aDIuMTZ6TTE0LjI1IDIxdi0zSDcuNXYzem0wLTQuNXYtMy43NUgxMnYzLjc1em0wLTUuMjVWNy41SDEydjMuNzV6bTAtNS4yNVYzSDcuNXYzem04LjI1IDE1di0zaC02Ljc1djN6bTAtNC41di0zLjc1aC02Ljc1djMuNzV6bTAtNS4yNVY3LjVoLTYuNzV2My43NXptMC01LjI1VjNoLTYuNzV2M1oiLz48L3N2Zz4%3D" alt="Excel" />
</p>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-certs-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/h-certs-light.svg">
  <img src="assets/h-certs-light.svg" width="100%" alt="Credentials">
</picture>

<p>
<a href="https://learn.microsoft.com/api/credentials/share/en-us/ShaarifAnasMohammed-8760/6E71B0BA325A3404?sharingId=827193EE696E1A7C"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cert-pl300-dark.svg"><img src="assets/cert-pl300-light.svg" width="48.5%" alt="PL-300: Power BI Data Analyst Associate, Microsoft. Click to verify."></picture></a>
<a href="https://academy.claude.com/verify/488f7bd645c39e3a8852c21049a9a716"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cert-ai-fluency-dark.svg"><img src="assets/cert-ai-fluency-light.svg" width="48.5%" alt="AI Fluency: Framework &amp; Foundations, Anthropic. Click to verify."></picture></a>
<br>
<a href="https://cp.certmetrics.com/amazon/en/public/verify/credential/5c083291843e4743a3cd24cbafcbde70"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cert-aws-ccp-dark.svg"><img src="assets/cert-aws-ccp-light.svg" width="48.5%" alt="AWS Certified Cloud Practitioner, Amazon Web Services. Click to verify."></picture></a>
<a href="https://academy.claude.com/verify/18c9b67396e9d874e2dc6e626a04d426"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cert-ai-capabilities-dark.svg"><img src="assets/cert-ai-capabilities-light.svg" width="48.5%" alt="AI Capabilities and Limitations, Anthropic. Click to verify."></picture></a>
<br>
<a href="https://coursera.org/share/3eb25ee9049863b2a301d5427071c2dd"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cert-ibm-da-dark.svg"><img src="assets/cert-ibm-da-light.svg" width="48.5%" alt="Data Analyst Professional Certificate, IBM and Coursera. Click to verify."></picture></a>
<a href="https://academy.claude.com/verify/a3874ed07030a5a5aaeccf637a2ce45b"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cert-mcp-intro-dark.svg"><img src="assets/cert-mcp-intro-light.svg" width="48.5%" alt="Introduction to Model Context Protocol, Anthropic. Click to verify."></picture></a>
<br>
<a href="https://coursera.org/share/0fe9ce2a5ed2255cc73b7e95b32eb7a0"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cert-ibm-ds-dark.svg"><img src="assets/cert-ibm-ds-light.svg" width="48.5%" alt="Data Science Professional Certificate, IBM and Coursera. Click to verify."></picture></a>
<a href="https://academy.claude.com/verify/2ac4196625760b1ea5fd9cf6b08b12e3"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cert-mcp-advanced-dark.svg"><img src="assets/cert-mcp-advanced-light.svg" width="48.5%" alt="Model Context Protocol: Advanced Topics, Anthropic. Click to verify."></picture></a>
</p>

[All my verified badges on Credly](https://www.credly.com/users/shaarif-mohammed)

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/h-experience-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/h-experience-light.svg">
  <img src="assets/h-experience-light.svg" width="100%" alt="Beyond these repositories">
</picture>

From March 2025 to September 2026 I was a Data Analyst at Crescent IT Solutions, working on a Snowflake and Azure procurement-analytics platform for a US retail client. I wrote the SQL on Snowflake, helped shape the fact and dimension models, defined the KPI views, and built Power BI dashboards alongside the BI developers. The client owns that code and data, so none of it lives here. The anonymised case study is on my [portfolio](https://shaarif-mohammed.github.io/work/crescent.html).

<br>

<sub>All projects on this profile use public datasets (Olist and Sample Superstore). Their findings describe those datasets, not any company's real results.</sub>
