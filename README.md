# Databricks AI Profitability Analytics

An end-to-end financial analytics and conversational AI solution built on the Databricks Lakehouse Platform, combining data engineering, business intelligence, generative AI, and cloud application deployment.

## Project Objectives

- Implement a Bronze, Silver, and Gold Medallion Architecture.
- Develop reproducible financial data pipelines.
- Analyze revenue, costs, profit, and business performance.
- Build interactive financial dashboards.
- Enable natural-language financial analysis using Databricks Genie.
- Integrate conversational AI into a Streamlit application.
- Deploy the application using Databricks Apps.
- Implement secure authentication and data governance.

## Technology Stack

| Technology | Purpose |
|---|---|
| Databricks | Lakehouse platform |
| Delta Lake | Data storage and processing |
| Unity Catalog | Data governance and access control |
| SQL | Data transformation and analytics |
| Python | Application development |
| Pandas | Financial data analysis |
| Databricks AI/BI | Business intelligence |
| Databricks Genie | Conversational analytics |
| Databricks SDK | API integration |
| Streamlit | Interactive web application |
| Plotly | Financial visualization |
| OAuth 2.0 | Secure authentication |
| Git and GitHub | Version control |

## System Architecture

```mermaid
flowchart TD
    A[Microsoft Financial Sample] --> B[Data Ingestion]
    B --> C[Bronze Layer]
    C --> D[Silver Layer]
    D --> E[Gold Layer]
    E --> F[Databricks AI/BI Dashboard]
    D --> H[SQL Warehouse]
    H --> G[Databricks Genie Agent]
    H --> I[Streamlit Financial Dashboard]
    G --> J[Conversational AI Interface]
    I --> K[Databricks Apps]
    J --> K
    L[Unity Catalog] -. Governance .-> C
    L -. Governance .-> D
    L -. Governance .-> E
```

## Dataset

The project uses the Microsoft Financial Sample dataset,
containing 700 financial records covering September 2013
to December 2014.

The dataset includes products, countries, customer segments,
sales, discounts, costs, profit, units sold, and transaction dates.

## Key Financial Results

| Metric | Value |
|---|---:|
| Financial records | 700 |
| Total revenue | $118,726,350.27 |
| Total profit | $16,893,702.25 |
| Overall profit margin | 14.23% |
| Units sold | 1,125,806 |
| Most profitable product | Paseo |
| Most profitable country | France |
| Negative-profit records | 58 |

Overall profit margin is calculated using aggregated profit
divided by aggregated net sales.

## Application Features

### Financial Dashboard

- Executive financial KPIs
- Interactive business filters
- Monthly revenue and profit trends
- Product and country profitability
- Customer segmentation
- Discount impact analysis
- Financial data exploration
- CSV export

### Conversational AI Assistant

The application integrates Databricks Genie through the
Databricks Python SDK.

The conversational interface is designed to support:

- Natural-language financial questions
- Multi-turn conversations
- SQL generation
- Financial query results
- SQL transparency
- Conversation reset

## AI Evaluation

The standalone Databricks Genie Agent successfully completed
four out of four initial benchmark questions.

This benchmark evaluates a limited set of financial questions
and does not establish general model accuracy.

## Live Application

[Open Profitability Intelligence](https://profitability-intelligence-app-7474659184271032.aws.databricksapps.com/)

The application is hosted on Databricks Apps.
Access may require authentication and workspace permissions.

## Screenshots

### Executive Financial Overview

![Executive Overview](docs/screenshots/01_executive_overview.png)

### Databricks Genie Agent

![Genie Agent](docs/screenshots/02_genie_agent.png)

### Genie Benchmark Evaluation

![Genie Benchmark](docs/screenshots/03_genie_benchmark.png)

### Integrated Conversational AI Assistant

![Conversational AI Assistant](docs/screenshots/04_databricks_genie.png)

## Security and Governance

- Unity Catalog access control
- Application service principal
- OAuth authentication
- SQL Warehouse permissions
- Genie resource permissions
- Environment-based configuration

## Project Status

- Financial data pipeline implemented
- Financial dashboard deployed
- Standalone Genie Agent configured and benchmarked
- Conversational interface implemented and deployed
- Integrated Genie API runtime validation in progress

## Author

**Motognon Wastalas d'Assise Dogbalou**

PhD Researcher in Applied Data Science and AI  
University of Trieste, Italy

AI Engineering | Data Engineering | Applied Mathematics |
Machine Learning | Software Engineering

- [Professional Portfolio](https://portfolio-motognon.mathcyx.com/)
- [MATHCYX](https://mathcyx.com/)

## License

MIT License.

## Application Lifecycle and Restart Instructions

The Profitability Intelligence App is deployed using Databricks Free Edition.

Due to Free Edition compute limitations, the application may automatically stop after 24 hours of continuous runtime or become temporarily unavailable when compute quotas are exhausted.

### Restart the application

If the application displays "App Not Available", restart it using the Databricks CLI:

```bash
databricks apps start profitability-intelligence-app \
  --profile profitability
```

### Check application status

```bash
databricks apps get profitability-intelligence-app \
  --profile profitability
```

Wait until the compute status is `ACTIVE` and the application status is `RUNNING`.

### Stop the application manually

```bash
databricks apps stop profitability-intelligence-app \
  --profile profitability
```

### Access the application

[Launch Profitability Intelligence App](https://profitability-intelligence-app-7474659184271032.aws.databricksapps.com/)

### Important notes

- Restarting the application does not require redeploying the source code.
- Existing datasets, tables, dashboards, and Genie configurations are preserved.
- The application URL remains unchanged.
- Availability depends on Databricks compute quotas and workspace permissions.
- The `profitability` CLI profile must be configured and authenticated.
- Screenshots and source code remain available on GitHub when the live application is unavailable.

