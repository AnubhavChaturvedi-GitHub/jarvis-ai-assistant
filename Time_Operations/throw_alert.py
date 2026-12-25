# Looks every few seconds if a reminder is due. A reminder comes once and is then taken off the list.
import threading
import time
from Alert import Alert
from TextToSpeech.Fast_DF_TTS import speak
from settings import REMINDERS


def due(clock):
    """Takes everything for this minute off the list and gives it back."""
    if not REMINDERS.exists():
        return []
    lines = REMINDERS.read_text(encoding="utf-8").splitlines()
    now = [line for line in lines if line.startswith(clock + " = ")]
    if now:
        rest = [line for line in lines if line not in now]
        REMINDERS.write_text("".join(line + "\n" for line in rest), encoding="utf-8")
    return [line.split(" = ", 1)[1] for line in now]


def check_schedule():
    while True:
        for what in due(time.strftime("%H:%M")):
            text = "Sir, this is your alarm." if what == "ALARM" else f"Sir, it is time: {what}."
            threading.Thread(target=Alert, args=(text,), daemon=True).start()
            speak(text)
        time.sleep(5)
