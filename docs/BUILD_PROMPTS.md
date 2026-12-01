Phase-by-phase prompts used to build this project with AI-assisted development.

phase 0
You are a senior ML engineer. I am building a fully automated TikTok video pipeline 
that creates one AWS educational video per day.

Your job in this phase: create the project skeleton only. No logic yet.

============================================================
SYSTEM ENVIRONMENT (verified, do not change)
============================================================
OS: Ubuntu 24.04 LTS
Python: 3.12.3
FFmpeg: 6.1.1
ImageMagick: 6.9.12
Font (verified exists): /usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf
Font (verified exists): /usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf

============================================================
OWNER METADATA (hardcode in every file that outputs text)
============================================================
OWNER_NAME    = "Rabin Mishra"
TIKTOK_HANDLE = "@......rabinnnn"
GITHUB        = "https://github.com/Rabin-Mishra"
PORTFOLIO     = "https://rabinmishra.com.np/"
LINKEDIN      = "https://www.linkedin.com/in/rabin-mishra-3782ba214/"

============================================================
TASK: Create this exact directory structure
============================================================

aws-tiktok-bot/
├── .gitignore
├── .env.example
├── requirements.txt
├── services/
│   └── __init__.py
├── assets/
│   ├── backgrounds/
│   │   └── README.md
│   ├── music/
│   │   └── README.md
│   └── fonts/
│       └── README.md
├── output/
│   ├── audio/
│   ├── subtitles/
│   ├── frames/
│   └── videos/
└── logs/

============================================================
FILE CONTENTS TO CREATE
============================================================

