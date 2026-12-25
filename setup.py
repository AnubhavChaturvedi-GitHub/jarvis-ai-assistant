# python setup.py : installs the libraries and makes your settings.txt
import shutil
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
subprocess.run([sys.executable, "-m", "pip", "install", "-r", str(here / "requirements.txt")], check=True)
if not (here / "settings.txt").exists():
    shutil.copy(here / "settings.example.txt", here / "settings.txt")
print("\nReady. Put your own free key into settings.txt, then start:  python jarvis.py")
