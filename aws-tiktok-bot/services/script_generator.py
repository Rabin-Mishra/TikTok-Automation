# OWNER METADATA
OWNER_NAME    = "Rabin Mishra"
TIKTOK_HANDLE = "@......rabinnnn"
GITHUB        = "https://github.com/Rabin-Mishra"
PORTFOLIO     = "https://rabinmishra.com.np/"
LINKEDIN      = "https://www.linkedin.com/in/rabin-mishra-3782ba214/"

"""
Script Generator — Gemini 2.0 Flash (google-genai SDK) → structured TikTok script dict.
Uses the NEW google-genai SDK (not the deprecated google-generativeai package).
Handles quota errors with 60s retry and JSON parse errors with fix prompt.
"""

from google import genai
import os, json, logging, time
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)


class ScriptGenerationError(Exception):
    """Raised when script generation fails after all retries."""
    pass


def generate_script(service: dict) -> dict:
    """
    Generate a TikTok video script for an AWS service using Gemini 2.0 Flash.

    Args:
        service: dict with keys name, full_name, category, description,
                 use_cases, related_services, difficulty
    Returns:
        dict with keys: title, hook, script, key_points,
                        visual_cues, hashtags, caption
    Raises:
        ScriptGenerationError: if generation fails after 2 attempts
    """
    api_key = os.getenv("GOOGLE_AI_API_KEY")
    if not api_key:
        raise EnvironmentError("GOOGLE_AI_API_KEY not set in .env")

    client = genai.Client(api_key=api_key)

    use_cases_str = ", ".join(service.get("use_cases", []))
    related_str   = ", ".join(service.get("related_services", []))

    prompt = f"""You are creating a TikTok script for an AWS educational video.

SERVICE: {service['full_name']} ({service['name']})
CATEGORY: {service['category']}
DIFFICULTY: {service['difficulty']}
DESCRIPTION: {service['description']}
USE CASES: {use_cases_str}
RELATED SERVICES: {related_str}

TARGET AUDIENCE: Developers, cloud engineers, students learning AWS
TONE: Energetic, clear, educational — like a knowledgeable friend, not a boring lecture
DURATION: 55 seconds when spoken at 150 words per minute → target 137 words exactly

SCRIPT RULES:
1. Open with a hook: a question or surprising fact (first 5 seconds)
2. Explain what {service['name']} IS in plain English (no jargon first)
3. Give 2 concrete real-world use cases
4. Mention one key architecture concept or pricing insight
5. Close with exactly: "Follow for daily AWS tips"
6. Total word count: 130 to 145 words ONLY

CAPTION RULES:
- The caption field must contain the literal text {{DAY_NUMBER}} as a placeholder
  (do not replace it — main.py will substitute the real number at runtime)
- Caption must end with exactly these lines:
  👨‍💻 Rabin Mishra | Cloud & ML Engineer
  🌐 rabinmishra.com.np
  💼 linkedin.com/in/rabin-mishra-3782ba214/
  🐙 github.com/Rabin-Mishra

CRITICAL OUTPUT RULES:
- Respond with ONLY a raw JSON object
- NO markdown, NO backticks, NO code fences, NO explanation before or after
- The JSON must be parseable by Python json.loads() with zero pre-processing
- Use double quotes for all strings
- Escape any double quotes inside string values with \"

JSON STRUCTURE (return exactly this):
{{
  "title": "catchy title max 60 chars",
  "hook": "opening line max 15 words that grabs attention immediately",
  "script": "full spoken script 130-145 words with natural speech rhythm",
  "key_points": [
    "key point 1 — one sentence",
    "key point 2 — one sentence",
    "key point 3 — one sentence",
    "key point 4 — one sentence",
    "key point 5 — one sentence"
  ],
  "visual_cues": [
    {{"timestamp": "0-10s",  "description": "what to show on screen"}},
    {{"timestamp": "10-25s", "description": "what to show on screen"}},
    {{"timestamp": "25-40s", "description": "what to show on screen"}},
    {{"timestamp": "40-55s", "description": "what to show on screen"}}
  ],
  "hashtags": [
    "#AWS", "#CloudComputing", "#DevOps", "#{service['name'].replace(' ','')}", "#Tech",
    "#Programming", "#LearnCloud", "#CloudEngineer", "#AWSCertified", "#TechTok",
    "#SoftwareEngineering", "#BackendDev", "#CloudArchitect", "#100DaysOfCode", "#TechEducation"
  ],
  "caption": "🔥 {service['name']} explained in 60 seconds!\\n\\n{service['description']}\\n\\n📚 Day {{DAY_NUMBER}}/365 — AWS Services Series\\nEvery day, one new AWS service explained simply.\\n\\n👨‍💻 Rabin Mishra | Cloud & ML Engineer\\n🌐 rabinmishra.com.np\\n💼 linkedin.com/in/rabin-mishra-3782ba214/\\n🐙 github.com/Rabin-Mishra\\n\\n#AWS #CloudComputing #DevOps #{service['name'].replace(' ','')} #TechTok #LearnCloud #AWSCertified #CloudEngineer"
}}"""

    raw = ""
    max_attempts = 2
    for attempt in range(1, max_attempts + 1):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            raw = response.text.strip()
            break
        except Exception as e:
            err_str = str(e)
            if "429" in err_str or "quota" in err_str.lower() or "RESOURCE_EXHAUSTED" in err_str:
                if attempt < max_attempts:
                    logger.warning("Gemini quota hit — waiting 60 seconds before retry...")
                    time.sleep(60)
                    continue
            raise ScriptGenerationError(f"Gemini API error for {service['name']}: {e}")

    # Strip accidental markdown code fences if model adds them
    if raw.startswith("```"):
        parts = raw.split("```")
        raw = parts[1]
        if raw.startswith("json"):
            raw = raw[4:]
        raw = raw.strip()

    try:
        result = json.loads(raw)
        word_count = len(result.get("script", "").split())
        logger.info(f"Script generated for {service['name']}: {word_count} words")
        return result
    except json.JSONDecodeError:
        logger.warning(f"JSON parse failed for {service['name']}, attempting repair...")

    # --- Attempt 2 (JSON Repair): Ask model to fix its own broken JSON ---
    try:
        fix_prompt = (
            "The text below is supposed to be a valid JSON object but failed to parse. "
            "Return ONLY the corrected raw JSON object. "
            "No markdown, no backticks, no explanation. Fix and return:\n\n" + raw
        )
        response2 = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=fix_prompt
        )
        raw2 = response2.text.strip()
        if raw2.startswith("```"):
            parts = raw2.split("```")
            raw2 = parts[1]
            if raw2.startswith("json"):
                raw2 = raw2[4:]
            raw2 = raw2.strip()
        result2 = json.loads(raw2)
        logger.info(f"Script repaired for {service['name']}")
        return result2

    except Exception as e2:
        raise ScriptGenerationError(
            f"Script generation failed after repair attempt for {service['name']}: {e2}"
        )

