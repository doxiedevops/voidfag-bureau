#!/bin/bash
# ship_001 — press all rendered seeds, stage for curation. run after the batch lands.
set -e
cd "$(dirname "$0")"
for s in 137 313 731 4242; do
  raw="/root/workspace/voidfag-art/out/001-raw-s${s}.png"
  if [ -f "$raw" ]; then
    python3 press_001.py "$raw" "$s" "/root/workspace/voidfag-art/out/001-pressed-s${s}.png"
  fi
done
echo "pressed all available seeds — curate by eye, then commit the winner to artifacts/"
