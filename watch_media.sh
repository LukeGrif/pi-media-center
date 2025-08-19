#!/bin/bash
WATCH_DIR="/home/pi/Media/Incoming"
LOG_FILE="/home/pi/watcher.log"

# Activate the virtual environment
source /home/pi/mediaenv/bin/activate

inotifywait -m -e close_write --format "%f" "$WATCH_DIR" | while read FILE
do
    echo "$(date): Detected new file $FILE" >> "$LOG_FILE"
    python3 /home/pi/media_organizer.py >> "$LOG_FILE" 2>&1
done
