# System Architecture

## End-to-End Architecture

```mermaid
flowchart TD
    A["Microsoft Financial Sample<br/>Excel Dataset"]
    B["Python Data Preparation<br/>Pandas and CSV"]

    subgraph Lakehouse["Databricks Lakehouse"]
        C["Bronze Layer<br/>Raw Financial Sales"]
        D["Silver Layer<br/>Cleaned and Enriched Data"]
        E["Gold Layer<br/>Business KPIs and Aggregations"]

        C --> D --> E
    end

    A --> B --> C

    E --> F["Databricks AI/BI Dashboard"]
    D --> G["Genie AI Agent"]
    D --> H["Streamlit Application"]

    G --> I["Benchmark Evaluation<br/>100% - 4/4"]
    H --> J["Databricks Apps<br/>Cloud Deployment"]

    K["Unity Catalog"]
    L["Serverless SQL Warehouse"]
    M["OAuth and Service Principal"]

    K -.-> Lakehouse
    L -.-> F
    L -.-> G
    L -.-> H
    M -.-> J

    classDef bronze fill:#CD7F32,color:#fff
    classDef silver fill:#C0C0C0,color:#222
    classDef gold fill:#FFD700,color:#222

    class C bronze
    class D silver
    class E gold
```

## Technology Stack

| Component | Technology |
|---|---|
| Data preparation | Python, Pandas |
| Data platform | Databricks |
| Storage | Delta Lake |
| Data governance | Unity Catalog |
| Data architecture | Bronze, Silver, Gold |
| Query engine | Databricks SQL Warehouse |
| Business intelligence | Databricks AI/BI |
| Conversational analytics | Databricks Genie |
| Application | Streamlit |
| Visualization | Plotly |
| Authentication | OAuth, Service Principal |
| Deployment | Databricks Apps |
| Version control | Git and GitHub |

## Architecture Notes

The Streamlit application and the Genie agent are
independent analytical interfaces consuming the Silver
financial sales table.

The Genie agent achieved 100% accuracy on an initial
benchmark consisting of four questions. This result
does not establish general accuracy beyond the tested
questions.

The Streamlit application was successfully deployed
using Databricks Apps.
