# AWS TikTok Bot: Automated AWS Explainer Videos

> A Python pipeline that turns one AWS service a day into a 55-second vertical explainer video
> (script, voiceover, subtitles, animated layout) and uploads it to TikTok, with no manual editing.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FFmpeg](https://img.shields.io/badge/FFmpeg-6.1-007808?logo=ffmpeg&logoColor=white)
![Gemini](https://img.shields.io/badge/Google%20Gemini-2.5%20Flash-4285F4?logo=googlegemini&logoColor=white)
![ElevenLabs](https://img.shields.io/badge/ElevenLabs-TTS-000000)
![Playwright](https://img.shields.io/badge/Playwright-Chromium-2EAD33?logo=playwright&logoColor=white)
![Status](https://img.shields.io/badge/status-experimental%20%C2%B7%20paused-orange)

**Status:** working prototype, currently paused. The full pipeline has produced and published
**one video so far**:
[Amazon Lightsail, 25 June 2026 (54 s)](https://www.tiktok.com/@......rabinnnn/video/7655186307697642760).
The series is paused while the issues listed under [Known issues](#known-issues) are fixed.

<!-- Add a screenshot or GIF of the real published video here, e.g. docs/images/lightsail-demo.png -->
<p align="center">
  <img src="docs/images/lightsail-demo.png" alt="Frame from the published Lightsail video" width="300">
</p>

---

## Table of contents
- [What it does](#what-it-does)
- [Architecture](#architecture)
- [How a daily run works](#how-a-daily-run-works)
- [Components](#components)
- [Video layout](#video-layout)
- [Upload automation](#upload-automation)
- [Progress tracking](#progress-tracking)
- [Project structure](#project-structure)
- [Getting started](#getting-started)
- [Configuration](#configuration)
- [Running it on a schedule](#running-it-on-a-schedule)
- [Troubleshooting](#troubleshooting)
- [Known issues](#known-issues)
- [Roadmap](#roadmap)
- [What I learned](#what-i-learned)
- [How this was built](#how-this-was-built)
- [Credits and disclaimer](#credits-and-disclaimer)

---

## What it does

Each day the bot:

1. **Picks the next AWS service** from a 375-entry catalogue grouped into 14 categories (Compute, Storage, Security, ML/AI and others).
2. **Writes a script** with Google Gemini 2.5 Flash: a hook, a plain-English explanation, two use cases, one architecture or pricing insight, and a call to action, returned as structured JSON (title, script, key points, hashtags, caption).
3. **Records a voiceover** with ElevenLabs text-to-speech and measures its exact length with `ffprobe`.
4. **Generates subtitles** (`.srt`) timed to the length of the voiceover.
5. **Draws a background** with Pillow: a gradient in the category's colour, a grid, a watermark and a category badge.
6. **Composes the video** with a single FFmpeg `filter_complex`: service icon, animated title, key points that fade in one by one, burned-in subtitles, credits and optional background music.
7. **Uploads it to TikTok** by driving TikTok Studio in headless Chromium (Playwright). If the upload fails, it saves the video and caption locally with manual upload instructions.
8. **Records progress** in `logs/progress.json`, so the next run continues with the next service.

---

## Architecture

![Architecture diagram](docs/architecture.svg)

> The editable source is [`docs/architecture.drawio`](docs/architecture.drawio). Open it at
> [app.diagrams.net](https://app.diagrams.net) (File → Open from → Device) or with the draw.io
> VS Code extension.

---

## How a daily run works

```mermaid
sequenceDiagram
    autonumber
    participant S as Scheduler (main.py)
    participant T as Tracker
    participant G as Gemini API
    participant E as ElevenLabs API
    participant L as Local generators
    participant F as FFmpeg
    participant U as Uploader (Playwright)
    participant K as TikTok Studio

    S->>T: get_next_service()
    T-->>S: service dict + day number
    S->>G: prompt (service facts, word budget, JSON schema)
    G-->>S: script JSON (title, script, key_points, caption)
    S->>E: script text
    E-->>S: MP3 stream
    S->>L: SRT subtitles (timed to audio length)
    S->>L: 1080×1920 background PNG
    S->>F: background + audio + SRT + icon (+ music)
    F-->>S: final MP4
    S->>U: MP4 + caption (Day N filled in)
    U->>K: inject sessionid cookie, upload, fill caption, click Post
    alt upload confirmed
        K-->>U: "Video published" / redirect
        U-->>S: True
    else any step fails
        U-->>S: False (debug screenshot saved)
        S->>S: save MP4 + caption.txt, print manual steps
    end
    S->>T: mark_completed() or mark_failed()
```

---

## Components

| Step | Module | What it does | Built with |
|---|---|---|---|
| — | `main.py` | Orchestrates the run, sets up rotating logs, runs once at start and then daily at `UPLOAD_TIME` | `schedule`, `logging` |
| — | `services/aws_services_list.py` | 375 AWS services with name, full name, category, difficulty, description, use cases and related services | Python data (generated by `scratch/generate_services.py`) |
| — | `services/tracker.py` | Picks the next service, records completions and failures, computes stats | JSON with `fcntl` locks and atomic rename |
| 1 | `services/script_generator.py` | Prompts Gemini for a 130–145-word script as JSON; retries once on quota errors and asks the model to repair invalid JSON | `google-genai` |
| 2 | `services/voiceover.py` | Text-to-speech (Adam voice, `eleven_multilingual_v2`); returns the file path and exact duration | `elevenlabs`, `ffprobe` |
| 3 | `services/subtitle_generator.py` | Splits the script into 6-word chunks, spreads them evenly over the audio, upper case, two lines | Python |
| 4 | `services/background_generator.py` | Category-coloured gradient, grid, watermark and category pill | Pillow |
| 5 | `services/video_composer.py` | Builds the FFmpeg filter graph: text overlays with fade and slide expressions, icon overlay, subtitles, audio mix | FFmpeg (`libx264`, AAC) |
| 6 | `services/uploader.py` | Logs in with the session cookie, uploads, fills the caption, waits for TikTok's content check, clicks Post, handles dialogs, takes debug screenshots | Playwright (Chromium) |
| — | `services/aws_icons_map.json` | Maps each service to its icon in `awslabs/aws-icons-for-plantuml`; icons are downloaded once and cached in `assets/icons/` | `requests` |
| — | `test_pipeline.py` | Tests each module separately; tests that need API keys are skipped when the keys are missing | Python |

---

## Video layout

![Video frame layout](docs/frame-layout.svg)

| Time | What appears on screen |
|---|---|
| 0–1.5 s | Background, AWS label, category badge; the icon fades in and the service name slides down |
| 8 s | Key point 1 slides in |
| 18 s | Key point 2 |
| 28 s | Key point 3 |
| 38 s | Key point 4 |
| Whole video | Day counter, credits, burned-in subtitles |
| End | 2 s buffer after the voiceover |

Encoding: H.264 (`-preset fast -crf 23`), `yuv420p`, AAC 192 kbps at 44.1 kHz. Background music,
if `assets/music/background.mp3` exists, is mixed at 10 % under the voice.

---

## Upload automation

TikTok Studio changes its page structure often, so every step tries several selectors and saves a
screenshot to `logs/` when it fails.

```mermaid
flowchart TD
    A([Start upload]) --> B{TIKTOK_SESSION_ID set?}
    B -- no --> X[Return False]
    B -- yes --> C[Launch headless Chromium<br/>inject sessionid cookie]
    C --> D[Open /tiktokstudio/upload]
    D --> E{Redirected to login?}
    E -- yes --> X1[Screenshot: session_expired<br/>return False]
    E -- no --> F[Set file input to MP4]
    F --> G[Wait up to 120 s for processing<br/>preview or editor appears]
    G --> H["Fill caption<br/>fill(), then click-and-type fallback"]
    H --> I["Wait for Checking in progress<br/>to disappear, up to 5 min"]
    I --> J["Click Post<br/>footer button, not the sidebar Posts link"]
    J --> K{Dialog?}
    K -- "Are you sure you want to exit?" --> K1[Click Cancel, click Post again] --> K
    K -- "Continue to post?" --> K2[Click Post now] --> K
    K -- none --> L{Confirmation text<br/>or redirect within 90 s?}
    L -- yes --> M([Screenshot: upload_success<br/>return True])
    L -- no --> M
    X --> Z[main.py: save locally +<br/>manual upload instructions]
    X1 --> Z
```

> Note: as the diagram shows, the uploader currently returns `True` even when no confirmation
> was detected. See [Known issues](#known-issues).

---

## Progress tracking

`logs/progress.json` is the bot's only state. Writes go to a temporary file first and are then
renamed, so a crash cannot leave a half-written file.

```mermaid
stateDiagram-v2
    [*] --> Initialized: initialize_tracker()
    Initialized --> Running: get_next_service()
    Running --> Completed: video created
    Running --> Failed: exception in any step
    Completed --> Running: next day (day + 1, streak + 1)
    Failed --> Running: next day, same service retried (streak reset)
    Completed --> [*]: all services done
```

```json
{
  "total_services": 375,
  "completed": [{ "name": "Lightsail", "video_path": "output/videos/20260625_Lightsail.mp4", "completed_at": "..." }],
  "failed":    [{ "name": "EC2", "error": "...", "failed_at": "..." }],
  "current_day": 2,
  "last_run": "2026-06-25T10:17:47",
  "stats": { "total_videos_created": 1, "total_uploaded": 0, "streak": 1 }
}
```

---

## Project structure

```text
TikTok-Automation/
├── README.md
├── docs/
│   ├── architecture.drawio        # editable diagram (draw.io / diagrams.net)
│   ├── architecture.svg           # rendered diagram used above
│   ├── frame-layout.svg
│   └── images/                    # screenshots for this README
└── aws-tiktok-bot/
    ├── main.py                    # orchestrator + scheduler
    ├── test_pipeline.py           # module-by-module tests
    ├── requirements.txt
    ├── .env.example
    ├── services/
    │   ├── aws_services_list.py   # 375-service catalogue
    │   ├── aws_icons_map.json     # service → icon URL
    │   ├── tracker.py
    │   ├── script_generator.py
    │   ├── voiceover.py
    │   ├── subtitle_generator.py
    │   ├── background_generator.py
    │   ├── video_composer.py
    │   └── uploader.py
    ├── assets/
    │   ├── icons/                 # downloaded icon cache
    │   ├── music/                 # optional background.mp3
    │   ├── backgrounds/
    │   └── fonts/
    ├── output/                    # generated, git-ignored
    │   ├── audio/  subtitles/  frames/  videos/
    └── logs/                      # pipeline.log, progress.json, debug screenshots
```

---

## Getting started

### Prerequisites

| Requirement | Tested with |
|---|---|
| Linux (uses `fcntl`; macOS should work, Windows will not) | Ubuntu 24.04 |
| Python | 3.12 |
| FFmpeg and ffprobe, built with `libass` (needed for subtitles) | 6.1.1 |
| Liberation Sans fonts | `fonts-liberation` package |
| Google AI Studio API key | Gemini 2.5 Flash |
| ElevenLabs API key | — |
| A TikTok account and its `sessionid` cookie | — |

### Install

```bash
git clone https://github.com/Rabin-Mishra/TikTok-Automation.git
cd TikTok-Automation/aws-tiktok-bot

sudo apt install ffmpeg fonts-liberation
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
playwright install --with-deps chromium

cp .env.example .env   # then fill in your keys
```

### Test each module

```bash
python3 test_pipeline.py
```

Tests that need an API key are skipped if the key is missing, so you can check the local
modules (catalogue, tracker, subtitles, background) without any accounts.

### Run once

```bash
python3 main.py
```

This produces today's video immediately, then keeps running and repeats every day at `UPLOAD_TIME`.
Output goes to `output/videos/`, logs to `logs/pipeline.log`.

---

## Configuration

All settings live in `aws-tiktok-bot/.env`:

| Variable | Purpose |
|---|---|
| `GOOGLE_AI_API_KEY` | Gemini key from [Google AI Studio](https://aistudio.google.com/app/apikey) |
| `ELEVENLABS_API_KEY` | ElevenLabs key |
| `TIKTOK_SESSION_ID` | Value of the `sessionid` cookie for tiktok.com (browser DevTools → Storage → Cookies). Expires periodically. |
| `TIKTOK_USERNAME` | TikTok handle, without the `@` |
| `UPLOAD_TIME` | Daily run time, `HH:MM`, in the machine's local time |
| `TIMEZONE` | Informational only at the moment; the scheduler uses the system clock |

> `TIKTOK_SESSION_ID` gives full access to your TikTok account. Never commit `.env`, and refresh
> the cookie if you think it has leaked.

---

## Running it on a schedule

`main.py` contains its own scheduler loop, so it has to stay running.

**Quick option (survives closing the terminal, not a reboot):**

```bash
nohup python3 main.py > logs/daemon.log 2>&1 &
tail -f logs/pipeline.log      # follow progress
pkill -f "python3 main.py"     # stop
```

**Start on boot with cron:**

```cron
@reboot cd /path/to/TikTok-Automation/aws-tiktok-bot && .venv/bin/python main.py >> logs/daemon.log 2>&1
```

Because `main.py` also runs the pipeline as soon as it starts, every restart produces an extra
video. See the roadmap item on systemd timers.

---

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `session_expired_*.png` in `logs/` | The `sessionid` cookie expired | Copy a fresh `sessionid` into `.env` |
| `post_button_not_found_*.png` | TikTok changed the page | Open the screenshot, update the selectors in `uploader.py` |
| `FFmpeg returned code 1` | Missing font, FFmpeg built without `libass`, or a character the escaping doesn't handle | Read the last lines of FFmpeg's stderr in `logs/pipeline.log` |
| `Gemini quota hit` | Free-tier rate limit | The script waits 60 s and retries once; otherwise run again later |
| Boxes (□) instead of bullets in the video | The font lacks the `▸` glyph | See Known issues |

---

## Known issues

These are open and the reason the series is paused. They are listed here deliberately.

- **False upload success.** `upload_to_tiktok()` returns `True` even when no confirmation was
  detected. Several "upload_success" screenshots from the first run actually show the
  *"Are you sure you want to exit?"* dialog.
- **Caption prefixed with the file name.** TikTok pre-fills the caption with the file name, and
  the caption is typed after it (the published post begins `20260625_LightsailAWS Lightsail…`).
- **Missing glyph.** Liberation Sans has no `▸` (U+25B8), so the category label and key points
  render with an empty box in front.
- **Overlapping layout.** Subtitles (MarginV 120) overlap the credits block, the service-name
  watermark runs into the fourth key point, and the bottom of the frame sits under TikTok's own
  caption overlay.
- **Subtitle timing is approximate.** Chunks are spread evenly over the audio rather than aligned
  to the speech, so they drift on long words and pauses.
- **Series counter.** The catalogue has 375 services but the video says "Day N/365", and after
  the last service the tracker does not actually restart.
- **Progress counts unpublished videos.** A video is marked completed even when the upload failed,
  and `total_uploaded` is never incremented.
- **Outdated catalogue entries.** Some services in the catalogue have since been retired, closed to
  new customers or renamed by AWS, which matters for an educational series.

---

## Roadmap

- [ ] Fix the issues above (correct return value, clear the caption field first, safe-zone layout, `•` bullets)
- [ ] Word-level subtitle timing from ElevenLabs' timestamped speech endpoint
- [ ] Gemini structured output (`response_mime_type="application/json"` with a schema) instead of JSON repair
- [ ] Move owner details and paths into one `config.py`
- [ ] Replace the `while True` loop with a one-shot run triggered by a systemd timer, and add a Dockerfile
- [ ] Unit tests with `pytest` and a GitHub Actions workflow (ruff + pytest)
- [ ] Review the catalogue against current AWS service status
- [ ] Evaluate TikTok's official Content Posting API instead of browser automation
- [ ] Label posts as AI-generated (script and voice are generated)

---

## What I learned

- **FFmpeg filter graphs.** Chaining about 15 `drawtext`, `overlay` and `subtitles` filters,
  escaping user text for `drawtext`, and animating position and opacity with expressions such as
  `if(lt(t,8),0,(t-8)/1)`.
- **LLM output as an API contract.** A prompt with a word budget and a JSON schema, plus fallbacks
  for code fences, quota errors and invalid JSON.
- **Browser automation against a moving target.** Layered selectors, dialog handling, screenshots
  on every failure, and the lesson that "no exception" is not the same as "success".
- **Crash-safe state.** Atomic writes and file locks for a single JSON state file.

---

## How this was built

I built this with AI-assisted development, working through the system phase by phase
(skeleton → catalogue → tracker and script generator → voiceover and subtitles → video composer →
uploader → orchestration). I tested and debugged each phase against the real services; the
screenshots and fixes in the uploader came from that process. The phase prompts I used are kept in
[`docs/BUILD_PROMPTS.md`](docs/BUILD_PROMPTS.md).

---

## Credits and disclaimer

- Service icons: [awslabs/aws-icons-for-plantuml](https://github.com/awslabs/aws-icons-for-plantuml)
- Text-to-speech: [ElevenLabs](https://elevenlabs.io) · Script generation: [Google Gemini](https://ai.google.dev)

This is a personal educational project. It is not affiliated with or endorsed by Amazon Web
Services or TikTok. AWS and the AWS service names are trademarks of Amazon.com, Inc. Automating a
TikTok account through its web interface may conflict with TikTok's terms of service; use it on your
own account and at your own risk.

---

**Rabin Mishra** · [rabinmishra.com.np](https://rabinmishra.com.np) ·
[LinkedIn](https://www.linkedin.com/in/er-rabin-mishra-3782ba214/) ·
[GitHub](https://github.com/Rabin-Mishra) ·
[TikTok](https://www.tiktok.com/@......rabinnnn)
