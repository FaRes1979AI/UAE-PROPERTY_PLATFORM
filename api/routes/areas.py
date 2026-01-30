from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..deps import get_db
from .. import models, schemas
from sqlalchemy import desc

router = APIRouter()

@router.get("/top", response_model=list[schemas.TopAreaResponse])
def get_top_areas(limit: int = 10, db: Session = Depends(get_db)):
    # Fetch top scores joined with area and stats
    scores = db.query(models.OpportunityScore).\
        order_by(desc(models.OpportunityScore.score)).\
        limit(limit).all()
        
    results = []
    for s in scores:
        stats = db.query(models.MarketStats).\
            filter(models.MarketStats.area_id == s.area_id).\
            order_by(desc(models.MarketStats.period_end)).first()
            
        results.append({
            "rank": 0, # Placeholder, can be index + 1
            "area": {
                "id": s.area.id,
                "name": s.area.name,
                "emirate": s.area.emirate
            },
            "score": float(s.score),
            "stats": {
                "area_id": s.area_id,
                "avg_price_aed": float(stats.avg_price_aed) if stats else None,
                "listing_count": stats.listing_count if stats else 0,
                "demand_index": float(stats.demand_index) if stats else 0.0
            }
        })
    return results

@router.get("/{area_id}")
def get_area_details(area_id: int, db: Session = Depends(get_db)):
    area = db.query(models.Area).filter(models.Area.id == area_id).first()
    if not area:
        raise HTTPException(status_code=404, detail="Area not found")
        
    latest_score = db.query(models.OpportunityScore).\
        filter(models.OpportunityScore.area_id == area_id).\
        order_by(desc(models.OpportunityScore.scored_at)).first()
        
    return {
        "area": area,
        "latest_score": latest_score
    }
