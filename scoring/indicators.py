from sqlalchemy import text
from sqlalchemy.orm import Session

class IndicatorService:
    def __init__(self, session: Session):
        self.session = session

    def get_area_stats(self, area_id: int):
        """
        Fetch aggregated stats for an area.
        """
        query = text("""
            SELECT 
                COUNT(*) as listing_count,
                AVG(price_aed) as avg_price,
                COUNT(case when (NOW() - fetched_at) < interval '7 days' then 1 end) as new_listings
            FROM property_snapshots s
            JOIN properties p ON s.property_id = p.id
            WHERE p.area_id = :area_id
            AND s.is_active = true
        """)
        
        result = self.session.execute(query, {"area_id": area_id}).fetchone()
        
        return {
            "listing_count": result.listing_count or 0,
            "avg_price": float(result.avg_price or 0),
            "demand_index": (result.new_listings or 0) / 10.0, # Proxy: new listings velocity
            "permits_growth": 0.05 # Mocked for now as per requirements
        }

    def get_all_area_ids(self):
        result = self.session.execute(text("SELECT id FROM areas"))
        return [row[0] for row in result]
