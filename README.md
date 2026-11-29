# FindUrWay V2

Career intelligence platform that combines job-market data, CV parsing and role-aware matching.

## Architecture

```mermaid
flowchart LR
  A[Adzuna] --> C[Airflow DAG]
  B[France Travail] --> C
  C --> D[(PostgreSQL)]
  D --> E[Backend API]
  F[CV] --> E
  E --> G[Matching and scoring]
  G --> H[Web interface]
```

The ingestion pipeline runs on a daily schedule. The backend uses job data to support skill-demand analysis, semantic matching and weighted role-specific scoring.

## Development results

The [development report](PROGRESS.md) records 516 job listings across six categories, 40 tracked skills and 27 passing pytest tests. These figures describe the recorded development snapshot, not current live results.

## Code layout

| Directory | Responsibility |
|---|---|
| `airflow/` | Scheduled job ingestion |
| `backend/` | API, data access and matching |
| `frontend/` | Vite web interface |

## Local environment

Configure PostgreSQL, job-provider API credentials and the backend environment before starting the API and frontend. Install dependencies using their project manifests. Configure the Airflow scheduler and trigger the `findurway_job_ingestion` DAG to populate the database.

See the development report for the original WSL setup. Use authenticated database connections; its permissive local authentication settings are not suitable for deployment.

Run the backend pytest suite against a dedicated test environment. Current test status has not been revalidated.
