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

**Status:** working prototype, being set up to run unattended. Published so far:
[Amazon Lightsail, 25 June 2026 (54 s)](https://www.tiktok.com/@......rabinnnn/video/7655186307697642760)
and AWS Batch (1 December 2026, uploaded by a supervised run with a visible browser).
The bot runs from a systemd timer three times a day, posts at most once per day, retries a failed
upload without regenerating the video, and sends phone notifications through ntfy.sh. See
[Running it unattended](#running-it-unattended) and [Known issues](#known-issues).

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
- [Running it unattended](#running-it-unattended)
- [Notifications](#notifications)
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
7. **Uploads it to TikTok** by driving TikTok Studio in a visible Chromium window (Playwright) on a virtual screen (`xvfb-run`); headless Chromium crashes on TikTok Studio. A browser crash is retried once with a fresh browser. If TikTok does not confirm the post, the video and caption stay in `output/videos/` for the next attempt or a manual upload.
8. **Records progress** in `logs/progress.json`: the local date each video was created and published, so the next run knows whether today's video is already out.
9. **Notifies your phone** (ntfy.sh) when a video is published, when an upload fails, on a pipeline error, and urgently when the TikTok session cookie has expired.

`main.py --once` is idempotent: a systemd timer starts it at 09:00, 13:00 and 19:00, and only the
first successful attempt of the day publishes. Later attempts exit immediately ("already posted
today") or retry only the upload.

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
    participant S as main.py --once (systemd timer, xvfb-run)
    participant T as Tracker
    participant G as Gemini API
    participant E as ElevenLabs API
    participant L as Local generators
    participant F as FFmpeg
    participant U as Uploader (Playwright)
    participant K as TikTok Studio

    Note over S: take logs/run.lock (no overlapping runs)
    S->>T: uploaded_today()? / pending_upload()?
    Note over S,T: already published today: exit 0, no API calls<br/>created but unpublished video: skip to the upload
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
    S->>T: mark_completed(uploaded=false)
    S->>U: MP4 + caption (Day N filled in)
    U->>K: inject sessionid cookie, upload, clear and fill caption, click Post
    alt upload confirmed
        K-->>U: confirmation text or redirect
        U-->>S: published
        S->>T: record_upload(published): uploaded_on = today
        S->>S: notify (low), exit 0
    else failed, unconfirmed or session expired
        U-->>S: status (debug screenshot saved)
        S->>T: record_upload(status): stays pending
        S->>S: notify (high / urgent), exit 2
    end
    Note over S,T: if generating the video raises: mark_failed(), notify, exit 1, same service next attempt
```

---

## Components

| Step | Module | What it does | Built with |
|---|---|---|---|
| — | `main.py` | Orchestrates a run and sets up rotating logs. `--once` (default) is one idempotent run under `logs/run.lock`: exits if already posted today, retries only the upload of a created-but-unpublished video, otherwise runs the full pipeline. Exit codes 0 / 2 / 1. Also `--force`, `--mark-published`, `--daemon` | `argparse`, `fcntl`, `schedule`, `logging` |
| — | `config.py` | Owner details (name, handle, links), font paths, `SERIES_LENGTH` (the number of services in the catalogue), and runtime settings from `.env` (`TIMEZONE`, `TIKTOK_HEADLESS`, `TIKTOK_BROWSER_CHANNEL`) | Python, `python-dotenv` |
| — | `services/aws_services_list.py` | 375 AWS services with name, full name, category, difficulty, description, use cases and related services | Python data (generated by `scripts/generate_services.py`) |
| — | `services/tracker.py` | Picks the next service; records each video's creation and publication dates (local `TIMEZONE`), failures and a streak of published days; finds today's post and any unpublished video; archives the progress file and restarts when the series is complete | JSON with `fcntl` locks and atomic rename |
| 1 | `services/script_generator.py` | Prompts Gemini for a 130–145-word script as JSON; retries once on quota errors and asks the model to repair invalid JSON | `google-genai` |
| 2 | `services/voiceover.py` | Text-to-speech (Adam voice, `eleven_multilingual_v2`); returns the file path and exact duration | `elevenlabs`, `ffprobe` |
| 3 | `services/subtitle_generator.py` | Splits the script into 6-word chunks, spreads them evenly over the audio, upper case, two lines | Python |
| 4 | `services/background_generator.py` | Category-coloured gradient, grid, watermark (between subtitles and credits) and category pill | Pillow |
| 5 | `services/video_composer.py` | Builds the FFmpeg filter graph: text overlays with fade and slide expressions, icon overlay, subtitles, audio mix; measures text with Pillow so titles and key points stay inside the safe area | FFmpeg (`libx264`, AAC), Pillow |
| 6 | `services/uploader.py` | Logs in with the session cookie, uploads, clears TikTok's pre-filled caption and fills it, waits for TikTok's content check, clicks Post, handles dialogs, and returns `published` only when TikTok confirms the post (otherwise `failed`, `unconfirmed` or `session_expired`). Retries once with a fresh browser if the browser crashes before Post is clicked | Playwright (Chromium or Chrome) |
| — | `services/notifier.py` | Sends push notifications to `https://ntfy.sh/<NTFY_TOPIC>`; does nothing if the topic is empty and never raises | `requests` |
| — | `services/aws_icons_map.json` | Maps each service to its icon in `awslabs/aws-icons-for-plantuml`; icons are downloaded once and cached in `assets/icons/` | `requests` |
| — | `tests/` | Offline pytest suite; tests that call Gemini or ElevenLabs only run when asked to | `pytest`, `fontTools` |
| — | `deploy/` | systemd user service + timer (09:00, 13:00, 19:00, `xvfb-run`), `install.sh`, `uninstall.sh` | systemd, Xvfb |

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
The browser runs visibly (headless Chromium crashes on TikTok Studio); under systemd it draws on an
`xvfb-run` virtual screen, so nothing appears on the desktop.

```mermaid
flowchart TD
    A([Start upload]) --> B{TIKTOK_SESSION_ID set?}
    B -- no --> X
    B -- yes --> C[Launch browser: TIKTOK_HEADLESS,<br/>TIKTOK_BROWSER_CHANNEL<br/>inject sessionid cookie]
    C --> D[Open /tiktokstudio/upload]
    D --> E{Redirected to login?}
    E -- yes --> X1[Screenshot: session_expired<br/>return session_expired]
    E -- no --> F[Set file input to MP4]
    F --> G[Wait up to 120 s for processing<br/>preview or editor appears]
    G --> H["Clear pre-filled caption<br/>Ctrl+A, Backspace, then insert caption"]
    H --> H1{Field still starts<br/>with the file name?}
    H1 -- "yes, after a second try,<br/>or caption not filled" --> X2[Screenshot: caption_prefixed / caption_failed<br/>return failed]
    H1 -- no --> I["Wait for Checking in progress<br/>to disappear, up to 5 min"]
    I --> J["Click Post<br/>footer button, not the sidebar Posts link"]
    J --> K{Dialog?}
    K -- "Are you sure you want to exit?" --> K1[Click Cancel, click Post again] --> K
    K -- "Continue to post?" --> K2[Click Post now] --> K
    K -- none --> L{Confirmation text<br/>or redirect within 90 s?}
    L -- yes --> M([Screenshot: upload_success<br/>return published])
    L -- no --> X3[Screenshot: upload_unconfirmed<br/>return unconfirmed]
    C -. "browser or page crashes<br/>before Post is clicked" .-> R{First attempt?}
    R -- yes --> C
    R -- no --> X
    X[Return failed] --> Z[main.py: keep MP4 + caption for the next attempt,<br/>notify, exit 2]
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
    Running --> Created: video made (uploaded=false)
    Running --> Failed: exception while generating
    Created --> Published: upload confirmed (uploaded_on = today)
    Created --> Created: upload failed: next attempt retries only the upload
    Published --> Running: next day (day + 1)
    Failed --> Running: next attempt, same service retried
    Published --> Archived: all services done
    Archived --> Initialized: saved as progress_YYYYMMDD.json, series restarts
```

A service is added to `completed` as soon as its video exists, with `uploaded: false`. The upload
then sets `uploaded: true` and `uploaded_on` (local date in `TIMEZONE`); until then every attempt
retries only the upload, even on a later day, so no service is skipped. "Already posted today"
means some entry has `uploaded_on` equal to today. `stats.total_uploaded` counts confirmed uploads,
and `stats.streak` counts consecutive days with a confirmed upload. Example of the file's shape:

```json
{
  "total_services": 375,
  "completed": [{
    "name": "Batch", "day": 4, "date": "2026-12-01",
    "video_path": "output/videos/20261201_Batch.mp4",
    "caption_path": "output/videos/20261201_Batch_caption.txt",
    "uploaded": true, "uploaded_on": "2026-12-01", "upload_status": "published",
    "completed_at": "..."
  }],
  "failed":    [{ "name": "EC2", "error": "...", "failed_at": "..." }],
  "current_day": 2,
  "last_run": "...",
  "stats": { "total_videos_created": 1, "total_uploaded": 1, "streak": 1, "last_upload_date": "2026-12-01" }
}
```

Entries written before these fields existed may lack them; entries without `uploaded` are never retried.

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
    │   ├── aws-tiktok-bot.service # systemd user service (xvfb-run main.py --once)
    │   ├── aws-tiktok-bot.timer   # attempts at 09:00, 13:00, 19:00
    │   ├── install.sh             # one-command unattended setup
    │   └── uninstall.sh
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
    │   ├── uploader.py
    │   └── notifier.py            # ntfy.sh push notifications
    ├── tests/                     # pytest suite (offline by default)
    ├── assets/
    │   ├── icons/                 # downloaded icon cache
    │   ├── music/                 # optional background.mp3
    │   ├── backgrounds/
    │   └── fonts/
    ├── output/                    # generated, git-ignored
    │   ├── audio/  subtitles/  frames/  videos/
    └── logs/                      # pipeline.log, progress.json, run.lock, debug screenshots (git-ignored)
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
| Xvfb (`xvfb-run`), for unattended runs with a visible browser | `xvfb` package |
| The ntfy app on your phone (optional) | [ntfy.sh](https://ntfy.sh) |

### Install

```bash
git clone https://github.com/Rabin-Mishra/TikTok-Automation.git
cd TikTok-Automation/aws-tiktok-bot

sudo apt install ffmpeg fonts-liberation xvfb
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

Run it from a desktop terminal (the upload opens a visible browser window), or prefix it with
`xvfb-run -a` to use a virtual screen. A run does one of three things: nothing if a video was already
published today, only the upload if a created video is still unpublished, or the full pipeline.
Output goes to `output/videos/`, logs to `logs/pipeline.log`.

| Exit code | Meaning |
|---|---|
| 0 | Published, or already posted today |
| 2 | Video created but not published (upload failed, unconfirmed, or session expired) |
| 1 | Pipeline error (or another run is in progress) |

Manual options: `--force` runs even if a video was already posted today; `--mark-published` records
the pending video as published (use it after you posted it yourself, or after confirming that an
"unconfirmed" post is live).

---

## Configuration

Secrets and schedule settings live in `aws-tiktok-bot/.env`:

| Variable | Purpose |
|---|---|
| `GOOGLE_AI_API_KEY` | Gemini key from [Google AI Studio](https://aistudio.google.com/app/apikey) |
| `ELEVENLABS_API_KEY` | ElevenLabs key |
| `TIKTOK_SESSION_ID` | Value of the `sessionid` cookie for tiktok.com (browser DevTools → Storage → Cookies). Expires periodically. |
| `TIKTOK_USERNAME` | TikTok handle, without the `@` |
| `UPLOAD_TIME` | Daily run time for `--daemon` mode, `HH:MM`, in the machine's local time. With the systemd timer, the times are set in `deploy/aws-tiktok-bot.timer` instead. |
| `TIMEZONE` | Time zone that defines "today" for the once-per-day rule (default `Asia/Kathmandu`). The timer itself uses the system clock. |
| `TIKTOK_HEADLESS` | `false` (default) runs a visible browser, `true` headless. Headless Chromium crashes on TikTok Studio, so keep `false`; systemd supplies a virtual screen. |
| `TIKTOK_BROWSER_CHANNEL` | Empty (default) uses Playwright's Chromium; `chrome` uses the installed Google Chrome. |
| `NTFY_TOPIC` | ntfy.sh topic for phone notifications; empty disables them. Use a random, hard-to-guess name: anyone who knows it can read the notifications. |

> `TIKTOK_SESSION_ID` gives full access to your TikTok account. Never commit `.env`, and refresh
> the cookie if you think it has leaked.

Everything else that is not secret is in `aws-tiktok-bot/config.py`: the owner name, TikTok handle,
portfolio, GitHub and LinkedIn links shown in the video and caption, the font paths, and
`SERIES_LENGTH`, which is computed from the catalogue rather than hard-coded.

---

## Running it unattended

The goal is one published video a day with no terminal, no IDE and no login.

### One-command setup (recommended)

```bash
sudo apt install -y xvfb            # if not installed yet
aws-tiktok-bot/deploy/install.sh
```

`install.sh` is safe to run again. It:

1. checks for `xvfb-run`, `xauth`, `ffmpeg`, `curl`, the `.venv` and `.env`, and prints the exact fix for anything missing;
2. runs `chmod 600 .env`;
3. installs the units from [`aws-tiktok-bot/deploy/`](aws-tiktok-bot/deploy/) into `~/.config/systemd/user/` (adjusting the path if the repo is not at `~/TikTok-Automation`) and enables the timer;
4. enables *linger*, so user timers run after a reboot without anyone logging in (prints the `sudo` command if that needs admin rights);
5. shows the next run times and how to read the logs.

To remove it: `aws-tiktok-bot/deploy/uninstall.sh`.

### What runs when

- The timer fires at **09:00, 13:00 and 19:00** local time (plus up to 5 minutes of random delay). `Persistent=true` runs a missed attempt once when the laptop is next on.
- Each attempt first waits up to ~5 minutes for the network (`curl` to tiktok.com), then runs `xvfb-run main.py --once`. The browser gets a virtual 1920×1080 screen.
- Because the run is idempotent, the 13:00 and 19:00 attempts only do something if the morning one did not publish: they retry the upload of the existing video, without new Gemini or ElevenLabs calls. Runs never overlap (`logs/run.lock`).
- Exit code 0 shows as success; 2 (created, not published) and 1 (error) show as failed in `systemctl --user status`.

```bash
systemctl --user list-timers aws-tiktok-bot.timer   # next attempts
systemctl --user status aws-tiktok-bot              # result of the last attempt
journalctl --user -u aws-tiktok-bot                 # logs (add -f to follow)
systemctl --user start aws-tiktok-bot               # one attempt now
```

The laptop has to be on and awake at those times; a suspended laptop catches up at the next wake-up.

### cron

```cron
0 9,13,19 * * * cd /path/to/TikTok-Automation/aws-tiktok-bot && xvfb-run -a .venv/bin/python main.py --once >> logs/cron.log 2>&1
```

### Docker

The image contains Python 3.12, FFmpeg, the Liberation fonts and Playwright's Chromium, and runs
`main.py --once`. It has no virtual screen, so set `TIKTOK_HEADLESS=true` in `.env` for it, or
add `xvfb` to the image; headless runs are affected by the crash described under Known issues.
`.env`, `logs/` and `output/` are not copied into the image; pass them in:

```bash
cd aws-tiktok-bot
docker build -t aws-tiktok-bot .
docker run --rm --env-file .env \
  -v "$PWD/logs:/app/logs" -v "$PWD/output:/app/output" \
  aws-tiktok-bot
```

### Long-running process (`--daemon`)

Runs now, then stays running and repeats every day at `UPLOAD_TIME` (same idempotent run each time).

```bash
nohup xvfb-run -a python3 main.py --daemon > logs/daemon.log 2>&1 &
pkill -f "main.py --daemon"    # stop
```

---

## Notifications

Set `NTFY_TOPIC` in `.env` to a random topic name, install the [ntfy app](https://ntfy.sh), and
subscribe to the same topic. The bot sends:

| Event | Priority |
|---|---|
| Video published (service and day) | low |
| Upload failed (the next attempt retries) | high |
| Post clicked but not confirmed by TikTok (check your profile, then `--mark-published` or `--once --force`) | high |
| Pipeline error (first line of the error) | high |
| TikTok session expired, with the steps to refresh `TIKTOK_SESSION_ID` | urgent |

Notification failures are logged and never stop a run. Topics on ntfy.sh are public to anyone who
knows the name, so use a hard-to-guess one and keep it out of the repository.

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

Also covered offline, with every API and the uploader stubbed: the "already posted today" exit,
the retry-upload-only path (same day and a later day), unconfirmed posts not being retried, the run
lock, exit codes 0 / 2 / 1, the uploader's crash retry, the streak, the notifier (`requests.post`
mocked) and the `TIKTOK_HEADLESS` / `TIKTOK_BROWSER_CHANNEL` parsing. `NTFY_TOPIC` is cleared for
every test, so pytest never sends a real notification.

There is no automated test for the TikTok upload itself; it needs a real account.

[GitHub Actions](.github/workflows/ci.yml) runs `ruff check .` and `pytest` on every push and pull
request.

---

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| "Session expired" notification | The `sessionid` cookie expired | Copy a fresh `sessionid` from your browser into `.env`; nothing else to do, the next scheduled attempt retries |
| `session_expired_*.png` in `logs/` | The `sessionid` cookie expired | Copy a fresh `sessionid` into `.env` |
| `Target crashed` in the log | Headless Chromium crashing on TikTok Studio | Keep `TIKTOK_HEADLESS=false` and run under `xvfb-run` (the systemd unit does); one crash per attempt is retried automatically |
| "Check TikTok" notification / `upload_unconfirmed_*.png` | Post was clicked but TikTok showed no confirmation | Look at your profile: if the video is live run `.venv/bin/python main.py --mark-published`, otherwise `.venv/bin/python main.py --once --force` |
| `systemctl --user status` shows exit code 2 | Video created but not published | Read the notification / `journalctl --user -u aws-tiktok-bot`; the next attempt retries the upload |
| "Another run is already in progress" | A run holds `logs/run.lock` | Wait for it to finish |
| `caption_prefixed_*.png` | The caption field could not be cleared of the pre-filled file name | Open the screenshot, update the caption selectors in `uploader.py` |
| `post_button_not_found_*.png` | TikTok changed the page | Open the screenshot, update the selectors in `uploader.py` |
| `FFmpeg returned code 1` | Missing font, FFmpeg built without `libass`, or a character the escaping doesn't handle | Read the last lines of FFmpeg's stderr in `logs/pipeline.log` |
| `Gemini quota hit` | Free-tier rate limit | The script waits 60 s and retries once; otherwise run again later |
| Boxes (□) in a key point | Gemini returned a character Liberation Sans does not have (for example an emoji) | See Known issues |

---

## Known issues

These are open. They are listed here deliberately.

- **Headless Chromium crashes on TikTok Studio.** On 1 December 2026 the upload failed with
  `Target crashed` in headless mode; with a visible browser a supervised run published the Batch
  video. The default is therefore `TIKTOK_HEADLESS=false`, and unattended runs use `xvfb-run`.
  A crash before Post is retried once with a fresh browser.
- **Unattended runs are new.** The timer, `xvfb-run` setup, retry and notification paths are covered
  by offline tests; see the pull request that added them for what has been run end to end.
- **Unconfirmed posts need a human.** If Post was clicked but TikTok never confirmed it, the bot does
  not retry (that could publish the same video twice); it notifies you instead.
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
- [x] Unattended daily runs: idempotent once-per-day rule, upload-only retries, three attempts a day, phone notifications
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
