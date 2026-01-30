import asyncio
import os
from playwright.async_api import async_playwright, BrowserContext, Page
from fake_useragent import UserAgent
from .utils.logging import logger

DATA_DIR = "data/browser_sessions"

class BrowserEngine:
    def __init__(self, headless: bool = True):
        self.headless = headless
        self.playwright = None
        self.browser = None
        self.context = None
        self.ua = UserAgent()

    async def start(self):
        logger.info("Starting Browser Engine...")
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(
            headless=self.headless,
            args=["--no-sandbox", "--disable-setuid-sandbox"]
        )
        
        # Load storage state if exists (for persistence)
        storage_state = None
        if os.path.exists(f"{DATA_DIR}/state.json"):
            storage_state = f"{DATA_DIR}/state.json"

        user_agent = self.ua.random
        logger.info(f"Using User-Agent: {user_agent}")

        self.context = await self.browser.new_context(
            user_agent=user_agent,
            viewport={"width": 1920, "height": 1080},
            storage_state=storage_state
        )
        
        # Enable stealth mode (basic evasion)
        await self.context.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

    async def get_page(self) -> Page:
        if not self.context:
            await self.start()
        return await self.context.new_page()

    async def close(self):
        if self.context:
            # Save storage state
            os.makedirs(DATA_DIR, exist_ok=True)
            await self.context.storage_state(path=f"{DATA_DIR}/state.json")
            await self.context.close()
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()
        logger.info("Browser Engine stopped.")
