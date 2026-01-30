import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from .validators import NormalizedProperty
import logging

logger = logging.getLogger("uae_etl")

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/uae_property_db")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def encrypt_shim(txt):
    return txt # Placeholder

def load_batch(properties: list[NormalizedProperty]):
    if not properties:
        return

    session = SessionLocal()
    try:
        # Upsert Properties
        # Upsert Snapshots
        # For simplicity in this step, we use raw SQL or SQLAlchemy Core
        # Efficient bulk upsert logic
        
        for prop in properties:
            # 1. Ensure Area exists (naive approach: find by name or create)
            # For now, we assume area_id is null or mocked, or we lookup
            area_id = None 
            
            # 2. Upsert Property
            stmt_prop = text("""
                INSERT INTO properties (source, external_id, url, created_at, last_seen_at)
                VALUES (:source, :external_id, :url, NOW(), NOW())
                ON CONFLICT (source, external_id) 
                DO UPDATE SET last_seen_at = NOW(), url = EXCLUDED.url
                RETURNING id;
            """)
            result = session.execute(stmt_prop, {
                "source": prop.source,
                "external_id": prop.external_id,
                "url": prop.url
            })
            prop_db_id = result.scalar()
            
            # 3. Insert Snapshot
            stmt_snap = text("""
                INSERT INTO property_snapshots (property_id, fetched_at, price_aed, size_sqft, bedrooms, bathrooms)
                VALUES (:pid, :fetched, :price, :size, :beds, :baths)
            """)
            session.execute(stmt_snap, {
                "pid": prop_db_id,
                "fetched": prop.fetched_at,
                "price": prop.price,
                "size": prop.size_sqft,
                "beds": prop.bedrooms,
                "baths": prop.bathrooms
            })
            
        session.commit()
        logger.info(f"Loaded {len(properties)} properties to DB")
    except Exception as e:
        session.rollback()
        logger.error(f"Failed to load batch: {e}")
        raise
    finally:
        session.close()
