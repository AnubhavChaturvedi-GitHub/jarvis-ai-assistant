# What was said last. Speech and typing both write input.txt, everything else reads it here.
import time
from settings import INPUT

typed = False       # True with --type: answers come from the keyboard
_seen = 0


def write(text):
    INPUT.write_text(text.strip().lower(), encoding="utf-8")


def clear_file():
    global _seen
    INPUT.write_text("", encoding="utf-8")
    _seen = INPUT.stat().st_mtime_ns


def next_text(seconds=None):
    """Waits for the next sentence. Gives back "" when nothing came in time."""
    global _seen
    if typed:
        return input("You: ").strip().lower()
    end = time.time() + seconds if seconds else None
    while end is None or time.time() < end:
        try:
            stamp = INPUT.stat().st_mtime_ns
            if stamp != _seen:
                _seen = stamp
                text = INPUT.read_text(encoding="utf-8").strip()
                if text:
                    return text
        except OSError:
            pass
        time.sleep(0.1)
    return ""
