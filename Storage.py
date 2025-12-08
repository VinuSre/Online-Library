import json
from pathlib import Path

DATA_FILE = Path("media.json")

def load_media():
    if not DATA_FILE.exists():
        return {}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_media(media):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(media, f, indent=2)

def next_id(media):
    if not media:
        return "1"
    return str(max(int(i) for i in media.keys()) + 1)
