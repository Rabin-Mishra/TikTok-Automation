# OWNER METADATA
OWNER_NAME    = "Rabin Mishra"
TIKTOK_HANDLE = "@......rabinnnn"
GITHUB        = "https://github.com/Rabin-Mishra"
PORTFOLIO     = "https://rabinmishra.com.np/"
LINKEDIN      = "https://www.linkedin.com/in/rabin-mishra-3782ba214/"

import asyncio
import os
import sys
import logging
from pathlib import Path
from dotenv import load_dotenv

# Set up logging to stdout
logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(name)s: %(message)s")

# Import the uploader
sys.path.append(str(Path(__file__).parent.parent))
from services.uploader import upload_to_tiktok

async def main():
    video_path = "/home/rabin/Documents/TikTok Automation/aws-tiktok-bot/output/videos/20260625_Lightsail.mp4"
    caption = "AWS Lightsail: Your Easy Cloud Server! #AWS #CloudComputing"
    print(f"Starting test upload with: {video_path}")
    result = await upload_to_tiktok(video_path, caption)
    print(f"Upload Result: {result}")

if __name__ == "__main__":
    asyncio.run(main())
