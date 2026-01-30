from pydantic import BaseModel
from typing import Optional, List, Any
from datetime import datetime

class AreaBase(BaseModel):
    id: int
    name: str
    emirate: str

class ScoreResponse(BaseModel):
    score: float
    components: dict
    scored_at: datetime
    area: AreaBase

class StatsResponse(BaseModel):
    area_id: int
    avg_price_aed: Optional[float]
    listing_count: int
    demand_index: float

class TopAreaResponse(BaseModel):
    rank: int
    area: AreaBase
    score: float
    stats: StatsResponse
