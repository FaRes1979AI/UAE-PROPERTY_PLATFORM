#!/bin/bash

# Navigate to project root
cd /path/to/uae-property-platform

# 1. Run Scraper
echo "$(date): Starting Scraper..."
docker-compose run --rm scraper python -m scraper.manager

# 2. Run ETL
echo "$(date): Starting ETL..."
docker-compose run --rm scraper python -m etl.pipeline

# 3. Run Scoring
echo "$(date): Starting Scoring..."
docker-compose run --rm scraper python -m scoring.run

echo "$(date): Cron job pipeline finished."
