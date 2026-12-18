
import json
from pathlib import Path

SAVE_FILE = Path(__file__).parent / "saves" / "save1.json"


def save_game(stage, folder_root, log):
    data = {
        "version": "1.0",
        "player": "Terminaler",
        "stage": stage,
        "filesystem": {
            "folders": folder_root
        },
        "terminal": {
            "directory": log
        },
        "packman": packmang,
        "distro": distro,
        "packages" : None
    }

    SAVE_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(SAVE_FILE, "w") as file:
        json.dump(data, file, indent=4)

    print("Game saved!")


def load_game():
    if not SAVE_FILE.exists():
        return None

    try:
        with open(SAVE_FILE, "r") as file:
            data = json.load(file)

        if data.get("version") != "1.0":
            print("Save version not supported!")
            return None

        return data

    except (json.JSONDecodeError, OSError):
        print("Save file is corrupted or unavailable!")
        return None
