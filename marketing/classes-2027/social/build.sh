#!/usr/bin/env bash
# Renders the social graphics: thursday-classes-square.png (1080 x 1080, feed
# posts) and thursday-classes-story.png (1080 x 1920, stories and reels cover).
# Run ../poster/build.sh first: it writes the art.png used here.
set -euo pipefail
cd "$(dirname "$0")"
shot() { # name, height
  local profile; profile="$(mktemp -d)"
  chromium --headless --no-sandbox --disable-gpu --hide-scrollbars --user-data-dir="$profile" \
    --window-size="1080,$2" --screenshot="thursday-classes-$1.png" "file://$PWD/$1.html" 2>/dev/null
  rm -rf "$profile"
}
shot square 1080
shot story 1920
