# Starts the real Jarvis on Windows and checks what a person would see and hear.
# A small service on this computer stands in for Groq or Gemini, so no key is needed.
#   python tests/windows_start.py
import json
import os
import subprocess
import sys
import threading
import wave
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE))
asked, failed = [], []


class Service(BaseHTTPRequestHandler):
    def do_GET(self):
        self.reply({"data": [{"id": "test-model"}]})

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        asked.append(body["messages"])
        self.reply({"choices": [{"message": {"content": f"Answer number {len(asked)}."}}]})

    def reply(self, data):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def log_message(self, *args):
        pass


def check(name, good, seen=""):
    print(("PASS  " if good else "FAIL  ") + name + ("" if good else f"\n      {str(seen)[-1500:]}"), flush=True)
    if not good:
        failed.append(name)


def typed(*lines, quiet=True):
    """Starts Jarvis the way the README says, types the lines and gives back all he wrote."""
    run = subprocess.run([sys.executable, "jarvis.py", "--type"] + (["--quiet"] if quiet else []), cwd=BASE, env=ENV,
                         input="\n".join(lines + ("exit",)) + "\n", capture_output=True, text=True,
                         encoding="utf-8", errors="replace", timeout=240)
    return run.returncode, run.stdout + run.stderr


server = HTTPServer(("127.0.0.1", 0), Service)
threading.Thread(target=server.serve_forever, daemon=True).start()
ENV = {**os.environ, "JARVIS_SERVICE": f"http://127.0.0.1:{server.server_port}/v1", "PYTHONIOENCODING": "utf-8"}

code, out = typed("Jarvis, why is the sky blue?", "Jarvis, and at night?", "check weather in Delhi",
                  "tell me to study at 9:30 pm", "set alarm at 7 am", "check battery", "check running app")
check("starts and stops cleanly", code == 0 and "Traceback" not in out, out)
check("answers a question", "Answer number 1." in out, out)
check("remembers the question before", len(asked) == 2 and "sky blue" in json.dumps(asked[1]), asked)
check("weather in Delhi", "Delhi, India:" in out and "degrees" in out, out)
check("saves a reminder", "9:30 pm: study" in out, out)
check("saves an alarm", "alarm is set for 7 am" in out, out)
check("battery", "battery" in out.lower() and "did not work" not in out, out)
check("running programs", "Running Applications:" in out and "python" in out.lower(), out)

ENV["JARVIS_SERVICE"] = "groq"
code, out = typed("Jarvis, who are you?")
check("says clearly when there is no key", "I have no key yet" in out, out)

if sys.platform == "win32":
    for module in ("winotify", "wmi", "pycaw.pycaw", "comtypes", "pyaudio", "cv2", "pyautogui", "pywhatkit", "psutil"):
        run = subprocess.run([sys.executable, "-c", f"import {module}"], capture_output=True, text=True)
        check(f"library {module}", run.returncode == 0, run.stderr)

    # The voice, written into a file because a test PC has no speaker.
    from TextToSpeech import Fast_DF_TTS as voice
    sound = BASE / "my_files" / "voice-test.wav"
    script = voice.WINDOWS.replace("$s.Speak(", "$s.SetOutputToWaveFile($env:JARVIS_WAV); $s.Speak(") + "; $s.Dispose()"
    run = subprocess.run(["powershell", "-NoProfile", "-Command", script], capture_output=True, text=True,
                         env={**os.environ, "JARVIS_SAY": "open youtube", "JARVIS_WAV": str(sound)})
    seconds = 0
    if sound.exists():
        with wave.open(str(sound)) as file:
            seconds = file.getnframes() / file.getframerate()
        sound.unlink()
    check(f"the Windows voice speaks ({seconds:.1f} seconds)", seconds > 0.5, run.stderr)

    from Alert import Alert
    try:
        Alert("Sir, this is a test.")
        check("corner message", True)
    except Exception as e:
        check("corner message", False, repr(e))

    # The ears: the real Chrome window opens, Start is pressed, and words on the page reach Jarvis.
    import time
    import hearing
    from selenium import webdriver
    from NetHyTechSTT import listen as ears
    made, chrome = [], webdriver.Chrome
    webdriver.Chrome = lambda **k: made.append(chrome(**k)) or made[-1]
    hearing.clear_file()
    threading.Thread(target=ears.listen, daemon=True).start()
    end, heard = time.time() + 90, ""
    while time.time() < end and not heard:
        time.sleep(1)
        if made:
            try:
                made[0].execute_script("var o = document.getElementById('output'); if (o) o.textContent = 'open youtube'")
            except Exception:
                pass
        heard = hearing.INPUT.read_text(encoding="utf-8")
    check("Chrome opens and its words reach Jarvis", heard == "open youtube", heard or "nothing heard")
    if made:
        made[0].quit()

print(f"\n{len(failed)} failed" if failed else "\nAll passed")
sys.stdout.flush()
os._exit(1 if failed else 0)
