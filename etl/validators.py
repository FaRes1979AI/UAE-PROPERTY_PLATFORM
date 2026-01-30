from datetime import datetime
from typing import Optional, Any
from pydantic import BaseModel, Field, validator

class RawListing(BaseModel):
    source: str
    external_id: str
    url: Optional[str] = None
    price_raw: Optional[str] = None
    location: Optional[str] = None
    raw_html: Optional[str] = None
    page: Optional[int] = None
    fetched_at: Optional[datetime] = None

class NormalizedProperty(BaseModel):
    source: str
    external_id: str
    url: str
    price: Optional[float] = None
    location_name: Optional[str] = None
    bedrooms: Optional[int] = None
    bathrooms: Optional[int] = None
    size_sqft: Optional[float] = None
    fetched_at: datetime
    
    @validator("url")
    def validate_url(cls, v):
        if not v or not v.startswith("http"):
             raise ValueError("Invalid URL")
        return v
