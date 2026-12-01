# AWS TikTok Bot: one pipeline run per container start (main.py --once).
# Build:  docker build -t aws-tiktok-bot .
# Run:    docker run --rm --env-file .env \
#           -v "$PWD/logs:/app/logs" -v "$PWD/output:/app/output" aws-tiktok-bot
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# ffmpeg (with libass for burned-in subtitles) and the Liberation fonts used on screen
RUN apt-get update \
 && apt-get install -y --no-install-recommends ffmpeg fonts-liberation \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
 && playwright install --with-deps chromium \
 && rm -rf /var/lib/apt/lists/*

COPY . .

CMD ["python", "main.py", "--once"]
