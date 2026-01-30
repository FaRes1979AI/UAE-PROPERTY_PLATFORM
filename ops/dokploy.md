# Dokploy Deployment Guide

1. **Prerequisites**:
   - VPS with Dokploy installed.
   - Domain pointing to VPS IP.

2. **Project Setup**:
   - Create a new "Application" in Dokploy.
   - Connect GitHub repository.
   - Select Branch: `main`.
   - Build Type: `Docker Compose`.

3. **Configuration**:
   - **Environment Variables**:
     Copy contents of `.env.example` into the Environment Variables tab in Dokploy.
     Update `POSTGRES_PASSWORD`, `SECRET_KEY`, `MAPBOX_TOKEN`.

   - **Docker Compose**:
     Dokploy usually detects `docker-compose.yml`. Use `docker-compose.prod.yml` content if possible, or merge them.
     Ensure ports 8000 (API) and 3000 (Frontend) are exposed or proxied.
     
4. **Volumes**:
   - Ensure `postgres_data` and `raw_data` are persisted.

5. **Deploy**:
   - Click "Deploy".
   - View logs to ensure services start.

6. **Post-Deploy**:
   - Run migrations/seed:
     `docker exec -it <container_id> psql -U postgres -d uae_property_db -f /docker-entrypoint-initdb.d/schema.sql` (if not auto-init)
