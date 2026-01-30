# Runbook & Verification Guide

## 1. Deliverables Checklist

### Included Files
- **Scraper**: `scraper/main.py`, `scraper/manager.py`, `scraper/browser.py`, `scraper/sites/bayut.py`, `scraper/sites/dubizzle.py`, `scraper/utils/`
- **ETL**: `etl/pipeline.py`, `etl/extract.py`, `etl/transform.py`, `etl/load.py`, `etl/validators.py`
- **Scoring**: `scoring/model.py`, `scoring/indicators.py`, `scoring/run.py`
- **API**: `api/main.py`, `api/routes/`, `api/models.py`, `api/schemas.py`
- **Frontend**: `frontend/app/page.tsx`, `frontend/components/AreaMap.tsx`
- **Ops**: `docker/`, `ops/cron/`, `ops/dokploy.md`, `docker-compose.yml`

## 2. Runbook

### Option A: Local Development (Docker)
This is the recommended way to run the full stack.

1. **Configure Environment**:
   ```bash
   cp .env.example .env
   # Update variables in .env if needed
   ```

2. **Start Services**:
   ```bash
   docker-compose up -d --build
   ```
   *Note: This builds API, Frontend, and Scraper images.*

3. **Initialize Database**:
   The `postgres` container automatically runs `db/schema.sql` on first boot.
   If needed manually:
   ```bash
   docker exec -i uae_property_db psql -U postgres -d uae_property_db < db/schema.sql
   ```

4. **Run Scraper & Pipeline Manually**:
   ```bash
   # Run Scraper (Bayut/Dubizzle)
   docker-compose run --rm scraper python -m scraper.manager
   
   # Run ETL
   docker-compose run --rm scraper python -m etl.pipeline
   
   # Run Scoring
   docker-compose run --rm scraper python -m scoring.run
   ```

### Option B: Dokploy Deployment
See [ops/dokploy.md](ops/dokploy.md) for detailed steps.
Summary:
1. Create App in Dokploy.
2. Connect Repo.
3. Set Env Vars.
4. Deploy using `docker-compose.prod.yml` (content).

## 3. Acceptance Tests

Verify the system is working with these commands:

### System Status
1. **API Health**:
   ```bash
   curl http://localhost:8000/
   # Expect: {"message": "Welcome to..."}
   ```
   
2. **Frontend Access**:
   Open http://localhost:3000 in browser.
   *Expect: Dashboard loads with map and "UAE Property Intelligence".*

### Data Pipeline Verification
1. **Check Scraper Output**:
   ```bash
   ls -R data/raw
   # Expect: JSON files in bayut/ or dubizzle/ folders.
   ```

2. **Check Database Records**:
   ```bash
   docker exec -it uae_property_db psql -U postgres -d uae_property_db -c "SELECT COUNT(*) FROM properties;"
   # Expect: > 0 count after scraper/ETL run.
   
   docker exec -it uae_property_db psql -U postgres -d uae_property_db -c "SELECT * FROM opportunity_scores LIMIT 5;"
   # Expect: Rows with scores and components_json.
   ```

3. **Check API Data**:
   ```bash
   curl http://localhost:8005/areas/top
   # Expect: JSON array of top ranked areas.
   ```

### Access Points
- **Frontend**: http://localhost:3010
- **API**: http://localhost:8005
- **Database**: localhost:5435
