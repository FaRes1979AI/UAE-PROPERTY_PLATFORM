import asyncio
import random
from bs4 import BeautifulSoup
from ..browser import BrowserEngine
from ..utils.logging import logger
from ..utils.storage import save_raw_data
from ..utils.rate_limit import RateLimiter

BASE_URL = "https://dubai.dubizzle.com"

class DubizzleScraper:
    def __init__(self):
        self.site_name = "dubizzle"
        self.start_url = f"{BASE_URL}/property-for-rent/residential/"

    async def run(self, browser: BrowserEngine, rate_limiter: RateLimiter):
        page = await browser.get_page()
        current_page = 1
        max_pages = 5
        
        try:
            logger.info(f"Navigating to {self.start_url}")
            await page.goto(self.start_url, timeout=60000)
            
            while current_page <= max_pages:
                logger.info(f"Processing page {current_page}")
                
                await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                await asyncio.sleep(random.uniform(2, 4))
                
                content = await page.content()
                soup = BeautifulSoup(content, 'html.parser')
                listings = self.parse_listings(soup)
                
                if listings:
                    save_raw_data(self.site_name, {"page": current_page, "listings": listings})
                    logger.info(f"Saved {len(listings)} listings from page {current_page}")
                
                # Pagination logic
                next_button = page.locator("a[data-testid='pagination_next']") # Example selector
                if await next_button.count() > 0:
                    await rate_limiter.wait("dubizzle.com")
                    await next_button.click()
                    await page.wait_for_load_state("networkidle")
                    current_page += 1
                else:
                    logger.info("No next page found.")
                    break
                    
        except Exception as e:
            logger.error(f"Error scraping Dubizzle: {e}")
        finally:
            await page.close()

    def parse_listings(self, soup: BeautifulSoup) -> list:
        results = []
        # Dubizzle usually uses divs with specific test-ids
        cards = soup.select("div[data-testid='listing-card']")
        
        for card in cards:
            try:
                price = card.select_one("div[data-testid='listing-price']")
                location = card.select_one("div[data-testid='listing-location']")
                
                data = {
                    "external_id": card.get("id"), 
                    "price_raw": price.get_text(strip=True) if price else None,
                    "location": location.get_text(strip=True) if location else None,
                    "raw_html": str(card)[:200]
                }
                results.append(data)
            except Exception:
                continue
                
        return results
