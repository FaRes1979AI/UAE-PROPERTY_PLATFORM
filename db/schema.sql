-- Enable PostGIS extension
CREATE EXTENSION IF NOT EXISTS postgis;

-- Areas Table
CREATE TABLE IF NOT EXISTS areas (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    emirate TEXT NOT NULL,
    geom GEOMETRY (MultiPolygon, 4326),
    centroid GEOMETRY (Point, 4326),
    created_at TIMESTAMP
    WITH
        TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_areas_geom ON areas USING GIST (geom);

CREATE INDEX idx_areas_centroid ON areas USING GIST (centroid);

CREATE INDEX idx_areas_name ON areas (name);

-- Properties Table
CREATE TABLE IF NOT EXISTS properties (
    id SERIAL PRIMARY KEY,
    source TEXT NOT NULL, -- bayut, dubizzle, etc.
    external_id TEXT NOT NULL,
    url TEXT NOT NULL,
    area_id INTEGER REFERENCES areas (id),
    created_at TIMESTAMP
    WITH
        TIME ZONE DEFAULT CURRENT_TIMESTAMP,
        last_seen_at TIMESTAMP
    WITH
        TIME ZONE,
        CONSTRAINT uniq_property_source_id UNIQUE (source, external_id)
);

CREATE INDEX idx_properties_area_id ON properties (area_id);

CREATE INDEX idx_properties_source_ext_id ON properties (source, external_id);

-- Property Snapshots (History)
CREATE TABLE IF NOT EXISTS property_snapshots (
    id SERIAL PRIMARY KEY,
    property_id INTEGER REFERENCES properties (id) ON DELETE CASCADE,
    fetched_at TIMESTAMP
    WITH
        TIME ZONE DEFAULT CURRENT_TIMESTAMP,
        price_aed NUMERIC(15, 2),
        bedrooms INTEGER,
        bathrooms INTEGER,
        size_sqft NUMERIC(10, 2),
        raw_data JSONB, -- Store full raw record if needed for debugging
        is_active BOOLEAN DEFAULT TRUE
);

CREATE INDEX idx_snapshots_property_id ON property_snapshots (property_id);

CREATE INDEX idx_snapshots_fetched_at ON property_snapshots (fetched_at);

-- Market Stats (Aggregated)
CREATE TABLE IF NOT EXISTS market_stats (
    id SERIAL PRIMARY KEY,
    area_id INTEGER REFERENCES areas (id) ON DELETE CASCADE,
    period_start DATE NOT NULL,
    period_end DATE NOT NULL,
    avg_price_aed NUMERIC(15, 2),
    listing_count INTEGER,
    demand_index NUMERIC(10, 2),
    supply_ratio NUMERIC(10, 2),
    calculated_at TIMESTAMP
    WITH
        TIME ZONE DEFAULT CURRENT_TIMESTAMP,
        UNIQUE (
            area_id,
            period_start,
            period_end
        )
);

-- Opportunity Scores
CREATE TABLE IF NOT EXISTS opportunity_scores (
    id SERIAL PRIMARY KEY,
    area_id INTEGER REFERENCES areas (id) ON DELETE CASCADE,
    scored_at TIMESTAMP
    WITH
        TIME ZONE DEFAULT CURRENT_TIMESTAMP,
        score NUMERIC(5, 2), -- 0 to 100 or similar
        components_json JSONB -- breakdown: { "yield": 0.3, "demand": 0.4 ... }
);

CREATE INDEX idx_scores_area_id ON opportunity_scores (area_id);

CREATE INDEX idx_scores_scored_at ON opportunity_scores (scored_at);