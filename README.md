# AWS TikTok Bot: Automated AWS Explainer Videos

> A Python pipeline that turns one AWS service a day into a 55-second vertical explainer video
> (script, voiceover, subtitles, animated layout) and uploads it to TikTok, with no manual editing.

[![CI](https://github.com/Rabin-Mishra/TikTok-Automation/actions/workflows/ci.yml/badge.svg)](https://github.com/Rabin-Mishra/TikTok-Automation/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FFmpeg](https://img.shields.io/badge/FFmpeg-6.1-007808?logo=ffmpeg&logoColor=white)
![Gemini](https://img.shields.io/badge/Google%20Gemini-2.5%20Flash-4285F4?logo=googlegemini&logoColor=white)
![ElevenLabs](https://img.shields.io/badge/ElevenLabs-TTS-000000)
![Playwright](https://img.shields.io/badge/Playwright-Chromium-2EAD33?logo=playwright&logoColor=white)
![Status](https://img.shields.io/badge/status-experimental%20%C2%B7%20paused-orange)
![License](https://img.shields.io/badge/license-MIT-blue)

**Status:** working prototype, currently paused. The full pipeline has produced and published
**one video so far**:
[Amazon Lightsail, 25 June 2026 (54 s)](https://www.tiktok.com/@......rabinnnn/video/7655186307697642760).
The problems found in that first run have been fixed in code and checked offline (tests and a local
test render). The uploader changes have not yet been tried against TikTok itself, so the series stays
paused until a test post confirms them. See [Known issues](#known-issues).

<!-- Replace with a frame from the real published video once docs/images/lightsail-demo.png exists -->
<p align="center">
  <img src="docs/images/sample-frame.png" alt="Offline test render of the current layout (EC2, sine-wave audio, placeholder key points), not a frame from a published video" width="300">
</p>
<p align="center"><sub>Offline test render of the current layout at 20 s (not a published video).</sub></p>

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
- [Tests and CI](#tests-and-ci)
- [Troubleshooting](#troubleshooting)
- [Known issues](#known-issues)
- [Roadmap](#roadmap)
- [What I learned](#what-i-learned)
- [How this was built](#how-this-was-built)
- [Credits and disclaimer](#credits-and-disclaimer)

---

## What it does

Each run, the bot:

1. **Picks the next AWS service** from a 375-entry catalogue grouped into 14 categories (Compute, Storage, Security, ML/AI and others). The series is as long as the catalogue, so videos say "Day N/375".
2. **Writes a script** with Google Gemini 2.5 Flash: a hook, a plain-English explanation, two use cases, one architecture or pricing insight, and a call to action, returned as structured JSON (title, script, key points, hashtags, caption).
3. **Records a voiceover** with ElevenLabs text-to-speech and measures its exact length with `ffprobe`.
4. **Generates subtitles** (`.srt`) timed to the length of the voiceover.
5. **Draws a background** with Pillow: a gradient in the category's colour, a grid, a watermark and a category badge.
6. **Composes the video** with a single FFmpeg `filter_complex`: service icon, animated title, key points that fade in one by one, burned-in subtitles, credits and optional background music, all kept inside TikTok's safe area.
7. **Uploads it to TikTok** by driving TikTok Studio in headless Chromium (Playwright). If TikTok does not confirm the post, or any step fails, it saves the video and caption locally with manual upload instructions.
8. **Records progress** in `logs/progress.json`, including whether the upload was confirmed, so the next run continues with the next service.

By default `main.py` does one run and exits; a systemd timer (or cron) starts it once a day.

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
    participant S as main.py --once (systemd timer)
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
    U->>K: inject sessionid cookie, upload, clear and fill caption, click Post
    alt upload confirmed
        K-->>U: confirmation text or redirect
        U-->>S: True
    else not confirmed, or any step fails
        U-->>S: False (debug screenshot saved)
        S->>S: save MP4 + caption.txt, print manual steps
    end
    S->>T: mark_completed(uploaded=True/False)
    Note over S,T: if any step raises instead: mark_failed(), same service retried next run
```

---

## Components

| Step | Module | What it does | Built with |
|---|---|---|---|
| — | `main.py` | Orchestrates a run and sets up rotating logs. `--once` (default) runs the pipeline one time and exits; `--daemon` runs now and then daily at `UPLOAD_TIME` | `argparse`, `schedule`, `logging` |
| — | `config.py` | Owner details (name, handle, links), font paths and `SERIES_LENGTH` (the number of services in the catalogue), shared by every module | Python |
| — | `services/aws_services_list.py` | 375 AWS services with name, full name, category, difficulty, description, use cases and related services | Python data (generated by `scripts/generate_services.py`) |
| — | `services/tracker.py` | Picks the next service, records completions (with an `uploaded` flag) and failures, computes stats, and archives the progress file and restarts when the series is complete | JSON with `fcntl` locks and atomic rename |
| 1 | `services/script_generator.py` | Prompts Gemini for a 130–145-word script as JSON; retries once on quota errors and asks the model to repair invalid JSON | `google-genai` |
| 2 | `services/voiceover.py` | Text-to-speech (Adam voice, `eleven_multilingual_v2`); returns the file path and exact duration | `elevenlabs`, `ffprobe` |
| 3 | `services/subtitle_generator.py` | Splits the script into 6-word chunks, spreads them evenly over the audio, upper case, two lines | Python |
| 4 | `services/background_generator.py` | Category-coloured gradient, grid, watermark (between subtitles and credits) and category pill | Pillow |
| 5 | `services/video_composer.py` | Builds the FFmpeg filter graph: text overlays with fade and slide expressions, icon overlay, subtitles, audio mix; measures text with Pillow so titles and key points stay inside the safe area | FFmpeg (`libx264`, AAC), Pillow |
| 6 | `services/uploader.py` | Logs in with the session cookie, uploads, clears TikTok's pre-filled caption and fills it, waits for TikTok's content check, clicks Post, handles dialogs, returns `True` only when TikTok confirms the post, takes debug screenshots | Playwright (Chromium) |
| — | `services/aws_icons_map.json` | Maps each service to its icon in `awslabs/aws-icons-for-plantuml`; icons are downloaded once and cached in `assets/icons/` | `requests` |
| — | `tests/` | Offline pytest suite; tests that call Gemini or ElevenLabs only run when asked to | `pytest`, `fontTools` |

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

**Safe area.** TikTok draws its like/comment/share buttons on the right and the caption at the
bottom. The right-most 120 px stay free of text, titles shrink to fit between x = 120 and 960, key
points wrap to x ≤ 960 and shrink (32 → 24 px) if needed to end above y = 1320, subtitles end at
y ≈ 1450, the watermark sits between the subtitles and the credits, and the day counter and credits
start at y = 1680. Bullets use `•` (U+2022), which Liberation Sans has.

Encoding: H.264 (`-preset fast -crf 23`), `yuv420p`, AAC 192 kbps at 44.1 kHz. Background music,
if `assets/music/background.mp3` exists, is mixed at 10 % under the voice.

---

## Upload automation

TikTok Studio changes its page structure often, so every step tries several selectors and saves a
screenshot to `logs/` when it fails. The uploader reports success only when TikTok confirms the post.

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
    G --> H["Clear pre-filled caption<br/>Ctrl+A, Backspace, then insert caption"]
    H --> H1{Field still starts<br/>with the file name?}
    H1 -- "yes, after a second try" --> X2[Screenshot: caption_prefixed<br/>return False]
    H1 -- no --> I["Wait for Checking in progress<br/>to disappear, up to 5 min"]
    I --> J["Click Post<br/>footer button, not the sidebar Posts link"]
    J --> K{Dialog?}
    K -- "Are you sure you want to exit?" --> K1[Click Cancel, click Post again] --> K
    K -- "Continue to post?" --> K2[Click Post now] --> K
    K -- none --> L{Confirmation text<br/>or redirect within 90 s?}
    L -- yes --> M([Screenshot: upload_success<br/>return True])
    L -- no --> X3[Screenshot: upload_unconfirmed<br/>return False]
    X --> Z[main.py: save locally +<br/>manual upload instructions]
    X1 --> Z
    X2 --> Z
    X3 --> Z
```

---

## Progress tracking

`logs/progress.json` is the bot's only state. Writes go to a temporary file first and are then
renamed, so a crash cannot leave a half-written file.

```mermaid
stateDiagram-v2
    [*] --> Initialized: initialize_tracker()
    Initialized --> Running: get_next_service()
    Running --> Completed: video created (uploaded true/false)
    Running --> Failed: exception in any step
    Completed --> Running: next day (day + 1, streak + 1)
    Failed --> Running: next day, same service retried (streak reset)
    Completed --> Archived: all services done
    Archived --> Initialized: saved as progress_YYYYMMDD.json, series restarts
```

A service counts as completed once its video exists, whether or not the upload was confirmed; each
completed entry records `uploaded`, and `stats.total_uploaded` only counts confirmed uploads.
Example of the file's shape:

```json
{
  "total_services": 375,
  "completed": [{ "name": "Lightsail", "video_path": "output/videos/20260625_Lightsail.mp4", "uploaded": true, "completed_at": "..." }],
  "failed":    [{ "name": "EC2", "error": "...", "failed_at": "..." }],
  "current_day": 2,
  "last_run": "...",
  "stats": { "total_videos_created": 1, "total_uploaded": 1, "streak": 1 }
}
```

Entries written before the `uploaded` field was added do not have it.

---

## Project structure

```text
TikTok-Automation/
├── README.md
├── LICENSE                        # MIT
├── .github/workflows/ci.yml       # ruff + pytest on push and pull request
├── docs/
│   ├── architecture.drawio        # editable diagram (draw.io / diagrams.net)
│   ├── architecture.svg           # rendered diagram used above
│   ├── frame-layout.svg
│   ├── BUILD_PROMPTS.md           # phase-by-phase prompts used to build the project
│   └── images/                    # screenshots and test renders for this README
└── aws-tiktok-bot/
    ├── main.py                    # orchestrator: --once (default) or --daemon
    ├── config.py                  # owner details, fonts, SERIES_LENGTH
    ├── requirements.txt           # pinned runtime dependencies
    ├── requirements-dev.txt       # pytest, ruff, fonttools
    ├── pyproject.toml             # pytest and ruff settings
    ├── Dockerfile
    ├── .dockerignore
    ├── .env.example
    ├── deploy/
    │   ├── aws-tiktok-bot.service # systemd user service (main.py --once)
    │   └── aws-tiktok-bot.timer   # daily at 09:00 local time
    ├── scripts/
    │   └── generate_services.py   # writes services/aws_services_list.py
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
    ├── tests/                     # pytest suite (offline by default)
    ├── assets/
    │   ├── icons/                 # downloaded icon cache
    │   ├── music/                 # optional background.mp3
    │   ├── backgrounds/
    │   └── fonts/
    ├── output/                    # generated, git-ignored
    │   ├── audio/  subtitles/  frames/  videos/
    └── logs/                      # pipeline.log, progress.json, debug screenshots (git-ignored)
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

### Check the local modules

```bash
pip install -r requirements-dev.txt
pytest
```

This runs offline and needs no accounts. See [Tests and CI](#tests-and-ci).

### Run once

```bash
python3 main.py            # same as: python3 main.py --once
```

This produces today's video, uploads it (or prints manual upload steps), and exits with code 0, or 1
if the pipeline failed. Output goes to `output/videos/`, logs to `logs/pipeline.log`.

---

## Configuration

Secrets and schedule settings live in `aws-tiktok-bot/.env`:

| Variable | Purpose |
|---|---|
| `GOOGLE_AI_API_KEY` | Gemini key from [Google AI Studio](https://aistudio.google.com/app/apikey) |
| `ELEVENLABS_API_KEY` | ElevenLabs key |
| `TIKTOK_SESSION_ID` | Value of the `sessionid` cookie for tiktok.com (browser DevTools → Storage → Cookies). Expires periodically. |
| `TIKTOK_USERNAME` | TikTok handle, without the `@` |
| `UPLOAD_TIME` | Daily run time for `--daemon` mode, `HH:MM`, in the machine's local time. With the systemd timer, the time is set in `deploy/aws-tiktok-bot.timer` instead. |
| `TIMEZONE` | Informational only at the moment; the scheduler uses the system clock |

> `TIKTOK_SESSION_ID` gives full access to your TikTok account. Never commit `.env`, and refresh
> the cookie if you think it has leaked.

Everything else that is not secret is in `aws-tiktok-bot/config.py`: the owner name, TikTok handle,
portfolio, GitHub and LinkedIn links shown in the video and caption, the font paths, and
`SERIES_LENGTH`, which is computed from the catalogue rather than hard-coded.

---

## Running it on a schedule

`main.py` runs once and exits by default, so the scheduling is left to the operating system. A
restart or reboot therefore does not produce an extra video.

### systemd user timer (recommended)

The units in [`aws-tiktok-bot/deploy/`](aws-tiktok-bot/deploy/) run `.venv/bin/python main.py --once`
every day at 09:00 local time. `Persistent=true` runs a missed day once when the machine is next on.
They assume the repository is at `~/TikTok-Automation`; if it is not, edit `WorkingDirectory` and
`ExecStart` in the `.service` file (put double quotes around an `ExecStart` path that contains spaces).

```bash
mkdir -p ~/.config/systemd/user
cp deploy/aws-tiktok-bot.service deploy/aws-tiktok-bot.timer ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now aws-tiktok-bot.timer
loginctl enable-linger "$USER"                 # keep user timers running when logged out

systemctl --user list-timers aws-tiktok-bot.timer   # next run
systemctl --user start aws-tiktok-bot.service       # run now
journalctl --user -u aws-tiktok-bot.service -f      # follow output
```

### cron

```cron
0 9 * * * cd /path/to/TikTok-Automation/aws-tiktok-bot && .venv/bin/python main.py --once >> logs/cron.log 2>&1
```

### Docker

The image contains Python 3.12, FFmpeg, the Liberation fonts and Playwright's Chromium, and runs
`main.py --once`. `.env`, `logs/` and `output/` are not copied into the image; pass them in:

```bash
cd aws-tiktok-bot
docker build -t aws-tiktok-bot .
docker run --rm --env-file .env \
  -v "$PWD/logs:/app/logs" -v "$PWD/output:/app/output" \
  aws-tiktok-bot
```

Trigger that `docker run` from a systemd timer or cron to make it daily. Mounting `logs/` keeps
`progress.json` between runs.

### Long-running process (`--daemon`)

The previous behaviour is still available: run the pipeline now, then stay running and repeat every
day at `UPLOAD_TIME`.

```bash
nohup python3 main.py --daemon > logs/daemon.log 2>&1 &
tail -f logs/pipeline.log      # follow progress
pkill -f "main.py --daemon"    # stop
```

In this mode every restart runs the pipeline immediately, so restarting it produces an extra video.

---

## Tests and CI

```bash
cd aws-tiktok-bot
pip install -r requirements-dev.txt
ruff check .
pytest
```

The suite in `tests/` runs offline. It covers the catalogue (size, keys, categories, unique names),
`config.py` (including the LinkedIn URL), the tracker in a temporary directory (upload counting,
failure retry, archive and restart), the subtitle and background generators, `_ffmpeg_escape`, the
title and key-point layout, the uploader's caption check and local fallback, the `--once`/`--daemon`
flags, and a fontTools check that every character drawn on screen (labels, credits, and every
catalogue name, full name and category) exists in Liberation Sans.

The Gemini and ElevenLabs tests call paid APIs, so they are skipped unless the key is set **and**
`RUN_API_TESTS=1`:

```bash
RUN_API_TESTS=1 pytest tests/test_api_integration.py
```

There is no automated test for the TikTok upload itself; it needs a real account.

[GitHub Actions](.github/workflows/ci.yml) runs `ruff check .` and `pytest` on every push and pull
request.

---

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `session_expired_*.png` in `logs/` | The `sessionid` cookie expired | Copy a fresh `sessionid` into `.env` |
| `upload_unconfirmed_*.png` | Post was clicked but TikTok showed no confirmation or redirect within 90 s | Open the screenshot; check TikTok Studio's drafts and posts, then upload manually from `output/videos/` if needed |
| `caption_prefixed_*.png` | The caption field could not be cleared of the pre-filled file name | Open the screenshot, update the caption selectors in `uploader.py` |
| `post_button_not_found_*.png` | TikTok changed the page | Open the screenshot, update the selectors in `uploader.py` |
| `FFmpeg returned code 1` | Missing font, FFmpeg built without `libass`, or a character the escaping doesn't handle | Read the last lines of FFmpeg's stderr in `logs/pipeline.log` |
| `Gemini quota hit` | Free-tier rate limit | The script waits 60 s and retries once; otherwise run again later |
| Boxes (□) in a key point | Gemini returned a character Liberation Sans does not have (for example an emoji) | See Known issues |

---

## Known issues

These are open. They are listed here deliberately.

- **Upload fixes not yet verified on TikTok.** After the first run, the uploader was changed to
  return `False` unless TikTok confirms the post (several "upload_success" screenshots from that run
  actually showed the *"Are you sure you want to exit?"* dialog), and to clear the caption that
  TikTok pre-fills with the file name (the published post begins `20260625_LightsailAWS Lightsail…`).
  The caption check has unit tests and the clearing logic was tried on a local page in headless
  Chromium, but neither change has been run against TikTok Studio yet.
- **Subtitle timing is approximate.** Chunks are spread evenly over the audio rather than aligned
  to the speech, so they drift on long words and pauses.
- **Key points are not glyph-checked.** Static text and all catalogue names are tested against the
  font, but key points come from Gemini at run time; an emoji or rare symbol in one would render as
  an empty box.
- **Outdated catalogue entries.** Some services in the catalogue have since been retired, closed to
  new customers or renamed by AWS, which matters for an educational series.

---

## Roadmap

- [x] Fix the first-run issues: correct upload return value, clear the caption field first, safe-zone layout, `•` bullets, series length (uploader changes still need a live test)
- [ ] Word-level subtitle timing from ElevenLabs' timestamped speech endpoint
- [ ] Gemini structured output (`response_mime_type="application/json"` with a schema) instead of JSON repair
- [x] Move owner details and paths into one `config.py`
- [x] Replace the `while True` loop with a one-shot run triggered by a systemd timer, and add a Dockerfile
- [x] Unit tests with `pytest` and a GitHub Actions workflow (ruff + pytest)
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

This is a personal educational project, released under the [MIT License](LICENSE). It is not
affiliated with or endorsed by Amazon Web Services or TikTok. AWS and the AWS service names are
trademarks of Amazon.com, Inc. Automating a TikTok account through its web interface may conflict
with TikTok's terms of service; use it on your own account and at your own risk.

---

**Rabin Mishra** · [rabinmishra.com.np](https://rabinmishra.com.np) ·
[LinkedIn](https://www.linkedin.com/in/er-rabin-mishra-3782ba214/) ·
[GitHub](https://github.com/Rabin-Mishra) ·
[TikTok](https://www.tiktok.com/@......rabinnnn)
