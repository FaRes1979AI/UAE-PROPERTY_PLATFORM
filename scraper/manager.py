import asyncio
import os
from typing import List
from .browser import BrowserEngine
from .utils.logging import logger
from .utils.rate_limit import RateLimiter

# Import sites dynamically or explicitly
# from .sites.bayut import BayutScraper
# from .sites.dubizzle import DubizzleScraper

class ScraperManager:
    def __init__(self):
        self.enabled_sites = os.getenv("SCRAPE_ENABLED_SITES", "bayut,dubizzle").split(",")
        self.browser = BrowserEngine(headless=os.getenv("HEADLESS", "true").lower() == "true")
        self.rate_limiter = RateLimiter(int(os.getenv("SCRAPE_RATE_PER_MIN", "10")))

    async def run(self):
        logger.info(f"Starting Scraper Manager for sites: {self.enabled_sites}")
        await self.browser.start()
        
        try:
            tasks = []
            if "bayut" in self.enabled_sites:
                 from .sites.bayut import BayutScraper
                 tasks.append(BayutScraper().run(self.browser, self.rate_limiter))
            if "dubizzle" in self.enabled_sites:
                 from .sites.dubizzle import DubizzleScraper
                 tasks.append(DubizzleScraper().run(self.browser, self.rate_limiter))
            
            if tasks:
                await asyncio.gather(*tasks)
            else:
                logger.warning("No sites enabled or implemented yet.")

        finally:
            await self.browser.close()

    async def scrape_site(self, site_name: str):
        logger.info(f"Starting scrape for {site_name}")
        # site_scraper = get_scraper(site_name)
        # await site_scraper.run(self.browser, self.rate_limiter)
        pass

if __name__ == "__main__":
    manager = ScraperManager()
    asyncio.run(manager.run())
