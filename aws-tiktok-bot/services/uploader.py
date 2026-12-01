"""
TikTok Auto-Uploader — Playwright browser automation via sessionid cookie.
No official API required. Session cookie persists ~60 days.

IMPORTANT: TikTok changes CSS selectors frequently.
Every selector interaction is wrapped in try/except with multiple fallback selectors.
On any failure: screenshot is saved to logs/ and the upload reports a non-published status.

upload_with_status() returns one of the UPLOAD_* status strings below; upload_to_tiktok()
is the boolean wrapper (True only when TikTok confirmed the post). If the browser or page
crashes before Post was clicked, the whole upload is retried once with a fresh browser.
Browser mode comes from config (TIKTOK_HEADLESS, TIKTOK_BROWSER_CHANNEL).
"""

import os
import asyncio
import logging
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

import config
from config import TIKTOK_PROFILE_URL

load_dotenv()
logger = logging.getLogger(__name__)

TIKTOK_UPLOAD_URL = "https://www.tiktok.com/tiktokstudio/upload"
TIKTOK_PROFILE    = TIKTOK_PROFILE_URL

# Upload outcomes
UPLOAD_PUBLISHED       = "published"        # TikTok confirmed the post
UPLOAD_FAILED          = "failed"           # nothing was posted (or could not be)
UPLOAD_UNCONFIRMED     = "unconfirmed"      # Post was clicked but TikTok did not confirm
UPLOAD_SESSION_EXPIRED = "session_expired"  # redirected to login: refresh TIKTOK_SESSION_ID
_UPLOAD_CRASHED        = "crashed"          # internal: browser/page crashed before Post

CRASH_MARKERS = (
    "target crashed",
    "browser closed",
    "target page, context or browser has been closed",
    "browser has been closed",
    "browser has disconnected",
)


def is_crash_error(err) -> bool:
    """True if a Playwright error message means the browser or page died."""
    text = str(err).lower()
    return any(marker in text for marker in CRASH_MARKERS)


def clean_session_id(raw: str | None) -> str:
    """Strip quotes and a pasted 'sessionid=' / 'sessionid:' prefix."""
    session_id = (raw or "").strip()
    for prefix in ("sessionid=", "sessionid:"):
        if session_id.startswith(prefix):
            session_id = session_id[len(prefix):]
    return session_id.strip('\'"')


def caption_has_filename_prefix(caption_text: str | None, video_path: str) -> bool:
    """
    True if the caption field still starts with the video's file name.

    TikTok pre-fills the caption with the uploaded file name (without extension),
    so a caption that starts with it was not cleared before typing.
    """
    stem = Path(video_path).stem
    return bool(stem) and (caption_text or "").lstrip().startswith(stem)


async def _editor_text(page) -> str | None:
    """Text of the focused contenteditable (the caption editor after a click), else None."""
    return await page.evaluate(
        "() => { const e = document.activeElement;"
        " return e && e.isContentEditable ? e.innerText : null; }"
    )


async def _clear_and_fill(page, elem, text: str) -> str | None:
    """
    Click the caption editor, delete everything in it, insert `text`.
    Returns the editor's text afterwards (None if nothing editable got focus).
    """
    await elem.click()
    await asyncio.sleep(0.5)
    for _ in range(3):  # DraftJS sometimes needs more than one pass
        await page.keyboard.press("Control+a")
        await page.keyboard.press("Backspace")
        await asyncio.sleep(0.3)
        if not ((await _editor_text(page)) or "").strip():
            break
    await page.keyboard.insert_text(text)
    await asyncio.sleep(1)
    return await _editor_text(page)


