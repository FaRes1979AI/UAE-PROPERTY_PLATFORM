from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..deps import get_db
from .. import models

router = APIRouter()

@router.get("/market")
def get_market_overview(db: Session = Depends(get_db)):
    # Aggregated stats across all areas
    total_listings = db.query(models.Property).count()
    total_areas = db.query(models.Area).count()
    
    return {
        "total_listings": total_listings,
        "total_areas": total_areas,
        "status": "active"
    }
