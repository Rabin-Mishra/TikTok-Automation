#!/usr/bin/env bash
# Install the AWS TikTok Bot daily timer as systemd *user* units.
# Safe to run again (idempotent). Usage, from anywhere:  aws-tiktok-bot/deploy/install.sh
set -euo pipefail

APP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
UNIT_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user"
DEFAULT_APP_DIR="$HOME/TikTok-Automation/aws-tiktok-bot"
UNITS=(aws-tiktok-bot.service aws-tiktok-bot.timer)

echo "AWS TikTok Bot: installing the daily timer for $APP_DIR"

# ---- 1. Prerequisites ----
missing=0
need_cmd() {  # need_cmd <command> <fix>
    if ! command -v "$1" >/dev/null 2>&1; then
        echo "  MISSING: $1"
        echo "    fix:   $2"
        missing=1
    fi
}
need_cmd xvfb-run "sudo apt install -y xvfb"
need_cmd xauth    "sudo apt install -y xauth"
need_cmd ffmpeg   "sudo apt install -y ffmpeg"
need_cmd curl     "sudo apt install -y curl"
need_cmd systemctl "this script needs systemd"
if [ ! -x "$APP_DIR/.venv/bin/python" ]; then
    echo "  MISSING: $APP_DIR/.venv"
    echo "    fix:   cd \"$APP_DIR\" && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/playwright install chromium"
    missing=1
fi
if [ ! -f "$APP_DIR/.env" ]; then
    echo "  MISSING: $APP_DIR/.env"
    echo "    fix:   cp \"$APP_DIR/.env.example\" \"$APP_DIR/.env\"  # then fill in the keys"
    missing=1
fi
case "$APP_DIR" in
    *" "*)
        echo "  PROBLEM: the path contains a space, which systemd unit paths cannot use here."
        echo "    fix:   move the repository, e.g. to $HOME/TikTok-Automation"
        missing=1 ;;
esac
if [ "$missing" -ne 0 ]; then
    echo "Fix the items above, then run this script again."
    exit 1
fi
echo "  prerequisites OK"

# ---- 2. Protect secrets ----
chmod 600 "$APP_DIR/.env"
echo "  .env permissions set to 600"

# ---- 3. Units ----
mkdir -p "$UNIT_DIR"
for unit in "${UNITS[@]}"; do
    if [ "$APP_DIR" = "$DEFAULT_APP_DIR" ]; then
        install -m 644 "$APP_DIR/deploy/$unit" "$UNIT_DIR/$unit"
    else
        # Repo is not at ~/TikTok-Automation: point the unit at the real location
        sed "s|%h/TikTok-Automation/aws-tiktok-bot|$APP_DIR|g" "$APP_DIR/deploy/$unit" > "$UNIT_DIR/$unit"
        chmod 644 "$UNIT_DIR/$unit"
    fi
    echo "  installed $UNIT_DIR/$unit"
done
systemctl --user daemon-reload
systemctl --user enable --now aws-tiktok-bot.timer
echo "  timer enabled"

# ---- 4. Run without anyone logged in ----
if loginctl show-user "$USER" -p Linger 2>/dev/null | grep -q '=yes'; then
    echo "  linger already enabled (timers run without a login)"
elif loginctl enable-linger "$USER" 2>/dev/null; then
    echo "  linger enabled (timers run without a login)"
else
    echo "  Could not enable linger without admin rights. Run this once:"
    echo "    sudo loginctl enable-linger $USER"
fi

# ---- 5. Status ----
echo
systemctl --user list-timers aws-tiktok-bot.timer --no-pager
cat <<MSG

Done. Useful commands:
  systemctl --user list-timers aws-tiktok-bot.timer   # next attempts
  systemctl --user status aws-tiktok-bot              # last run (exit 0 ok, 2 not published, 1 error)
  journalctl --user -u aws-tiktok-bot                 # full logs (add -f to follow)
  systemctl --user start aws-tiktok-bot               # run one attempt now
  $APP_DIR/deploy/uninstall.sh                         # remove the timer
MSG
