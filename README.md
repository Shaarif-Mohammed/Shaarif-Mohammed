<div align="center">

<img src="assets/banner.svg" width="100%" alt="Mohammed Shaarif · Data Analyst · Messy sources in. Trustworthy numbers out." />

<br />

<a href="mailto:mo.shaarif01@gmail.com"><img src="https://img.shields.io/badge/Email-mo.shaarif01%40gmail.com-172540?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
<!-- Uncomment once live:
<a href="https://shaarif-mohammed.github.io"><img src="https://img.shields.io/badge/Portfolio-shaarif--mohammed.github.io-172540?style=for-the-badge&logo=githubpages&logoColor=white" alt="Portfolio" /></a>
<a href="https://www.linkedin.com/in/mohammed-shaarif"><img src="https://img.shields.io/badge/LinkedIn-mohammed--shaarif-172540?style=for-the-badge&logoColor=white" alt="LinkedIn" /></a>
-->

</div>

<br />

## About my work

Most of the effort in analytics goes into the parts a dashboard never shows: settling the grain of every table, reconciling sources that disagree and testing a figure before anyone reads it. That's the part I enjoy most. When it's done well, the number at the end is one a non-technical team can act on without second-guessing it.

The three projects below are public proof of that way of working, each built end to end. They connect: QueryLens leads because it runs on the warehouse from the second project, and the third is a focused Power BI investigation.

<br />

## Featured projects

### QueryLens
**Ask a database a business question in plain English and get an answer you can check.**

**Why it exists.** Most business questions are simple to ask but slow to answer, because someone has to write the SQL first. LLMs can write that SQL in seconds, but they also state wrong numbers with full confidence, and a wrong revenue figure is worse than no answer at all.

**What it does.** You type a question such as *"Which product categories bring in the most revenue?"* QueryLens shows the SQL it ran, the result, a chart and a short explanation in plain English. It understands the warehouse's tables and 33 defined business metrics, keeps one follow-up question in context, and says so plainly when the data can't answer the question.

**How it stays honest.** The model drafts the SQL, but code has the final say. Each query has to pass an allow-list check, then runs on a read-only connection with a time limit. Every number in the explanation is checked against the actual result, and if one doesn't match, the explanation is rewritten once.

