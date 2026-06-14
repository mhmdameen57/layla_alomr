import asyncio
from playwright.async_api import async_playwright
import time

async def capture_screenshot():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto('http://localhost:3000')
        # Wait for potential animations to finish
        await asyncio.sleep(2)
        await page.screenshot(path='before.png')
        await browser.close()

if __name__ == "__main__":
    asyncio.run(capture_screenshot())
