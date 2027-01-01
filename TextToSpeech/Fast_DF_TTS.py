# The voice: the one that is already on your computer. No internet, no key.
import os
import shutil
import subprocess
import sys
import threading
import time
from settings import get

LOCK = threading.Lock()         # one sentence at a time
LAST = [0.0]                    # when the last sentence ended
QUIET = False                   # True = only write (python jarvis.py --type --quiet)

WINDOWS = ("Add-Type -AssemblyName System.Speech; $s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
           "if ($env:JARVIS_VOICE_NAME) { try { $s.SelectVoice($env:JARVIS_VOICE_NAME) } catch {} }; "
           "$s.Speak($env:JARVIS_SAY)")


def say(text):
    voice = get("VOICE")
    if sys.platform == "win32":
        subprocess.run(["powershell", "-NoProfile", "-Command", WINDOWS], creationflags=0x08000000,
                       env={**os.environ, "JARVIS_SAY": text, "JARVIS_VOICE_NAME": voice})
    elif sys.platform == "darwin":
        subprocess.run(["say"] + (["-v", voice] if voice else []) + ["--", text])
    elif shutil.which("espeak-ng") or shutil.which("espeak"):
        subprocess.run([shutil.which("espeak-ng") or shutil.which("espeak"), "--", text])


def print_animated_message(message):
    for char in message:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0 if QUIET else 0.03)
    print()


def speak(text):
    text = str(text or "").strip()
    if not text:
        return
    with LOCK:
        writing = threading.Thread(target=print_animated_message, args=("Jarvis: " + text,))
        writing.start()
        if not QUIET:
            try:
                say(text[:3000])
            except OSError as e:
                print("No voice:", e)
        writing.join()
        LAST[0] = time.time()
