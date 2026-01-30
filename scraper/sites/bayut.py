import asyncio
import random
from bs4 import BeautifulSoup
from ..browser import BrowserEngine
from ..utils.logging import logger
from ..utils.storage import save_raw_data
from ..utils.rate_limit import RateLimiter

BASE_URL = "https://www.bayut.com"

class BayutScraper:
    def __init__(self):
        self.site_name = "bayut"
        self.start_url = f"{BASE_URL}/to-rent/property/dubai/"

    async def run(self, browser: BrowserEngine, rate_limiter: RateLimiter):
        page = await browser.get_page()
        current_page = 1
        max_pages = 5 # Configurable
        
        try:
            logger.info(f"Navigating to {self.start_url}")
            await page.goto(self.start_url, timeout=60000)
            
            while current_page <= max_pages:
                logger.info(f"Processing page {current_page}")
                
                # Scroll to load dynamic content
                await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                await asyncio.sleep(random.uniform(2, 4))
                
                content = await page.content()
                soup = BeautifulSoup(content, 'html.parser')
                listings = self.parse_listings(soup)
                
                if listings:
                    save_raw_data(self.site_name, {"page": current_page, "listings": listings})
                    logger.info(f"Saved {len(listings)} listings from page {current_page}")
                
                # Check for next page
                # This selector is a placeholder and needs to be verified against live site
                next_button = page.locator("a[title='Next']") 
                if await next_button.count() > 0 and await next_button.is_visible():
                    await rate_limiter.wait("bayut.com")
                    await next_button.click()
                    await page.wait_for_load_state("networkidle")
                    current_page += 1
                else:
                    logger.info("No next page found or max pages reached.")
                    break
                    
        except Exception as e:
            logger.error(f"Error scraping Bayut: {e}")
        finally:
            await page.close()

    def parse_listings(self, soup: BeautifulSoup) -> list:
        results = []
        # Update these selectors based on actual site inspection
        # Common pattern for Bayut listings: li[role="article"] or similar
        articles = soup.find_all("li", role="article") 
        
        if not articles:
             # Fallback/alternative selector try
             articles = soup.select("ul > li > article")

        for article in articles:
            try:
                # Extract basic data
                price_text = article.find(string=lambda t: "AED" in str(t))
                location_text = article.find("div", {"aria-label": "Location"})
                link = article.find("a", href=True)
                
                data = {
                    "external_id": article.get("aria-label") or str(random.randint(100000, 999999)), # Fallback
                    "url": f"{BASE_URL}{link['href']}" if link else None,
                    "price_raw": price_text.strip() if price_text else None,
                    "location": location_text.get_text(strip=True) if location_text else None,
                    "raw_html": str(article)[:500] # Save partial HTML for debugging
                }
                results.append(data)
            except Exception as e:
                continue
                
        return results
