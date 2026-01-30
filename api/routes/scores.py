from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..deps import get_db
from .. import models
from sqlalchemy import desc

router = APIRouter()

@router.get("/latest")
def get_latest_scores(limit: int = 50, db: Session = Depends(get_db)):
    scores = db.query(models.OpportunityScore).\
        order_by(desc(models.OpportunityScore.scored_at)).\
        limit(limit).all()
    return scores
