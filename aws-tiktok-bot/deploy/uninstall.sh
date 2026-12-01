#!/usr/bin/env bash
# Remove the AWS TikTok Bot systemd user units. Leaves the repo, .env, logs and output alone.
set -euo pipefail

UNIT_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user"

systemctl --user disable --now aws-tiktok-bot.timer 2>/dev/null || true
systemctl --user stop aws-tiktok-bot.service 2>/dev/null || true
for unit in aws-tiktok-bot.service aws-tiktok-bot.timer; do
    if [ -f "$UNIT_DIR/$unit" ]; then
        rm -f "$UNIT_DIR/$unit"
        echo "removed $UNIT_DIR/$unit"
    fi
done
systemctl --user daemon-reload
systemctl --user reset-failed aws-tiktok-bot.service 2>/dev/null || true
echo "Timer removed. Linger was left as it is; to turn it off: loginctl disable-linger $USER"
