#!/usr/bin/env python3
import os
import shutil
import subprocess
from guessit import guessit

WATCH_DIR = "/home/pi/Media/Incoming"
MOVIES_DIR = "/home/pi/Media/Movies"
TV_DIR = "/home/pi/Media/Series"  # Using "Series" instead of "TV Shows"

def update_kodi():
    try:
        subprocess.run([
            "curl", "-s",
            "--data-binary", '{"jsonrpc":"2.0","method":"VideoLibrary.Scan","id":1}',
            "-H", "content-type: application/json;",
            "http://localhost:8080/jsonrpc"
        ])
    except Exception as e:
        print("Failed to update Kodi:", e)

for filename in os.listdir(WATCH_DIR):
    filepath = os.path.join(WATCH_DIR, filename)
    if os.path.isfile(filepath):
        info = guessit(filename)
        file_type = info.get('type')

        if file_type == 'movie':
            title = info.get('title', 'Unknown')
            year = info.get('year', '')
            ext = os.path.splitext(filename)[1]
            new_name = f"{title} ({year}){ext}" if year else f"{title}{ext}"
            dest_path = os.path.join(MOVIES_DIR, new_name)
            shutil.move(filepath, dest_path)
            print(f"Moved movie: {filename} → {dest_path}")

        elif file_type == 'episode':
            show_name = info.get('title', 'Unknown Show')
            season_num = info.get('season', 1)
            season_folder = os.path.join(TV_DIR, show_name, f"Season {season_num:02d}")
            os.makedirs(season_folder, exist_ok=True)
            dest_path = os.path.join(season_folder, filename)
            shutil.move(filepath, dest_path)
            print(f"Moved TV episode: {filename} → {dest_path}")

        else:
            print(f"Unrecognized file type for '{filename}'. Leaving in Incoming.")

update_kodi()
