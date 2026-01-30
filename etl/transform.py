import re
from datetime import datetime
from typing import Optional
from .validators import RawListing, NormalizedProperty
import logging

logger = logging.getLogger("uae_etl")

def parse_price(price_raw: Optional[str]) -> Optional[float]:
    if not price_raw:
        return None
    # Remove AED, commas, whitespace
    cleaned = re.sub(r"[^\d.]", "", price_raw)
    try:
        return float(cleaned)
    except ValueError:
        return None

def transform_listing(raw: dict) -> Optional[NormalizedProperty]:
    try:
        # Pre-validate with RawListing
        # raw_obj = RawListing(**raw) # Optional strict check
        
        price = parse_price(raw.get("price_raw"))
        if not price:
            return None # Drop listings without valid price
            
        return NormalizedProperty(
            source=raw.get("source"),
            external_id=str(raw.get("external_id")),
            url=raw.get("url") or "",
            price=price,
            location_name=raw.get("location"),
            fetched_at=raw.get("fetched_at") or datetime.utcnow()
        )
    except Exception as e:
        logger.warning(f"Transform failed for {raw.get('external_id')}: {e}")
        return None
