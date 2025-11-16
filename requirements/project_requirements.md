# ai-analytics-summary-engine - TRAE Project Requirements

Detailed spec and acceptance criteria. See /requirements for more.

# AI Analytics Summary Engine — Project Requirements

## Objective
Build an AI-powered analytics summary engine  that connects to enterprise analytics data and automatically generates human-like performance insights using LLMs. It supports natural language queries like “What changed in revenue this week?” and returns concise, actionable summaries.

Recruiter hook: Automated data storytelling through AI summarization.

## Functional Requirements
- Data sources: Connect to structured datasets (`CSV` or `PostgreSQL`), with optional Power BI exports.
- KPI coverage: Generate summaries for sales, revenue, profit, growth, churn, retention, and forecast deltas.
- NL query interface: Accept questions like “What changed in revenue this week?” and return an insight summary with key drivers and confidence.
- API endpoints:
  - `GET /summary` — high-level weekly/monthly summary across KPIs.
  - `GET /summary/{kpi}` — focused summary for a single KPI.
  - `POST /query` — natural language question answering over recent analytics.
  - `GET /kpis` — available KPIs and metadata.
- Prompting: Use LangChain prompt templates and chains for map-reduce summarization and grounding.
- Governance: Deterministic, guardrailed outputs with numeric grounding and source attribution.
- Scheduling: Background job triggers (e.g., daily/weekly), with cache invalidation.
- Observability: Log prompts, responses, and data slices for reproducibility.
- Frontend (optional): Streamlit UI to visualize summaries and query history.

## Technical Stack
- Python 3.11
- FastAPI
- LangChain
- OpenAI API
- PostgreSQL / Pandas
- Power BI (data export integration, optional)
- Streamlit (optional)
- Docker + Docker Compose

## Folder Instructions
- `/src/ai/`: contains GPT prompt templates and summarization logic.
- `/src/api/`: FastAPI routes and controllers.
- `/app/`: Streamlit UI (optional dashboard).
- `/data/`: contains `sales_data.csv` and other synthetic data.
- `/notebooks/`: for EDA and prototyping.

## Architecture
- Ingestion: Load `CSV` or query `PostgreSQL` for recent data slices; optionally import Power BI exports via scheduled jobs.
- KPI aggregation: Compute deltas (WoW, MoM, YoY), top movers, attribution (e.g., by region, product), and anomaly flags.
- Prompting: Construct grounded prompts with numeric context windows; use LangChain chains (map-reduce + refine) to produce concise summaries.
- API: FastAPI routes provide summaries and NL query answers; responses include sources and confidence.
- Persistence: Store raw facts and computed aggregates in `PostgreSQL`; cache latest summaries.
- Observability: Log prompt inputs/outputs and data fingerprints for reproducibility.

## Data Model (Minimal)
- `fact_sales`: `date`, `region`, `product`, `units`, `revenue`, `cost`, `profit`.
- `dim_date`: `date`, `week`, `month`, `year`.
- `agg_kpi_weekly`: `week`, `kpi`, `value`, `delta_wow`, `delta_mom`, `delta_yoy`.

## ETL & Seeding
- Seed `PostgreSQL` with `data/sales_data.csv` (docker-compose startup seeds).
- ETL script computes weekly aggregates and stores in `agg_kpi_weekly`.
- Power BI: export datasets to `CSV` or use REST API to pull snapshots into staging tables.

## API Design
- `GET /summary`
  - Request: `?period=week&date=YYYY-MM-DD`
  - Response: `{ "period": "week", "date": "2025-11-07", "insights": [ ... ], "sources": [ ... ], "confidence": 0.82 }`
- `GET /summary/{kpi}`
  - Request: `?period=week&date=YYYY-MM-DD`
  - Response: `{ "kpi": "revenue", "delta_wow": -0.03, "drivers": [ ... ], "summary": "..." }`
- `POST /query`
  - Body: `{ "question": "What changed in revenue this week?", "date": "2025-11-07" }`
  - Response: `{ "answer": "Revenue fell 3% WoW due to APAC retail.", "evidence": [ ... ], "confidence": 0.79 }`

## Prompting & Chains (LangChain)
- System prompt enforces: concise tone, numeric grounding, attribution, avoid hallucinations.
- Map step: Summarize each slice (region/product) with metrics and deltas.
- Reduce step: Combine slices into coherent narrative; include top drivers and recommended actions.
- Refine step: Add confidence and list data sources.

## Natural Language Query Flow
- Parse intent and entities (e.g., metric, period, segment).
- Retrieve matching aggregates and raw facts.
- Build grounded context and run LLM chain.
- Return answer with evidence spans and confidence score.

## Non-Functional Requirements
- Reliability: Deterministic chains with constrained outputs.
- Performance: Cache aggregates; limit context tokens via selective grounding.
- Security: Use env vars for keys; do not log secrets.
- Compliance: PII-safe; only aggregate metrics.

## Acceptance Criteria
- API returns a weekly summary with at least three grounded insights and top drivers.
- `/query` answers “What changed in revenue this week?” using real aggregates with sources.
- Unit tests cover aggregation logic and prompt chain determinism (snapshot tests).
- Docker Compose starts API + Postgres with seeded data and a working demo.

## Milestones
1. Data ingestion + aggregation (CSV → Postgres → weekly KPIs).
2. Prompt templates + LangChain chain for grounded summaries.
3. FastAPI endpoints: `/summary`, `/summary/{kpi}`, `/query`, `/kpis`.
4. Caching + scheduling (daily/weekly jobs).
5. Optional Streamlit UI and Power BI export integration.

## Deliverables
1. Working FastAPI service returning insights.
2. Unit tests for summary generation.
3. Example prompt chains in LangChain.
4. Demo screenshot for README.

## Notes
- Owner: shamo100
- Python: 3.11
- Docker + Postgres seeding: enabled
- Power BI: integration via exports or REST API snapshots (optional)