def save_locally(video_path: str, caption: str, service_name: str,
                 caption_path: str | None = None) -> dict:
    """
    Save caption file locally and print manual upload instructions.
    Used as fallback when auto-upload fails or is not configured.

    Args:
        video_path:   Path to the final MP4
        caption:      Full TikTok caption string
        service_name: Short AWS service name for filename
        caption_path: Existing caption file to (re)write; default is a new dated file
    Returns:
        dict with video, caption_file, status keys
    """
    if not caption_path:
        date_str     = datetime.now().strftime("%Y%m%d")
        caption_path = str(Path(video_path).parent / f"{date_str}_{service_name}_caption.txt")
    Path(caption_path).write_text(caption, encoding="utf-8")

    logger.info(f"Video ready: {video_path}")
    logger.info(f"Caption saved: {caption_path}")

    print("\n" + "=" * 60)
    print("📱 MANUAL UPLOAD INSTRUCTIONS")
    print(f"   1. Open: {TIKTOK_PROFILE}")
    print("   2. Click Upload")
    print(f"   3. Select file: {video_path}")
    print(f"   4. Paste caption from: {caption_path}")
    print("   5. Click Post")
    print("=" * 60 + "\n")

    return {"video": video_path, "caption_file": caption_path, "status": "ready_for_manual_upload"}


async def upload_to_tiktok(video_path: str, caption: str) -> bool:
    """True only if TikTok confirmed the post (see upload_with_status)."""
    return await upload_with_status(video_path, caption) == UPLOAD_PUBLISHED


async def upload_with_status(video_path: str, caption: str) -> str:
    """
    Auto-upload video to TikTok using Playwright and the sessionid cookie.

    Args:
        video_path: Path to final MP4 file
        caption:    Full caption string (max 2200 chars for TikTok)
    Returns:
        UPLOAD_PUBLISHED, UPLOAD_FAILED, UPLOAD_UNCONFIRMED or UPLOAD_SESSION_EXPIRED.
        A browser/page crash before Post was clicked is retried once with a fresh browser.
    """
    session_id = clean_session_id(os.getenv("TIKTOK_SESSION_ID"))
    if not session_id:
        logger.error(
            "TIKTOK_SESSION_ID not in .env. "
            "Get it: Firefox → F12 → Storage → Cookies → tiktok.com → sessionid → Value"
        )
        return UPLOAD_FAILED

    for attempt in (1, 2):
        status = await _upload_once(video_path, caption, session_id)
        if status != _UPLOAD_CRASHED:
            return status
        if attempt == 1:
            logger.warning("Browser crashed before posting — retrying the upload once with a fresh browser...")
            await asyncio.sleep(5)
    logger.error("Browser crashed again on the retry; giving up for this run")
    return UPLOAD_FAILED