--- .gitignore ---
.env
__pycache__/
*.pyc
output/
logs/*.log
logs/progress.json
*.mp4
*.mp3

--- .env.example ---
# Google AI Studio → https://aistudio.google.com/app/apikey
GOOGLE_AI_API_KEY=your_google_ai_api_key_here

# ElevenLabs → https://elevenlabs.io/app/settings/api-keys
ELEVENLABS_API_KEY=your_elevenlabs_api_key_here

# TikTok session cookie
# How to get: Firefox → F12 → Storage tab → Cookies → tiktok.com → sessionid row → copy Value
# Expires approximately every 60 days — refresh when upload fails
TIKTOK_SESSION_ID=your_tiktok_session_id_here
TIKTOK_USERNAME=......rabinnnn

# Pipeline schedule (uses local system time — Nepal is UTC+5:45)
UPLOAD_TIME=09:00
TIMEZONE=Asia/Kathmandu

--- requirements.txt ---
google-genai>=1.0.0
elevenlabs>=1.0.0
pillow>=10.0.0
python-dotenv>=1.0.0
schedule>=1.2.0
playwright>=1.40.0
requests>=2.31.0
numpy>=1.24.0

--- services/__init__.py ---
# Leave this file completely empty for now.
# main.py will import each module directly.
# Do NOT add any imports here yet — the other files do not exist yet.

--- assets/backgrounds/README.md ---
# Custom Backgrounds
Drop custom 1080x1920 PNG files here.
If empty, background_generator.py creates gradient backgrounds automatically.
Naming convention: {service_name}_bg.png (e.g. EC2_bg.png)

--- assets/music/README.md ---
# Background Music
Drop a lofi background track here named exactly: background.mp3
Keep it royalty-free. Volume will be mixed at 10% under voiceover.
If this file does not exist, video renders with voiceover only (no background music).
Recommended: search "lofi background music no copyright" on YouTube.

--- assets/fonts/README.md ---
# Extra Fonts
System fonts are used by default:
  Bold:    /usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf
  Regular: /usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf
Drop .ttf files here if you want to override with custom fonts.
Update FONT_BOLD and FONT_REG constants in video_composer.py and background_generator.py.

============================================================
VERIFY AFTER CREATING
============================================================
Run this command and confirm it prints the tree:
  find aws-tiktok-bot -type f | sort

Then run:
  cd aws-tiktok-bot
  pip install -r requirements.txt --break-system-packages

Confirm all packages install without errors before reporting done.


PHASE 1 — AWS Services List
We are inside the aws-tiktok-bot/ project directory.
Previous phase created the skeleton. Now create the data layer.

============================================================
TASK: Create services/aws_services_list.py
============================================================

Rules:
- Python list named AWS_SERVICES
- Exactly 365 entries minimum
- Every entry has ALL of these keys — no exceptions:
  {
      "id": int,
      "name": str,           # short name e.g. "EC2"
      "full_name": str,      # full name e.g. "Amazon Elastic Compute Cloud"
      "category": str,       # MUST be one of the exact strings below
      "difficulty": str,     # "beginner" | "intermediate" | "advanced"
      "description": str,    # one sentence, plain English
      "use_cases": list,     # 3 strings
      "related_services": list  # 3 strings
  }

ALLOWED CATEGORY VALUES (use exactly these strings, case-sensitive):
"Compute" | "Storage" | "Database" | "Networking" | "Security" |
"ML/AI" | "Analytics" | "DevOps" | "Serverless" | "Containers" |
"IoT" | "Migration" | "Cost Management" | "Management"

TARGET COUNT PER CATEGORY:
Compute: 25
Storage: 20
Database: 20
Networking: 25
Security: 25
ML/AI: 30
Analytics: 25
DevOps: 30
Serverless: 20
Containers: 15
IoT: 15
Migration: 20
Cost Management: 15
Management: 20
Total: 305 minimum (add real services to reach 365)

SERVICES TO INCLUDE (non-exhaustive, expand with real AWS services):
Compute: EC2, Lambda, Lightsail, Batch, Elastic Beanstalk, Fargate,
  App Runner, Outposts, Wavelength, Local Zones, Nitro Enclaves,
  EC2 Image Builder, EC2 Auto Scaling, Elastic Inference, Inferentia chips,
  Graviton instances, Spot Instances concept, Reserved Instances concept,
  Savings Plans concept, Dedicated Hosts, Capacity Reservations, HPC clusters,
  ParallelCluster, SimSpace Weaver, Deadline Cloud

Storage: S3, EBS, EFS, FSx for Windows, FSx for Lustre, FSx for NetApp,
  FSx for OpenZFS, S3 Glacier, S3 Glacier Deep Archive, Storage Gateway,
  AWS Backup, DataSync, Transfer Family, Snow Family overview,
  Snowball, Snowball Edge, Snowcone, Snowmobile,
  S3 Intelligent-Tiering, S3 Object Lambda, S3 Access Points

Database: RDS, DynamoDB, Aurora, Aurora Serverless, ElastiCache,
  Redshift, Neptune, QLDB, Timestream, DocumentDB, Keyspaces,
  MemoryDB for Redis, RDS Proxy, DynamoDB Accelerator DAX,
  Database Migration Service, Schema Conversion Tool,
  Aurora Global Database, RDS Multi-AZ, Redshift Serverless,
  Redshift Spectrum, ElastiCache for Memcached

Networking: VPC, CloudFront, Route 53, API Gateway, Direct Connect,
  Transit Gateway, Global Accelerator, App Mesh, Cloud Map,
  Network Firewall, PrivateLink, VPC Peering, VPC Endpoints,
  Elastic Load Balancing, Application Load Balancer, Network Load Balancer,
  Gateway Load Balancer, Internet Gateway, NAT Gateway, VPN Gateway,
  Client VPN, Site-to-Site VPN, Route 53 Resolver, Traffic Mirroring,
  Reachability Analyzer

Security: IAM, KMS, Secrets Manager, WAF, Shield, Shield Advanced,
  GuardDuty, Inspector, Macie, Security Hub, Detective, Certificate Manager,
  Cognito, Cognito User Pools, Cognito Identity Pools, IAM Identity Center,
  Resource Access Manager, Organizations SCPs, CloudHSM, Artifact,
  Audit Manager, Signer, Verified Access, Network Access Analyzer

ML/AI: SageMaker, Bedrock, Rekognition, Comprehend, Translate, Polly,
  Lex, Textract, Forecast, Personalize, Fraud Detector, Kendra,
  CodeWhisperer, DeepRacer, Panorama, Monitron, Lookout for Equipment,
  Lookout for Vision, Lookout for Metrics, Augmented AI, Ground Truth,
  SageMaker Studio, SageMaker Autopilot, SageMaker Pipelines,
  SageMaker Feature Store, SageMaker Model Monitor, SageMaker Clarify,
  Trainium, Inferentia, Bedrock Knowledge Bases

Analytics: Athena, EMR, Kinesis Data Streams, Kinesis Data Firehose,
  Kinesis Video Streams, Kinesis Data Analytics, Glue, Glue DataBrew,
  Lake Formation, QuickSight, OpenSearch Service, MSK,
  Data Pipeline, Clean Rooms, Entity Resolution, DataZone,
  Redshift as analytics, EMR Serverless, Athena Federated Query,
  OpenSearch Serverless, MSK Serverless, Glue Elastic Views

DevOps: CodePipeline, CodeBuild, CodeDeploy, CodeCommit, CodeArtifact,
  CloudFormation, CDK, SAM, Systems Manager, OpsWorks, X-Ray,
  CodeStar, Cloud9, CloudShell, CodeGuru, DevOps Guru,
  Fault Injection Simulator, Resilience Hub, Launch Wizard,
  License Manager, Service Catalog, Proton, App2Container,
  CloudFormation StackSets, CloudFormation Guard, CDK Pipelines,
  Systems Manager Parameter Store, Systems Manager Session Manager

Serverless: Lambda, API Gateway REST, API Gateway HTTP, API Gateway WebSocket,
  DynamoDB on-demand, S3 event triggers, Step Functions Standard,
  Step Functions Express, EventBridge, EventBridge Pipes,
  EventBridge Scheduler, SQS, SNS, AppSync, IoT Core serverless,
  Lambda SnapStart, Lambda Layers, Lambda Power Tuning concept,
  Aurora Serverless v2, Fargate Spot

Containers: ECS, EKS, ECR, Fargate, App Runner, Copilot CLI,
  ECS Anywhere, EKS Anywhere, EKS Distro, EKS Blueprints,
  Red Hat OpenShift Service, Bottlerocket, ECS Service Connect

IoT: IoT Core, IoT Greengrass, IoT Analytics, IoT Events,
  IoT SiteWise, IoT TwinMaker, IoT FleetWise, IoT Device Defender,
  IoT Device Management, FreeRTOS, IoT ExpressLink,
  IoT RoboRunner, IoT 1-Click, Sidewalk

Migration: Migration Hub, Database Migration Service, Server Migration Service,
  DataSync, Snow Family, Application Discovery Service,
  Application Migration Service, Mainframe Modernization,
  Migration Evaluator, Transfer Family, Schema Conversion Tool,
  CloudEndure Migration, VM Import/Export,
  End-of-Support Migration Program, Migration Hub Refactor Spaces,
  Migration Hub Orchestrator, Migration Hub Strategy Recommendations,
  AWS Wickr for secure comms during migration, Well-Architected Tool

Cost Management: Cost Explorer, AWS Budgets, Savings Plans,
  Trusted Advisor, Compute Optimizer, Cost and Usage Report,
  Billing Console, Free Tier, Reserved Instance Marketplace,
  Spot Instance Advisor, Purchase Order Management,
  AWS Pricing Calculator, Cost Anomaly Detection,
  Carbon Footprint Tool, Billing Conductor

Management: CloudWatch, CloudTrail, AWS Config, Organizations,
  Control Tower, Service Catalog, AWS Health, Personal Health Dashboard,
  Well-Architected Tool, Service Quotas, Resource Groups,
  Tag Editor, Resource Explorer, Systems Manager Inventory,
  Managed Grafana, Managed Prometheus, CloudWatch Logs Insights,
  CloudWatch Synthetics, CloudWatch Evidently, CloudWatch RUM,
  CloudWatch Internet Monitor

============================================================
VERIFY AFTER CREATING
============================================================
python3 -c "
from services.aws_services_list import AWS_SERVICES
print(f'Total services: {len(AWS_SERVICES)}')
assert len(AWS_SERVICES) >= 365, f'Need 365, got {len(AWS_SERVICES)}'

# Check all required keys exist
required = {'id','name','full_name','category','difficulty','description','use_cases','related_services'}
for s in AWS_SERVICES:
    missing = required - set(s.keys())
    if missing:
        print(f'MISSING KEYS in {s[\"name\"]}: {missing}')

# Count by category
from collections import Counter
cats = Counter(s['category'] for s in AWS_SERVICES)
for cat, count in sorted(cats.items()):
    print(f'  {cat}: {count}')
print('All checks passed!')
"

Must show 365+ and all categories before moving on.



PHASE 2 — Tracker + Script Generator


We are inside aws-tiktok-bot/. Phase 0 and Phase 1 are complete.
Now create the state manager and the Gemini script generator.

============================================================
FILE 1: services/tracker.py
============================================================

"""
Progress Tracker — JSON state manager for the 365-day series.
Uses atomic writes and file locking to prevent corruption on repeated runs.
"""

import json, fcntl, logging
from pathlib import Path
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)
PROGRESS_FILE = Path("logs/progress.json")


def _read_progress() -> dict:
    """Read progress.json with shared file lock (safe for reads)."""
    with open(PROGRESS_FILE, "r") as f:
        fcntl.flock(f, fcntl.LOCK_SH)
        data = json.load(f)
        fcntl.flock(f, fcntl.LOCK_UN)
    return data


def _write_progress(data: dict) -> None:
    """
    Atomically write progress.json.
    Writes to .tmp file first, then renames — prevents corruption on crash.
    """
    tmp = PROGRESS_FILE.with_suffix(".tmp")
    with open(tmp, "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        json.dump(data, f, indent=2)
        f.flush()
        fcntl.flock(f, fcntl.LOCK_UN)
    tmp.rename(PROGRESS_FILE)


def initialize_tracker() -> None:
    """
    Initialize progress.json with all services from aws_services_list.
    Safe to call multiple times — skips if already initialized with data.
    """
    from services.aws_services_list import AWS_SERVICES
    PROGRESS_FILE.parent.mkdir(parents=True, exist_ok=True)

    if PROGRESS_FILE.exists():
        try:
            existing = _read_progress()
            if existing.get("total_services", 0) > 0:
                logger.info(f"Tracker already initialized. Day {existing.get('current_day',1)}/365")
                return
        except Exception:
            pass

    data = {
        "total_services": len(AWS_SERVICES),
        "completed": [],
        "failed": [],
        "current_day": 1,
        "last_run": None,
        "stats": {
            "total_videos_created": 0,
            "total_uploaded": 0,
            "streak": 0
        }
    }
    _write_progress(data)
    logger.info(f"Tracker initialized with {len(AWS_SERVICES)} services")


def get_next_service() -> dict | None:
    """
    Return the next AWS service not yet in the completed list.
    Returns None if all 365 are done.
    """
    from services.aws_services_list import AWS_SERVICES
    data = _read_progress()
    completed_names = {c["name"] for c in data["completed"]}
    for service in AWS_SERVICES:
        if service["name"] not in completed_names:
            return service
    logger.info("All 365 AWS services covered!")
    return None


def mark_completed(service_name: str, video_path: str) -> None:
    """
    Mark a service as successfully processed.
    Increments current_day and updates streak.
    """
    data = _read_progress()
    data["completed"].append({
        "name": service_name,
        "video_path": video_path,
        "completed_at": datetime.now().isoformat()
    })
    data["current_day"] = len(data["completed"]) + 1
    data["last_run"] = datetime.now().isoformat()
    data["stats"]["total_videos_created"] += 1
    data["stats"]["streak"] += 1
    _write_progress(data)
    logger.info(f"Marked complete: {service_name} | Day {data['current_day']-1}/365")


def mark_failed(service_name: str, error: str) -> None:
    """
    Mark a service as failed. Day does NOT increment — retries next run.
    Resets streak to 0.
    """
    data = _read_progress()
    data["failed"].append({
        "name": service_name,
        "error": error[:500],
        "failed_at": datetime.now().isoformat()
    })
    data["stats"]["streak"] = 0
    _write_progress(data)
    logger.error(f"Marked failed: {service_name}")


def get_day_number() -> int:
    """Return current day number (1-365)."""
    return _read_progress().get("current_day", 1)


def get_stats() -> dict:
    """Return human-readable progress statistics."""
    data = _read_progress()
    done = len(data["completed"])
    total = data["total_services"]
    remaining = total - done
    pct = round((done / total * 100), 1) if total > 0 else 0.0
    est_finish = (
        (datetime.now() + timedelta(days=remaining)).strftime("%Y-%m-%d")
        if done > 0 else "unknown"
    )
    return {
        "done": done,
        "remaining": remaining,
        "total": total,
        "completion_percentage": pct,
        "streak": data["stats"]["streak"],
        "estimated_finish_date": est_finish,
        "last_run": data.get("last_run", "never")
    }


============================================================
FILE 2: services/script_generator.py
============================================================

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

    # --- Attempt 1: Standard generation ---
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        raw = response.text.strip()

        # Strip accidental markdown code fences if model adds them
        if raw.startswith("```"):
            parts = raw.split("```")
            raw = parts[1]
            if raw.startswith("json"):
                raw = raw[4:]
            raw = raw.strip()

        result = json.loads(raw)
        word_count = len(result.get("script", "").split())
        logger.info(f"Script generated for {service['name']}: {word_count} words")
        return result

    except json.JSONDecodeError:
        logger.warning(f"JSON parse failed for {service['name']}, attempting repair...")

    except Exception as e:
        err_str = str(e)
        if "429" in err_str or "quota" in err_str.lower() or "RESOURCE_EXHAUSTED" in err_str:
            logger.warning("Gemini quota hit — waiting 60 seconds before retry...")
            time.sleep(60)
        else:
            raise ScriptGenerationError(f"Gemini API error for {service['name']}: {e}")

    # --- Attempt 2: Ask model to fix its own broken JSON ---
    try:
        fix_prompt = (
            "The text below is supposed to be a valid JSON object but failed to parse. "
            "Return ONLY the corrected raw JSON object. "
            "No markdown, no backticks, no explanation. Fix and return:\n\n" + raw
        )
        response2 = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=fix_prompt
        )
        result2 = json.loads(response2.text.strip())
        logger.info(f"Script repaired for {service['name']}")
        return result2

    except Exception as e2:
        raise ScriptGenerationError(
            f"Script generation failed after 2 attempts for {service['name']}: {e2}"
        )


============================================================
VERIFY AFTER CREATING BOTH FILES
============================================================

Test tracker (no API key needed):
python3 -c "
from services.tracker import initialize_tracker, get_next_service, get_stats, get_day_number
initialize_tracker()
svc = get_next_service()
print('Next service:', svc['name'], '|', svc['category'])
print('Day number:', get_day_number())
print('Stats:', get_stats())
print('TRACKER OK')
"

Test script generator (needs GOOGLE_AI_API_KEY in .env):
python3 -c "
from services.script_generator import generate_script
import json
svc = {
    'id': 1, 'name': 'EC2', 'full_name': 'Amazon Elastic Compute Cloud',
    'category': 'Compute', 'difficulty': 'beginner',
    'description': 'Virtual servers in the cloud',
    'use_cases': ['web hosting', 'batch processing', 'HPC'],
    'related_services': ['EBS', 'VPC', 'Auto Scaling']
}
result = generate_script(svc)
word_count = len(result['script'].split())
print(f'Word count: {word_count} (must be 130-145)')
print(f'Title: {result[\"title\"]}')
print(f'Hook: {result[\"hook\"]}')
print(f'Key points: {len(result[\"key_points\"])} (must be 5)')
print(f'Caption contains placeholder: {\"{DAY_NUMBER}\" in result[\"caption\"]}')
print(f'Caption contains Rabin Mishra: {\"Rabin Mishra\" in result[\"caption\"]}')
print('SCRIPT GENERATOR OK')
"

Both must print OK before moving to Phase 3.




PHASE 4 — Video Composer

We are inside aws-tiktok-bot/. Phases 0-3 complete.
Now create the FFmpeg video composition module — the most complex file.

============================================================
FILE: services/video_composer.py
============================================================

"""
Video Composer — FFmpeg orchestrator.
Builds 1080x1920 TikTok-compatible MP4 with:
  - Gradient background
  - Animated text overlays (AWS label, service name, key points with fade-in)
  - Owner credits (always visible at bottom)
  - ElevenLabs voiceover audio
  - Burned-in SRT subtitles (hardcoded so TikTok always shows them)
  - Optional background music at 10% volume
"""

import subprocess, logging, json
from pathlib import Path

logger = logging.getLogger(__name__)

# Verified font paths on this Ubuntu install
FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_REG  = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

# Color hex strings for FFmpeg drawtext (no # prefix)
C_ORANGE   = "FF9900"   # AWS orange
C_WHITE    = "FFFFFF"
C_GRAY     = "CCCCCC"
C_BLUE     = "88CCFF"   # portfolio link
C_DIM      = "AAAAAA"   # github/linkedin


class VideoCompositionError(Exception):
    """Raised when FFmpeg fails or output file is invalid."""
    pass


def _ffmpeg_escape(text: str) -> str:
    """
    Escape special characters for FFmpeg drawtext filter.
    FFmpeg drawtext is sensitive to: \\ ' : [ ] ,
    """
    return (str(text)
        .replace("\\", "\\\\")
        .replace("'",  "\\'")
        .replace(":",  "\\:")
        .replace("[",  "\\[")
        .replace("]",  "\\]")
        .replace(",",  "\\,")
        .replace("%",  "\\%")
    )


def _get_audio_duration(audio_path: str) -> float:
    """Get exact audio duration via ffprobe."""
    result = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", audio_path],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        raise VideoCompositionError(f"ffprobe failed on {audio_path}: {result.stderr}")
    return float(json.loads(result.stdout)["format"]["duration"])


def compose_video(
    service: dict,
    script_data: dict,
    audio_path: str,
    subtitle_path: str,
    background_path: str,
    output_path: str,
    day_number: int
) -> str:
    """
    Compose final TikTok MP4 using FFmpeg.

    Args:
        service:         AWS service dict (name, full_name, category)
        script_data:     Script dict from Gemini (title, script, key_points)
        audio_path:      Path to ElevenLabs MP3
        subtitle_path:   Path to .srt file
        background_path: Path to 1080x1920 background PNG
        output_path:     Where to save the final MP4
        day_number:      Day number in the 365-day series
    Returns:
        output_path (str)
    Raises:
        VideoCompositionError: if FFmpeg fails or output is too small
    """
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    audio_duration = _get_audio_duration(audio_path)
    video_duration = audio_duration + 2.0  # 2s buffer at end

    # Escape all text strings for FFmpeg
    svc_name  = _ffmpeg_escape(service["name"])
    svc_full  = _ffmpeg_escape(service["full_name"])
    svc_cat   = _ffmpeg_escape(service.get("category", "AWS"))
    kp_raw    = script_data.get("key_points", [])
    kp        = [_ffmpeg_escape(str(p)) for p in (kp_raw + ["", "", "", ""])[:4]]
    day_str   = _ffmpeg_escape(f"Day {day_number}/365")

    # Subtitle path must be absolute; escape colons for FFmpeg on Linux
    sub_abs = str(Path(subtitle_path).resolve())
    sub_esc = sub_abs.replace("\\", "/").replace(":", "\\:")

    # Check for optional background music
    music_path = Path("assets/music/background.mp3")
    has_music  = music_path.exists()

    # ============================================================
    # FILTER COMPLEX — built section by section, joined with ;
    # ============================================================
    f = []  # filter parts list

    # 1. Scale background image to exact TikTok resolution
    f.append("[0:v]scale=1080:1920,setsar=1[bg]")

    # 2. AWS label — top left, AWS orange, small
    f.append(
        f"[bg]drawtext="
        f"fontfile='{FONT_BOLD}':"
        f"text='AWS':"
        f"fontsize=32:"
        f"fontcolor={C_ORANGE}:"
        f"x=54:y=120[v1]"
    )

    # 3. Service name — large, centered, fades in at t=0.5s over 1 second
    f.append(
        f"[v1]drawtext="
        f"fontfile='{FONT_BOLD}':"
        f"text='{svc_name}':"
        f"fontsize=88:"
        f"fontcolor={C_WHITE}:"
        f"x=(w-text_w)/2:y=200:"
        f"alpha='if(lt(t,0.5),0,if(lt(t,1.5),(t-0.5)/1,1))'[v2]"
    )

    # 4. Full service name — smaller subtitle below service name
    f.append(
        f"[v2]drawtext="
        f"fontfile='{FONT_REG}':"
        f"text='{svc_full}':"
        f"fontsize=32:"
        f"fontcolor={C_GRAY}:"
        f"x=(w-text_w)/2:y=320[v3]"
    )

    # 5. Category label — left-aligned, AWS orange
    f.append(
        f"[v3]drawtext="
        f"fontfile='{FONT_BOLD}':"
        f"text='▸ {svc_cat}':"
        f"fontsize=28:"
        f"fontcolor={C_ORANGE}:"
        f"x=54:y=390[v4]"
    )

    # 6. Orange divider bar under category
    f.append(
        f"[v4]drawbox="
        f"x=54:y=440:w=200:h=3:"
        f"color={C_ORANGE}@1.0:t=fill[v5]"
    )

    # 7. Key points — staggered fade-in every 10 seconds
    kp_y      = [520, 640, 760, 880]
    kp_starts = [8, 18, 28, 38]
    current   = "v5"

    for i, (kp_text, y, t_start) in enumerate(zip(kp, kp_y, kp_starts)):
        if not kp_text:
            continue
        nxt = f"v{6 + i}"
        fade = f"if(lt(t,{t_start}),0,if(lt(t,{t_start}+1),(t-{t_start})/1,1))"
        f.append(
            f"[{current}]drawtext="
            f"fontfile='{FONT_BOLD}':"
            f"text='▸ {kp_text}':"
            f"fontsize=36:"
            f"fontcolor={C_WHITE}:"
            f"x=54:y={y}:"
            f"alpha='{fade}'[{nxt}]"
        )
        current = nxt

    # 8. Day counter — bottom section, always visible
    f.append(
        f"[{current}]drawtext="
        f"fontfile='{FONT_BOLD}':"
        f"text='{day_str}':"
        f"fontsize=28:"
        f"fontcolor={C_ORANGE}:"
        f"x=54:y=1680[va]"
    )

    # 9. Owner name
    f.append(
        f"[va]drawtext="
        f"fontfile='{FONT_BOLD}':"
        f"text='Rabin Mishra':"
        f"fontsize=32:"
        f"fontcolor={C_WHITE}:"
        f"x=54:y=1740[vb]"
    )

    # 10. Portfolio URL
    f.append(
        f"[vb]drawtext="
        f"fontfile='{FONT_REG}':"
        f"text='rabinmishra.com.np':"
        f"fontsize=26:"
        f"fontcolor={C_BLUE}:"
        f"x=54:y=1790[vc]"
    )

    # 11. GitHub + LinkedIn (smaller, dimmed)
    social_text = _ffmpeg_escape("github.com/Rabin-Mishra  |  linkedin.com/in/rabin-mishra-3782ba214/")
    f.append(
        f"[vc]drawtext="
        f"fontfile='{FONT_REG}':"
        f"text='{social_text}':"
        f"fontsize=20:"
        f"fontcolor={C_DIM}:"
        f"x=54:y=1845[vd]"
    )

    # 12. Burned-in subtitles — white text, black outline, aligned bottom center
    subtitle_style = (
        "FontName=Liberation Sans,"
        "FontSize=20,"
        "PrimaryColour=&HFFFFFF,"
        "OutlineColour=&H000000,"
        "Outline=3,"
        "Shadow=1,"
        "Alignment=2,"
        "MarginV=100"
    )
    f.append(
        f"[vd]subtitles='{sub_esc}':"
        f"force_style='{subtitle_style}'[video_out]"
    )

    # 13. Audio: mix voiceover + optional background music
    if has_music:
        f.append("[1:a][2:a]amix=inputs=2:weights=1 0.1:duration=first[audio_out]")

    filter_complex = ";\n".join(f)

    # ============================================================
    # BUILD FFMPEG COMMAND
    # ============================================================
    cmd = [
        "ffmpeg", "-y",
        "-loop", "1", "-i", str(background_path),
        "-i", str(audio_path),
    ]
    if has_music:
        cmd += ["-i", str(music_path)]

    cmd += [
        "-filter_complex", filter_complex,
        "-map", "[video_out]",
        "-map", "[audio_out]" if has_music else "1:a",
        "-c:v",    "libx264",
        "-preset", "fast",
        "-crf",    "23",
        "-c:a",    "aac",
        "-b:a",    "192k",
        "-ar",     "44100",
        "-t",      str(video_duration),
        "-pix_fmt","yuv420p",
        str(output_path)
    ]

    logger.debug(f"FFmpeg command:\n{' '.join(cmd)}")
    logger.debug(f"Filter complex:\n{filter_complex}")

    result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)

    # Always log FFmpeg stderr at DEBUG level (essential for troubleshooting)
    if result.stderr:
        logger.debug(f"FFmpeg stderr:\n{result.stderr}")

    if result.returncode != 0:
        # Log last 3000 chars of stderr (most useful part is at the end)
        logger.error(f"FFmpeg FAILED (code {result.returncode}):\n{result.stderr[-3000:]}")
        raise VideoCompositionError(
            f"FFmpeg returned code {result.returncode}. "
            f"Check logs/pipeline.log for full stderr."
        )

    out = Path(output_path)
    if not out.exists() or out.stat().st_size < 1_000_000:
        raise VideoCompositionError(
            f"Output file missing or suspiciously small (<1MB): {output_path}"
        )

    size_mb = out.stat().st_size / 1_000_000
    logger.info(f"Video composed: {output_path} | {size_mb:.1f}MB | {video_duration:.1f}s")
    return str(output_path)


============================================================
VERIFY
============================================================

# This test requires /tmp/test_voice.mp3, /tmp/test_subs.srt, /tmp/test_bg.png
# from Phase 3 verification — run Phase 3 verify commands first if needed.

python3 -c "
from services.video_composer import compose_video
from pathlib import Path

svc = {'name': 'EC2', 'full_name': 'Amazon Elastic Compute Cloud', 'category': 'Compute'}
script = {
    'title': 'EC2 Explained',
    'key_points': ['Virtual servers on demand', 'Scale instantly up or down', 'Pay per second billing', 'Multiple instance types available']
}

out = compose_video(
    service=svc,
    script_data=script,
    audio_path='/tmp/test_voice.mp3',
    subtitle_path='/tmp/test_subs.srt',
    background_path='/tmp/test_bg.png',
    output_path='/tmp/test_video.mp4',
    day_number=1
)
size = Path(out).stat().st_size / 1_000_000
print(f'Video: {out} | {size:.1f}MB')
assert size > 1.0, 'Video too small'
print('VIDEO COMPOSER OK')
"

# Watch the video to verify it looks correct:
ffplay /tmp/test_video.mp4

You must WATCH the video and confirm:
- Service name appears large and centered at top
- Key points fade in one by one
- Subtitles appear at bottom
- Rabin Mishra credit visible at very bottom
- Audio (voiceover) plays clearly

PHASE 5 — TikTok Uploader + Tracker Wire-up
We are inside aws-tiktok-bot/. Phases 0-4 complete.
Now create the TikTok Playwright uploader.

============================================================
FILE: services/uploader.py
============================================================

"""
TikTok Auto-Uploader — Playwright browser automation via sessionid cookie.
No official API required. Session cookie persists ~60 days.

IMPORTANT: TikTok changes CSS selectors frequently.
Every selector interaction is wrapped in try/except with multiple fallback selectors.
On any failure: screenshot is saved to logs/ and function returns False gracefully.
Caller (main.py) always falls back to manual upload instructions if this returns False.
"""

import os, asyncio, logging
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)

TIKTOK_UPLOAD_URL = "https://www.tiktok.com/upload"
TIKTOK_PROFILE    = "https://www.tiktok.com/@......rabinnnn"


def save_locally(video_path: str, caption: str, service_name: str) -> dict:
    """
    Save caption file locally and print manual upload instructions.
    Used as fallback when auto-upload fails or is not configured.

    Args:
        video_path:   Path to the final MP4
        caption:      Full TikTok caption string
        service_name: Short AWS service name for filename
    Returns:
        dict with video, caption_file, status keys
    """
    date_str     = datetime.now().strftime("%Y%m%d")
    caption_path = str(Path(video_path).parent / f"{date_str}_{service_name}_caption.txt")
    Path(caption_path).write_text(caption, encoding="utf-8")

    logger.info(f"Video ready: {video_path}")
    logger.info(f"Caption saved: {caption_path}")

    print("\n" + "=" * 60)
    print("📱 MANUAL UPLOAD INSTRUCTIONS")
    print(f"   1. Open: https://www.tiktok.com/@......rabinnnn")
    print(f"   2. Click Upload")
    print(f"   3. Select file: {video_path}")
    print(f"   4. Paste caption from: {caption_path}")
    print(f"   5. Click Post")
    print("=" * 60 + "\n")

    return {"video": video_path, "caption_file": caption_path, "status": "ready_for_manual_upload"}


async def upload_to_tiktok(video_path: str, caption: str) -> bool:
    """
    Auto-upload video to TikTok using Playwright and sessionid cookie.

    Args:
        video_path: Absolute path to final MP4 file
        caption:    Full caption string (max 2200 chars for TikTok)
    Returns:
        True if upload confirmed, False if any step failed
    """
    session_id = os.getenv("TIKTOK_SESSION_ID")
    if not session_id:
        logger.error(
            "TIKTOK_SESSION_ID not in .env. "
            "Get it: Firefox → F12 → Storage → Cookies → tiktok.com → sessionid → Value"
        )
        return False

    from playwright.async_api import async_playwright

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=False,  # Headed so you can watch and debug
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

        # Inject TikTok session cookie — authenticates without username/password
        await context.add_cookies([{
            "name":   "sessionid",
            "value":  session_id,
            "domain": ".tiktok.com",
            "path":   "/"
        }])

        page = await context.new_page()

        def _screenshot(label: str):
            """Save debug screenshot (fire-and-forget, non-blocking)."""
            ts   = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = f"logs/{label}_{ts}.png"
            Path("logs").mkdir(exist_ok=True)
            return path

        try:
            # ---- STEP 1: Navigate to upload page ----
            logger.info("Navigating to TikTok upload page...")
            await page.goto(TIKTOK_UPLOAD_URL, timeout=30000)
            await asyncio.sleep(3)  # human-like pause after page load

            # Verify we are logged in — check for upload UI
            current_url = page.url
            if "login" in current_url.lower():
                logger.error(
                    "TikTok redirected to login page — session expired! "
                    "Refresh TIKTOK_SESSION_ID: F12 → Storage → Cookies → tiktok.com → sessionid"
                )
                await page.screenshot(path=_screenshot("session_expired"))
                return False

            # ---- STEP 2: Find and use file input ----
            logger.info("Looking for file upload input...")
            await page.wait_for_selector('input[type="file"]', timeout=15000)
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

            for sel in detection_selectors:
                try:
                    await page.wait_for_selector(sel, timeout=120000)
                    processing_done = True
                    logger.info(f"Processing complete. Detected via: {sel}")
                    break
                except Exception:
                    continue

            if not processing_done:
                logger.warning("Could not detect processing complete signal. Waiting 90s anyway...")
                await asyncio.sleep(90)

            await asyncio.sleep(2)

            # ---- STEP 4: Fill in caption ----
            logger.info("Filling caption...")
            caption_selectors = [
                '[data-text="true"]',
                '.public-DraftEditor-content',
                '[contenteditable="true"]',
                'div.DraftEditor-editorContainer [contenteditable]',
                'div[class*="caption"] [contenteditable]',
            ]
            caption_filled = False
            for sel in caption_selectors:
                try:
                    elem = await page.wait_for_selector(sel, timeout=5000)
                    await elem.click()
                    await asyncio.sleep(0.5)
                    await page.keyboard.press("Control+a")
                    await asyncio.sleep(0.3)
                    # Type in chunks to avoid timeout on long captions
                    cap_truncated = caption[:2200]
                    await page.keyboard.type(cap_truncated, delay=8)
                    caption_filled = True
                    logger.info(f"Caption filled ({len(cap_truncated)} chars)")
                    break
                except Exception:
                    continue

            if not caption_filled:
                logger.warning("Caption could not be filled automatically — you may need to paste manually")
                await page.screenshot(path=_screenshot("caption_failed"))

            await asyncio.sleep(2)

            # ---- STEP 5: Click Post ----
            logger.info("Clicking Post button...")
            post_selectors = [
                'button:has-text("Post")',
                'button[data-e2e="post-button"]',
                'button[class*="post-btn"]',
                '[class*="submit"] button',
                'button:has-text("Upload")',
            ]
            posted = False
            for sel in post_selectors:
                try:
                    await page.click(sel, timeout=5000)
                    posted = True
                    logger.info("Post button clicked!")
                    break
                except Exception:
                    continue

            if not posted:
                ss = _screenshot("post_button_not_found")
                await page.screenshot(path=ss)
                logger.error(f"Could not find Post button. Screenshot: {ss}")
                return False

            # ---- STEP 6: Confirm upload ----
            await asyncio.sleep(5)
            ss = _screenshot("upload_success")
            await page.screenshot(path=ss)
            logger.info(f"Upload screenshot: {ss}")
            logger.info("TikTok upload completed successfully!")
            return True

        except Exception as e:
            logger.error(f"TikTok upload error: {e}")
            try:
                ss = _screenshot("upload_error")
                await page.screenshot(path=ss)
                logger.error(f"Error screenshot: {ss}")
            except Exception:
                pass

            if any(kw in str(e).lower() for kw in ["session", "login", "auth"]):
                logger.error(
                    "Likely session expiry. "
                    "Refresh: F12 → Storage → Cookies → tiktok.com → sessionid → copy Value → paste in .env"
                )
            return False

        finally:
            await browser.close()


============================================================
VERIFY
============================================================

# Test save_locally (no API needed):
python3 -c "
from services.uploader import save_locally
result = save_locally('/tmp/test_video.mp4', 'Test caption #AWS', 'EC2')
print(result)
assert result['status'] == 'ready_for_manual_upload'
print('SAVE LOCALLY OK')
"

# Test Playwright TikTok upload (needs TIKTOK_SESSION_ID in .env):
# This will open a real browser window — watch it upload
python3 -c "
import asyncio
from services.uploader import upload_to_tiktok
result = asyncio.run(upload_to_tiktok('/tmp/test_video.mp4', 'Test AWS video #AWS #TechTok'))
print(f'Upload result: {result}')
print('If False: check logs/ for screenshots to debug')
"