## Hi, I'm Mohammed Shaarif

**Data analyst in Hyderabad.** I like the unglamorous part of analytics: getting the grain right, reconciling sources that disagree and testing a number before it reaches a dashboard. Then I make the result simple enough for someone outside the data team to use.

📍 Hyderabad, India · 🟢 Open to Data Analyst / BI Analyst / BI Developer roles · available to join now
✉️ [mo.shaarif01@gmail.com](mailto:mo.shaarif01@gmail.com) · 📊 [Tableau Public](https://public.tableau.com/views/MarketplaceAnalyticsPlatform/ExecutiveOverview?:language=en-US&:display_count=n&:origin=viz_share_link)
<!-- Uncomment once live:
 · 🌐 [Portfolio](https://shaarif-mohammed.github.io) · 💼 [LinkedIn](https://www.linkedin.com/in/mohammed-shaarif)
-->

---

### 🔍 [QueryLens](https://github.com/Shaarif-Mohammed/QueryLens): ask the warehouse a question in plain English

An analytics copilot over the Olist e-commerce warehouse. The LLM writes the SQL, but it never gets the final word: every query and every number it quotes is checked in code first.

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

- **Semantic layer:** 33 business metric definitions plus a list of questions the data *can't* answer, so it says no instead of guessing
- **Tested like software:** 309 pytest tests (290 offline, 19 against live services) · 57 issues from live testing found and fixed
- **Evaluated against the warehouse:** 31 / 31 on a question set whose answers were verified directly in SQL
- `Python 3.11` `PostgreSQL (Neon)` `Gemini on Vertex AI` `Streamlit` `sqlparse` `Plotly` `pytest`

**Try it live:** [open the demo](https://querylens-ai-copilot.streamlit.app) · or jump straight to a question → [Do late deliveries get worse reviews?](https://querylens-ai-copilot.streamlit.app/?q=Do+late+deliveries+get+worse+reviews+than+on-time+ones%3F) · [Which categories bring in the most revenue?](https://querylens-ai-copilot.streamlit.app/?q=Which+product+categories+bring+in+the+most+revenue%3F) · [Which products get returned most often?](https://querylens-ai-copilot.streamlit.app/?q=Which+products+get+returned+most+often%3F)
---

### 🏗️ [Marketplace Analytics Platform](https://github.com/Shaarif-Mohammed/Marketplace-Analytics-Platform): the warehouse QueryLens runs on

~100K orders across 9 raw CSVs, rebuilt as a warehouse you can reload from scratch and get the same answer.

- **Modelling:** multi-fact star schema with the grain stated per table: `fact_order_items` at line level; `fact_payments` and `fact_reviews` at order level. Geolocation collapsed from ~1M raw rows to one row per zip prefix
- **Pipeline:** staging → warehouse in two layers, idempotent, bulk-loaded with `COPY`; 12 data-quality findings written up in the repo
- **SQL layer:** 13 analytical views (RFM, CLV, cohort retention, seller scorecards, Pareto…) and 4 materialised tables that feed the models
- **Python:** hypothesis tests and regression (`scipy`, `statsmodels`), K-means and Random Forest (`scikit-learn`). A Random Forest on review scores gave delivery speed 81% of the feature importance
- **Tableau:** 5 dashboards + 1 drill-through, 41 worksheets, parameter-driven map → [live on Tableau Public](https://public.tableau.com/views/MarketplaceAnalyticsPlatform/ExecutiveOverview?:language=en-US&:display_count=n&:origin=viz_share_link)

---

### 💸 [Retail Profit Leakage Analysis](https://github.com/Shaarif-Mohammed/Retail-Profit-Leakage-Analysis): where a ~$2.33M retailer loses money

A SQL + Power BI build on 10K+ order lines, aimed at one question: which sales cost more than they earn?

- **SQL:** PostgreSQL star schema (one sales fact, five dimensions) built in 7 ordered scripts
- **DAX:** time-intelligence measures (YTD, prior year, YoY) on top of the core profit and margin measures
- **Report:** 6 pages with drill-through to product level, synced slicers, custom tooltips and button navigation
- **What it surfaced:** $157K in gross losses. Sales discounted above 30% make up about 11% of sales but roughly 82% of the losses. Four sub-categories account for ~72%

---

### 🧰 Stack

**Used in the repos above**

![SQL](https://img.shields.io/badge/SQL-336791?style=flat-square)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![statsmodels](https://img.shields.io/badge/statsmodels-4B8BBE?style=flat-square)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=flat-square&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-F2C811?style=flat-square)
![Tableau](https://img.shields.io/badge/Tableau-E97627?style=flat-square)
![Gemini](https://img.shields.io/badge/Gemini_on_Vertex_AI-4285F4?style=flat-square&logo=googlecloud&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)

**Used at work and in research (no public code)**

![Azure](https://img.shields.io/badge/Azure_Data_Factory_·_ADLS_Gen2_·_Azure_PostgreSQL-0078D4?style=flat-square)
![R](https://img.shields.io/badge/R-276DC3?style=flat-square&logo=r&logoColor=white)
![SPSS](https://img.shields.io/badge/SPSS-052FAD?style=flat-square)
![Excel](https://img.shields.io/badge/Excel-217346?style=flat-square)

**Certified:** ![PL-300](https://img.shields.io/badge/Microsoft_Certified-PL--300_Power_BI_Data_Analyst-0078D4?style=flat-square)

---

### 💼 The work you can't see here

**Data Analyst, Crescent IT Solutions (Mar 2025 – Oct 2026).** I worked on an Azure procurement-analytics platform for a US retail client: SQL on Azure PostgreSQL, fact and dimension modelling, KPI views and Power BI. The code and data belong to the client, so none of it is on GitHub. <!-- Once the portfolio is live, add: "The anonymised case study is on my [portfolio](https://shaarif-mohammed.github.io)." -->

---

<sub>Every repo here is built on public datasets (Olist, Sample Superstore). The findings describe those datasets, not a real company's results.</sub>

<!--
**Shaarif-Mohammed/Shaarif-Mohammed** is a ✨ _special_ ✨ repository because its `README.md` (this file) appears on your GitHub profile.

Here are some ideas to get you started:

- 🔭 I’m currently working on ...
- 🌱 I’m currently learning ...
- 👯 I’m looking to collaborate on ...
- 🤔 I’m looking for help with ...
- 💬 Ask me about ...
- 📫 How to reach me: ...
- 😄 Pronouns: ...
- ⚡ Fun fact: ...
-->
