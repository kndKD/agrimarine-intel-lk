# AgriMarine Intel LK

Open-source **Sri Lanka Agri-Marine, Food Security & Disaster Supply Chain Intelligence** platform.

## Mission
Provide reliable, data-driven food price forecasting, weather/marine risk alerts, disaster-aware routing, and citizen location-safety intelligence for Sri Lanka using open-source datasets (WFP, NASA, OpenStreetMap, DMC).

## Architecture (Planned Production Stack)
- **Edge & Security:** Nginx Reverse Proxy (Rate Limiting, SSL, Network Isolation)
- **Frontend:** Next.js (App Router, Standalone Docker, Trilingual SI/TA/EN)
- **Backend & Pipelines:** Python, FastAPI, Automated ETL Workers
- **Data & Cache:** PostgreSQL (`PostGIS` + `TimescaleDB`), Redis
- **DevSecOps:** Docker Compose, GitHub Actions, Trivy, Prometheus & Grafana

## Repository Structure
- `apps/web` — Next.js frontend application
- `apps/api` — FastAPI REST API & forecasting services
- `pipelines` — Automated open-source data ingestion pipelines
- `ml` — Forecasting notebooks and model training workflows
- `infra` — Docker, Nginx, Monitoring, and Terraform configs
- `docs` — Architecture Decision Records (ADRs) & research documentation

## Quick Start (Local Data Layer)