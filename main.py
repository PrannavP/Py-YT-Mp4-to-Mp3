import subprocess
from pathlib import Path

SONGS_FILE = "songs.txt"
OUTPUT_DIR = "downloads"

# Create output directory
Path(OUTPUT_DIR).mkdir(exist_ok=True)

with open(SONGS_FILE, "r", encoding="utf-8") as f:
    urls = [line.strip() for line in f if line.strip()]

for i, url in enumerate(urls, start=1):
    print(f"[{i}/{len(urls)}] Downloading: {url}")

    cmd = [
        "yt-dlp",
        "-x",                      # Extract audio
        "--audio-format", "mp3",   # Convert to MP3
        "--audio-quality", "0",    # Best quality
        "-o", f"{OUTPUT_DIR}/%(title)s.%(ext)s",
        url
    ]

    result = subprocess.run(cmd)

    if result.returncode == 0:
        print("✓ Done")
    else:
        print("✗ Failed")