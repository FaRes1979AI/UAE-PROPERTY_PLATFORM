import asyncio
import time
from collections import defaultdict

class RateLimiter:
    def __init__(self, requests_per_minute: int = 10):
        self.interval = 60.0 / requests_per_minute
        self.last_request_time = defaultdict(float)

    async def wait(self, domain: str):
        now = time.time()
        elapsed = now - self.last_request_time[domain]
        if elapsed < self.interval:
            await asyncio.sleep(self.interval - elapsed)
        self.last_request_time[domain] = time.time()
