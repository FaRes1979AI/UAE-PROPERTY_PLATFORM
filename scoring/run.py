import logging
import json
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from .model import ScoringModel
from .indicators import IndicatorService
import os

logger = logging.getLogger("uae_scoring")
logger.setLevel(logging.INFO)

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/uae_property_db")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

def run_scoring_batch():
    session = SessionLocal()
    scorer = ScoringModel()
    indicators = IndicatorService(session)
    
    try:
        area_ids = indicators.get_all_area_ids()
        logger.info(f"Scoring {len(area_ids)} areas...")
        
        for area_id in area_ids:
            stats = indicators.get_area_stats(area_id)
            score_result = scorer.calculate_score(
                stats["listing_count"],
                stats["demand_index"],
                stats["permits_growth"],
                stats["avg_price"]
            )
            
            # Save Score
            stmt = text("""
                INSERT INTO opportunity_scores (area_id, score, components_json, scored_at)
                VALUES (:aid, :score, :comps, NOW())
            """)
            session.execute(stmt, {
                "aid": area_id,
                "score": score_result["score"],
                "comps": json.dumps(score_result["components"])
            })
            
            # Update Market Stats (Materialize them)
            stmt_stats = text("""
                INSERT INTO market_stats (area_id, avg_price_aed, listing_count, demand_index, period_start, period_end)
                VALUES (:aid, :avg, :cnt, :dem, CURRENT_DATE, CURRENT_DATE)
                ON CONFLICT (area_id, period_start, period_end) DO UPDATE
                SET avg_price_aed = EXCLUDED.avg_price_aed, listing_count = EXCLUDED.listing_count
            """)
            session.execute(stmt_stats, {
                "aid": area_id,
                "avg": stats["avg_price"],
                "cnt": stats["listing_count"],
                "dem": stats["demand_index"]
            })
            
        session.commit()
        logger.info("Scoring run completed successfully.")
        
    except Exception as e:
        session.rollback()
        logger.error(f"Scoring run failed: {e}")
    finally:
        session.close()

if __name__ == "__main__":
    run_scoring_batch()
