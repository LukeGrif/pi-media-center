# Pi Media Center

This project sets up a Raspberry Pi as an automated home media center using Kodi. Files dropped into an `Incoming` folder are automatically sorted into Movies or Series folders using a background service, and Kodi's library is updated in real time.

## 📁 Folder Structure

```
~/Media/
├── Incoming/
├── Movies/
└── Series/
```

## 🛠 Requirements

- Raspberry Pi OS (Desktop preferred)
- Kodi
- Python 3
- Virtual Environment (`venv`)
- `guessit` Python library
- `inotify-tools`
- `systemd`

## 🔧 Setup Instructions

### 1. Update your Pi
```bash
sudo apt update && sudo apt upgrade -y
```

### 2. Install Kodi
```bash
sudo apt install kodi -y
```

### 3. Create folders
```bash
mkdir -p ~/Media/{Incoming,Movies,Series}
```

### 4. Install requirements
```bash
sudo apt install python3-pip python3-venv inotify-tools curl -y
python3 -m venv ~/mediaenv
source ~/mediaenv/bin/activate
pip install guessit
```

### 5. Copy the project files

Add the following files to your Pi:

- `media_organizer.py`
- `watch_media.sh`
- `media_watcher.service`
- `kodi.service`

Make them executable where needed:
```bash
chmod +x ~/watch_media.sh
chmod +x ~/media_organizer.py
```

### 6. Enable Kodi service
```bash
sudo cp kodi.service /etc/systemd/system/
sudo systemctl daemon-reexec
sudo systemctl enable kodi.service
sudo systemctl start kodi.service
```

### 7. Enable media watcher
```bash
sudo cp media_watcher.service /etc/systemd/system/
sudo systemctl daemon-reexec
sudo systemctl enable media_watcher.service
sudo systemctl start media_watcher.service
```

## ✅ How it works

- Drop a media file into `~/Media/Incoming/`
- The watcher service detects the file and runs the sorter
- If the file is recognized as a movie or TV episode, it gets moved
- Kodi’s library is updated via its JSON-RPC API

Unrecognized files (like `.mp3` or misnamed files) stay in `Incoming/`

## 📦 Example test files
Create these with `touch` to simulate new downloads:
```bash
touch ~/Media/Incoming/Inception.2010.1080p.mp4
touch ~/Media/Incoming/Breaking.Bad.S03E05.720p.mp4
touch ~/Media/Incoming/test_clip.mp4
```