- **Tested:** 309 automated tests (290 offline, 19 against live services) · 57 issues from live testing fixed · 31 of 31 correct on a question set whose answers were verified directly in SQL
- **Built with:** Python 3.11 · PostgreSQL (Neon) · Gemini on Vertex AI · Streamlit · sqlparse · Plotly · pytest
- **Explore:** [Repository](https://github.com/Shaarif-Mohammed/QueryLens) · [Live demo](https://querylens-ai-copilot.streamlit.app) · [Try: do late deliveries get worse reviews?](https://querylens-ai-copilot.streamlit.app/?q=Do+late+deliveries+get+worse+reviews+than+on-time+ones%3F) *(they do: 2.57 stars against 4.29)*

<details>
<summary><b>See how a question becomes an answer</b></summary>
<br />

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

<br />

### Marketplace Analytics Platform
**A full BI platform on a real Brazilian marketplace's public data, from raw CSVs to live dashboards.**

**Why it exists.** Olist connects thousands of small sellers to customers across Brazil, and it published ~100K anonymised orders from 2016–2018 as 9 linked tables. The data can answer the questions any marketplace cares about: which customers are worth keeping, which sellers are slipping, what drives bad reviews, and why so few buyers come back. First, though, it has to be modelled properly.

**What it does.** It loads the raw files into a PostgreSQL warehouse, models them as a star schema, and puts the standard analyses (RFM segments, customer lifetime value, cohort retention, seller scorecards) into reusable SQL views. Python adds statistical tests and machine learning, and a Tableau workbook presents the results.

**What it shows.** Only 3% of customers ever ordered a second time, and the rate barely changed from one cohort to the next. Delivery speed was the strongest driver of review scores by a wide margin, carrying 81% of the Random Forest's feature importance.

- **Under the hood:** multi-fact star schema with the grain stated per table · idempotent two-layer ETL bulk-loaded with `COPY` · 12 data-quality findings written up · 13 SQL views and 4 materialised tables · K-means and Random Forest with `scikit-learn`
- **Built with:** PostgreSQL · SQL · Python (pandas, scipy, statsmodels, scikit-learn) · Tableau
- **Explore:** [Repository](https://github.com/Shaarif-Mohammed/Marketplace-Analytics-Platform) · [Live dashboard on Tableau Public](https://public.tableau.com/views/MarketplaceAnalyticsPlatform/ExecutiveOverview?:language=en-US&:display_count=n&:origin=viz_share_link)

<br />

### Retail Profit Leakage Analysis
**Finding out where a retailer selling well is still quietly losing money.**

**Why it exists.** The Sample Superstore dataset describes a retailer with ~$2.33M in sales and ~$292K in profit, which looks healthy. Underneath, a large share of order lines lose money. The project asks where those losses come from, and whether the cause is pricing, product range or region.

**What it does.** A PostgreSQL star schema cleans and models 10K+ order lines. A 6-page Power BI report then takes a manager from the overall picture down to a single product: profit leakage, discount effectiveness, regional performance and trends over time, with drill-through at each step.

**What it shows.** Gross losses come to $157K, and discounting is the clearest cause. Sales discounted above 30% bring in about 11% of revenue but account for roughly 82% of the losses. Four sub-categories (Binders, Tables, Machines and Bookcases) make up ~72% of them, and losses grew from $32.2K to $54.2K over the years in the data.

- **Under the hood:** one sales fact and five dimensions, built in 7 ordered SQL scripts · DAX measures for profit and margin, plus time intelligence (YTD, prior year, YoY) · synced slicers, custom tooltips and button navigation
- **Built with:** PostgreSQL · SQL · Power BI · DAX
- **Explore:** [Repository and report screenshots](https://github.com/Shaarif-Mohammed/Retail-Profit-Leakage-Analysis)

<br />

## Toolkit

**Data & SQL**<br />
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-172540?style=flat-square&logo=postgresql&logoColor=white) ![SQL](https://img.shields.io/badge/SQL-172540?style=flat-square) ![Star schema](https://img.shields.io/badge/Dimensional_modelling-172540?style=flat-square) ![ETL](https://img.shields.io/badge/ETL-172540?style=flat-square)

**Python**<br />
![Python](https://img.shields.io/badge/Python-172540?style=flat-square&logo=python&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-172540?style=flat-square&logo=pandas&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-172540?style=flat-square&logo=scikitlearn&logoColor=white) ![statsmodels](https://img.shields.io/badge/statsmodels-172540?style=flat-square) ![Plotly](https://img.shields.io/badge/Plotly-172540?style=flat-square&logo=plotly&logoColor=white) ![pytest](https://img.shields.io/badge/pytest-172540?style=flat-square&logo=pytest&logoColor=white)

**BI**<br />
![Power BI](https://img.shields.io/badge/Power_BI-172540?style=flat-square) ![DAX](https://img.shields.io/badge/DAX-172540?style=flat-square) ![Tableau](https://img.shields.io/badge/Tableau-172540?style=flat-square)

**AI & apps**<br />
![Gemini](https://img.shields.io/badge/Gemini_on_Vertex_AI-172540?style=flat-square&logo=googlecloud&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-172540?style=flat-square&logo=streamlit&logoColor=white) ![Git](https://img.shields.io/badge/Git-172540?style=flat-square&logo=git&logoColor=white)

**At work & in research**<br />
![Azure](https://img.shields.io/badge/Azure_Data_Factory_·_ADLS_Gen2_·_Azure_PostgreSQL-172540?style=flat-square) ![R](https://img.shields.io/badge/R-172540?style=flat-square&logo=r&logoColor=white) ![SPSS](https://img.shields.io/badge/SPSS-172540?style=flat-square) ![Excel](https://img.shields.io/badge/Excel-172540?style=flat-square)

**Certified**<br />
![PL-300](https://img.shields.io/badge/Microsoft_Certified-PL--300_Power_BI_Data_Analyst-38bdf8?style=flat-square&labelColor=172540)

<br />

## Beyond these repositories

From March 2025 to October 2026 I was a Data Analyst at Crescent IT Solutions, working on an Azure procurement-analytics platform for a US retail client. I wrote the SQL on Azure PostgreSQL, helped shape the fact and dimension models, defined the KPI views, and built Power BI dashboards alongside the BI developers. The client owns that code and data, so none of it lives here. <!-- Once the portfolio is live, append: "The anonymised case study is on my [portfolio](https://shaarif-mohammed.github.io)." -->

<br />

<p align="center"><sub>All projects on this profile use public datasets (Olist and Sample Superstore). Their findings describe those datasets, not any company's real results.</sub></p>
