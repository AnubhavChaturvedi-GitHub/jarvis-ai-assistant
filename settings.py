# Reads settings.txt and knows where the files of Jarvis are.
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "my_files"        # everything Jarvis writes stays in here, git ignores it
DATA.mkdir(exist_ok=True)
INPUT = DATA / "input.txt"      # what you said last
REMINDERS = DATA / "reminders.txt"
CONTACTS = DATA / "contacts.txt"


def get(name, default=""):
    """A value from settings.txt. An environment variable JARVIS_<NAME> wins."""
    value = os.environ.get("JARVIS_" + name, "")
    if value:
        return value.strip()
    file = BASE / "settings.txt"
    if file.exists():
        for line in file.read_text(encoding="utf-8-sig").splitlines():
            if line.lstrip().startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            if key.strip().upper() == name:
                return value.strip().strip("\"'") or default
    return default
