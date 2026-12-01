# OWNER METADATA
OWNER_NAME    = "Rabin Mishra"
TIKTOK_HANDLE = "@......rabinnnn"
GITHUB        = "https://github.com/Rabin-Mishra"
PORTFOLIO     = "https://rabinmishra.com.np/"
LINKEDIN      = "https://www.linkedin.com/in/rabin-mishra-3782ba214/"

import asyncio
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from playwright.async_api import async_playwright

# Load env
load_dotenv(Path(__file__).parent.parent / ".env")

async def test_upload():
    video_path = "/home/rabin/Documents/TikTok Automation/aws-tiktok-bot/output/videos/20260625_Lightsail.mp4"
    if not os.path.exists(video_path):
        print(f"Error: video path {video_path} does not exist!")
        return

    session_id = os.getenv("TIKTOK_SESSION_ID")
    if session_id:
        if session_id.startswith("sessionid:"):
            session_id = session_id[len("sessionid:"):]
        session_id = session_id.strip('\'"')

    print(f"Using session ID: {session_id[:10]}...")

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=True, # run headless in testing to see output and capture screenshot
            args=["--no-sandbox", "--disable-dev-shm-usage"]
        )
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            user_agent=(
                "Mozilla/5.0 (X11; Linux x86_64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        )
        await context.add_cookies([{
            "name":   "sessionid",
            "value":  session_id,
            "domain": ".tiktok.com",
            "path":   "/"
        }])

        page = await context.new_page()

        print("Navigating to TikTok upload page...")
        await page.goto("https://www.tiktok.com/tiktokstudio/upload", timeout=30000)
        await page.wait_for_load_state("domcontentloaded")
        await asyncio.sleep(5)

        current_url = page.url
        print(f"Current URL: {current_url}")
        if "login" in current_url.lower():
            print("Session expired or invalid! Redirected to login.")
            await page.screenshot(path="logs/test_session_expired.png")
            await browser.close()
            return

        print("Looking for file input...")
        try:
            await page.wait_for_selector('input[type="file"]', state="attached", timeout=15000)
            print("Uploading video...")
            await page.set_input_files('input[type="file"]', str(video_path))
            print("Video set on input file.")
        except Exception as e:
            print(f"Failed to find or upload file input: {e}")
            await page.screenshot(path="logs/test_upload_file_failed.png")
            await browser.close()
            return

        # Wait for processing/form
        print("Waiting for page elements to appear...")
        for i in range(15):
            await asyncio.sleep(2)
            print(f"Wait {i*2+2}s...")

        # Let's inspect the page
        await page.screenshot(path="logs/test_upload_state.png")
        print("State screenshot saved to logs/test_upload_state.png")

        # Let's search for buttons
        print("\n--- BUTTONS FOUND ---")
        buttons = await page.locator("button").all()
        for idx, btn in enumerate(buttons):
            text = (await btn.inner_text()).strip()
            disabled = await btn.is_disabled()
            attrs = await btn.evaluate("el => { return { class: el.className, id: el.id, type: el.type, disabled: el.disabled }; }")
            print(f"Button {idx}: Text='{text}', Disabled={disabled}, Attrs={attrs}")

        # Also search for divs with role=button or text containing Post
        print("\n--- DIV BUTTONS ---")
        div_buttons = await page.locator('div[role="button"]').all()
        for idx, db in enumerate(div_buttons):
            text = (await db.inner_text()).strip()
            print(f"Div Button {idx}: Text='{text[:50]}'")

        print("\n--- ALL ELEMENTS WITH TEXT 'Post' ---")
        post_elements = await page.locator('*:has-text("Post")').all()
        for idx, el in enumerate(post_elements):
            tag = await el.evaluate("el => el.tagName")
            cls = await el.evaluate("el => el.className")
            text = (await el.inner_text()).strip()
            print(f"Element {idx}: Tag={tag}, Class={cls}, Text='{text[:50]}'")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(test_upload())