async def _upload_once(video_path: str, caption: str, session_id: str) -> str:
    """One upload attempt in its own browser. Returns an UPLOAD_* status or _UPLOAD_CRASHED."""
    from playwright.async_api import async_playwright

    # crashed: page/browser died; post_clicked: never retry after this (could double-post)
    state = {"crashed": False, "post_clicked": False}

    def _result(status: str) -> str:
        """Map a non-success status to 'crashed' if the browser died before Post was clicked."""
        if status in (UPLOAD_PUBLISHED, UPLOAD_SESSION_EXPIRED):
            return status
        if state["post_clicked"]:
            return UPLOAD_UNCONFIRMED
        return _UPLOAD_CRASHED if state["crashed"] else status

    async with async_playwright() as p:
        logger.info(
            f"Launching browser (headless={config.TIKTOK_HEADLESS}, "
            f"channel={config.TIKTOK_BROWSER_CHANNEL or 'playwright-chromium'})"
        )
        try:
            browser = await p.chromium.launch(
                headless=config.TIKTOK_HEADLESS,
                channel=config.TIKTOK_BROWSER_CHANNEL,
                args=["--no-sandbox", "--disable-dev-shm-usage"]
            )
        except Exception as e:
            logger.error(f"Could not launch the browser: {e}")
            return _UPLOAD_CRASHED if is_crash_error(e) else UPLOAD_FAILED
        browser.on("disconnected", lambda *_: state.update(crashed=True))
        context = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            user_agent=(
                "Mozilla/5.0 (X11; Linux x86_64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        )

        # Inject TikTok session cookie — authenticates without username/password
        await context.add_cookies([{
            "name":   "sessionid",
            "value":  session_id,
            "domain": ".tiktok.com",
            "path":   "/"
        }])

        page = await context.new_page()
        page.on("crash", lambda *_: state.update(crashed=True))

        async def _save_screenshot(label: str) -> str | None:
            """Screenshot that never raises (the page may have crashed)."""
            path = _screenshot(label)
            try:
                await page.screenshot(path=path)
                return path
            except Exception as se:
                logger.debug(f"Screenshot {label} failed: {se}")
                return None

        def _screenshot(label: str):
            """Save debug screenshot (fire-and-forget, non-blocking)."""
            ts   = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = f"logs/{label}_{ts}.png"
            Path("logs").mkdir(exist_ok=True)
            return path

        async def _dismiss_popups():
            """Attempt to dismiss any overlay modals, joyrides, or tutorial guides."""
            popup_selectors = [
                'button:has-text("Got it")',
                'button:has-text("Skip")',
                'button:has-text("Maybe later")',
                'button:has-text("Not now")',
                'button:has-text("Close")',
                '.react-joyride__tooltip button',
                '[class*="joyride"] button',
                '[class*="tooltip"] button',
            ]
            for sel in popup_selectors:
                try:
                    elements = await page.locator(sel).all()
                    for elem in elements:
                        if await elem.is_visible():
                            logger.info(f"Dismissing popup/tour element via selector: '{sel}'")
                            await elem.click()
                            await asyncio.sleep(1)
                except Exception as pe:
                    logger.debug(f"Popup check/dismissal failed for '{sel}': {pe}")

        try:
            # ---- STEP 1: Navigate to upload page ----
            logger.info("Navigating to TikTok upload page...")
            await page.goto(TIKTOK_UPLOAD_URL, timeout=30000)
            await page.wait_for_load_state("domcontentloaded")
            await asyncio.sleep(5)  # wait for loading to settle
            await _dismiss_popups()

            # Verify we are logged in — check for upload UI
            current_url = page.url
            if "login" in current_url.lower():
                logger.error(
                    "TikTok redirected to login page — session expired! "
                    "Refresh TIKTOK_SESSION_ID: F12 → Storage → Cookies → tiktok.com → sessionid"
                )
                await _save_screenshot("session_expired")
                return UPLOAD_SESSION_EXPIRED

            # ---- STEP 2: Find and use file input ----
            logger.info("Looking for file upload input...")
            await page.wait_for_selector('input[type="file"]', state="attached", timeout=15000)
            logger.info(f"Uploading file: {video_path}")
            await page.set_input_files('input[type="file"]', str(video_path))
            await asyncio.sleep(3)

            # ---- STEP 3: Wait for TikTok to process the video ----
            # TikTok takes 30-120 seconds to process uploaded video
            logger.info("Waiting for TikTok to process video (up to 120s)...")
            processing_done = False

            detection_selectors = [
                '.video-upload-success',
                '[class*="upload-success"]',
                '[class*="upload-card"]',
                'video[src]',                      # video preview element
                '[class*="caption-wrap"]',          # caption area appears after processing
                'div[class*="editor"]',
                '.DraftEditor-root',
            ]

            for _ in range(60):
                for sel in detection_selectors:
                    try:
                        count = await page.locator(sel).count()
                        if count > 0:
                            processing_done = True
                            logger.info(f"Processing complete. Detected via: {sel}")
                            break
                    except Exception:
                        pass
                if processing_done:
                    break
                await asyncio.sleep(2)

            if not processing_done:
                logger.warning("Could not detect processing complete signal. Waiting 30s anyway...")
                await asyncio.sleep(30)

            await asyncio.sleep(2)
            await _dismiss_popups()

            # ---- STEP 4: Fill in caption ----
            # TikTok pre-fills the caption with the file name (e.g. "20260625_Lightsail").
            # Clear the field first, insert the caption, then check the result so the
            # post never goes out as "20260625_LightsailAWS Lightsail...".
            logger.info("Filling caption...")
            caption_selectors = [
                '[data-text="true"]',
                '.public-DraftEditor-content',
                '[contenteditable="true"]',
                'div.DraftEditor-editorContainer [contenteditable]',
                'div[class*="caption"] [contenteditable]',
            ]
            cap_truncated = caption[:2200]

            caption_filled = False
            for sel in caption_selectors:
                try:
                    elem = await page.wait_for_selector(sel, timeout=5000)
                    text = await _clear_and_fill(page, elem, cap_truncated)
                    if not (text or "").strip():
                        logger.warning(f"Selector {sel}: caption field empty after filling")
                        continue
                    if caption_has_filename_prefix(text, video_path):
                        logger.warning("Caption still starts with the file name — clearing again...")
                        text = await _clear_and_fill(page, elem, cap_truncated)
                    if caption_has_filename_prefix(text, video_path):
                        ss = await _save_screenshot("caption_prefixed")
                        logger.error(
                            "Caption field still starts with the file name; not posting. "
                            f"Screenshot: {ss}"
                        )
                        return _result(UPLOAD_FAILED)
                    caption_filled = True
                    logger.info(f"Caption filled ({len(cap_truncated)} chars) via {sel}")
                    break
                except Exception as e:
                    logger.warning(f"Selector {sel} failed: {e}")
                    continue

            if not caption_filled:
                # Posting now would publish TikTok's pre-filled file-name caption.
                ss = await _save_screenshot("caption_failed")
                logger.error(f"Caption could not be filled; not posting. Screenshot: {ss}")
                return _result(UPLOAD_FAILED)

            await asyncio.sleep(2)
            await _dismiss_popups()

            # ---- STEP 4b: Wait for TikTok content check to finish ----
            # TikTok runs a content check (copyright + guidelines) after upload.
            # The Post button is disabled while the check runs. We must wait for
            # "Checking in progress" to disappear before clicking Post.
            logger.info("Waiting for TikTok content check to complete (up to 5 min)...")
            for _ in range(150):  # up to 5 minutes (150 * 2s)
                try:
                    checking_count = await page.locator('text="Checking in progress"').count()
                    if checking_count == 0:
                        logger.info("Content check complete.")
                        break
                    logger.debug("Content check still running...")
                except Exception:
                    pass
                await asyncio.sleep(2)
            await asyncio.sleep(2)  # Small buffer after check completes
            await _dismiss_popups()

            # ---- STEP 5: Click Post ----
            # Uses JS scrollIntoView + click to avoid intercept issues.
            # After clicking, if an exit/unsaved modal appears, dismiss with Cancel and retry Post.
            logger.info("Clicking Post button...")

            async def _click_post() -> bool:
                """Scroll to and click the submit Post button in the form footer."""
                # Precise selectors for the actual submit Post button.
                # The sidebar has a 'Posts' nav link — we MUST avoid that.
                # The footer Post button is: Button__root--type-primary inside jsx-*footer/button-group.
                post_selectors = [
                    # Most specific: footer button group Post button
                    'div[class*="footer"] button:has-text("Post")',
                    'div[class*="button-group"] button:has-text("Post")',
                    # By exact class pattern used by TikTok Studio submit button
                    'button.Button__root--type-primary:has-text("Post")',
                    # Last resort: the last button with text Post on the page
                    # (.last() avoids matching sidebar Posts nav which comes first)
                    'button:has-text("Post")',
                ]
                for sel in post_selectors:
                    try:
                        locator = page.locator(sel)
                        count = await locator.count()
                        if count == 0:
                            continue
                        # Use last() for the generic selector to avoid sidebar
                        btn = locator.last if sel == 'button:has-text("Post")' else locator.first
                        await btn.scroll_into_view_if_needed()
                        await asyncio.sleep(0.5)
                        # From here on a retry could double-post, so never retry.
                        state["post_clicked"] = True
                        await btn.click(force=True)
                        logger.info(f"Post button clicked via: {sel}")
                        return True
                    except Exception as ce:
                        logger.warning(f"Click attempt failed for '{sel}': {ce}")
                return False

            posted = await _click_post()
            if not posted:
                ss = await _save_screenshot("post_button_not_found")
                logger.error(f"Could not find or click Post button. Screenshot: {ss}")
                return _result(UPLOAD_FAILED)

            # ---- STEP 6: Confirm upload ----
            # After clicking Post, TikTok may redirect to a success/manage page.
            # IMPORTANT: If a "Are you sure you want to exit?" modal appears
            # BEFORE the post is confirmed, we must click CANCEL (not Exit) to
            # stay on the page and let TikTok finish processing the post.
            # Clicking "Exit" discards / saves as draft.
            logger.info("Waiting for upload confirmation (up to 90s)...")
            confirmation_selectors = [
                'text="Manage your posts"',
                'text="Upload another video"',
                'text="Your video has been uploaded"',
                'text="Video posted"',
                'button:has-text("Manage your posts")',
                'button:has-text("Upload another video")',
                # NOTE: do NOT include generic 'div[class*="success"]' — it fires on
                # upload form elements before actual post confirmation.
            ]

            confirmed = False
            for _ in range(45):  # Wait up to 90 seconds (45 * 2s)
                # If an "Are you sure you want to exit?" modal appears:
                # — Click Cancel to stay on page, THEN re-click Post.
                # The modal fires because TikTok thinks we're navigating away.
                # After dismissing, Post click has NOT gone through — must retry.
                try:
                    exit_modal = page.locator('text="Are you sure you want to exit?"')
                    if await exit_modal.count() > 0:
                        cancel_button = page.locator('button:has-text("Cancel")')
                        if await cancel_button.count() > 0 and await cancel_button.is_visible():
                            logger.info("Exit modal detected — clicking Cancel to stay, then retrying Post...")
                            await cancel_button.click()
                            await asyncio.sleep(2)
                            # Re-click Post after dismissing modal
                            await _click_post()
                            await asyncio.sleep(3)
                except Exception as ex_err:
                    logger.debug(f"Error handling exit confirmation modal: {ex_err}")

                # If the "Continue to post?" dialog is detected (runs content check warning):
                # — Click "Post now" to confirm posting anyway.
                try:
                    continue_modal = page.locator('text="Continue to post?"')
                    if await continue_modal.count() > 0:
                        post_now_button = page.locator('button:has-text("Post now")')
                        if await post_now_button.count() > 0 and await post_now_button.is_visible():
                            logger.info("Continue to post? modal detected — clicking Post now...")
                            await post_now_button.click()
                            await asyncio.sleep(3)
                except Exception as post_now_err:
                    logger.debug(f"Error handling Continue to post modal: {post_now_err}")

                # Check current URL — leaving /tiktokstudio/upload = success
                try:
                    cur_url = page.url
                    if "tiktokstudio/upload" not in cur_url and any(k in cur_url for k in ["/manage", "/post", "/content", "creator"]):
                        logger.info(f"Upload confirmed via URL redirect: {cur_url}")
                        confirmed = True
                        break
                except Exception:
                    pass

                for sel in confirmation_selectors:
                    try:
                        count = await page.locator(sel).count()
                        if count > 0:
                            confirmed = True
                            logger.info(f"Upload confirmed via selector: {sel}")
                            break
                    except Exception:
                        pass
                if confirmed:
                    break
                await asyncio.sleep(2)

            if confirmed:
                ss = await _save_screenshot("upload_success")
                logger.info(f"Upload screenshot: {ss}")
                logger.info("TikTok upload confirmed.")
                return UPLOAD_PUBLISHED
            # No confirmation text and no redirect: the post may be stuck
            # behind a dialog or saved as a draft. Do not report success.
            ss = await _save_screenshot("upload_unconfirmed")
            logger.warning(
                f"Could not confirm that TikTok published the video. Screenshot: {ss}"
            )
            return UPLOAD_UNCONFIRMED

        except Exception as e:
            if is_crash_error(e):
                state["crashed"] = True
            logger.error(f"TikTok upload error: {e}")
            ss = await _save_screenshot("upload_error")
            if ss:
                logger.error(f"Error screenshot: {ss}")

            if any(kw in str(e).lower() for kw in ["session", "login", "auth"]):
                logger.error(
                    "Likely session expiry. "
                    "Refresh: F12 → Storage → Cookies → tiktok.com → sessionid → copy Value → paste in .env"
                )
            return _result(UPLOAD_FAILED)

        finally:
            try:
                await browser.close()
            except Exception as ce:
                logger.debug(f"browser.close() failed (already gone?): {ce}")
