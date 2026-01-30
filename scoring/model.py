from decimal import Decimal

class ScoringModel:
    def __init__(self):
        # Weights
        self.w_count = 0.25
        self.w_demand = 0.30
        self.w_permits = 0.20
        self.w_yield = 0.25 # (1M / avg_price) proxy

    def calculate_score(self, listing_count: int, demand_index: float, permits_growth: float, avg_price: float) -> dict:
        """
        Calculate score 0-100.
        Inputs should be raw values; normalization happens here.
        """
        # 1. Normalize Listing Count (log scale or capped)
        # Cap at 500 listings for max score component
        norm_count = min(listing_count, 500) / 500.0 * 100.0
        
        # 2. Normalize Demand Index (assuming 0-10 range usually, scale to 100)
        norm_demand = min(demand_index * 10, 100.0)
        
        # 3. Permits Growth (percentage, e.g., 0.05 = 5%)
        # Cap at 20% growth
        norm_permits = min(permits_growth * 500, 100.0) 
        
        # 4. Yield / Price Value
        # Lower price = score higher? (1M / price)
        # If price is 1M, component is 1. If 2M, 0.5.
        if avg_price > 0:
            yield_proxy = (1_000_000.0 / float(avg_price))
            norm_yield = min(yield_proxy * 50, 100.0) # Scale factor
        else:
            norm_yield = 0.0
            
        final_score = (
            (norm_count * self.w_count) +
            (norm_demand * self.w_demand) +
            (norm_permits * self.w_permits) +
            (norm_yield * self.w_yield)
        )
        
        return {
            "score": round(final_score, 2),
            "components": {
                "count_score": round(norm_count, 2),
                "demand_score": round(norm_demand, 2),
                "permits_score": round(norm_permits, 2),
                "yield_score": round(norm_yield, 2)
            }
        }
