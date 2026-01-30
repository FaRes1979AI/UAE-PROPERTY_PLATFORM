# Health Checks

## API Health
Endpoint: `GET /health` (or `/` as implemented in main.py, usually standard practice is /health)
Check:
```bash
curl http://localhost:8000/
```
Response: `{"message": "Welcome to UAE Property Intelligence API"}`
(Add explicit /health route if needed, currently main.py has root)

## Database Health
Check connection:
```bash
docker exec -it uae_property_db pg_isready -U postgres
```

## Scraper Health
Check logs for successful runs:
```bash
docker-compose logs --tail=100 scraper
```
Look for "Saved raw data" messages.

## Frontend Health
Check if accessible:
```bash
curl http://localhost:3000
```
Should return HTML content.
