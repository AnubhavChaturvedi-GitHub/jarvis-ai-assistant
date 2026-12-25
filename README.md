<picture>
  <source media="(min-width: 640px) and (prefers-color-scheme: dark)" srcset=".github/readme/banner-dark.svg">
  <source media="(min-width: 640px) and (prefers-color-scheme: light)" srcset=".github/readme/banner-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/banner-dark-phone.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/readme/banner-light-phone.svg">
  <img alt="Jarvis: Talk to your PC. A voice assistant in Python for Windows. You speak, it presses the keys and answers out loud." src=".github/readme/banner-light.svg" width="100%">
</picture>

<img alt="Windows" src=".github/readme/pill-windows.svg" height="26"> <img alt="Python 3.12" src=".github/readme/pill-python-3-12.svg" height="26"> <img alt="GPL v3" src=".github/readme/pill-gpl-v3.svg" height="26"> <img alt="From 2024" src=".github/readme/pill-from-2024.svg" height="26">

> **Jarvis is from 2024, and the web has moved on.** It needs a few small repairs before it runs again. The exact list is below, checked part by part on 26 December 2026.

## Say it, and it happens

<picture>
  <source media="(min-width: 640px)" srcset=".github/readme/say.svg">
  <img alt="Terminal: You: open website youtube github / opens youtube.com and github.com / You: scroll down / presses the down key / You: zoom in / presses Ctrl and + / You: go back / presses Alt and the left arrow / You: tell me to study at 9:30 pm / saves a reminder for 9:30 pm" src=".github/readme/say-phone.svg" width="100%">
</picture>

<sub>These are the real answers of the command rules in this repository, tested without pressing any key.</sub>

## How it works

<picture>
  <source media="(min-width: 640px) and (prefers-color-scheme: dark)" srcset=".github/readme/how-dark.svg">
  <source media="(min-width: 640px) and (prefers-color-scheme: light)" srcset=".github/readme/how-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/how-dark-phone.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/readme/how-light-phone.svg">
  <img alt="How it works: 1. You speak: A hidden Chrome window turns your voice into text. 2. It reads: The text goes to input.txt. Simple word rules find the command. 3. It acts: It presses keys, opens apps and websites, saves alarms. 4. It answers: The reply is spoken by an online voice." src=".github/readme/how-light.svg" width="100%">
</picture>

<img alt="The Jarvis window from October 2024: a glowing blue orb on a dark circuit background" src=".github/readme/jarvis-2024.jpg" width="100%">

<sub>The window from `ui.py`, October 2024.</sub>

## Bring it back to life

You need Windows, Python 3.12 and Google Chrome.

**1. Get it, with the library versions it was written for.** Newer ones removed a part that Jarvis needs.

```bash
git clone --depth 1 https://github.com/AnubhavChaturvedi-GitHub/jarvis-ai-assistant.git
cd jarvis-ai-assistant
pip install -r requirements.txt "webscout==8.2.3" "pyreqwest-impersonate==0.5.3" "setuptools<80"
```

**2. Fix the ears.** Replace `chromedriver.exe` with the [one that fits your Chrome](https://googlechromelabs.github.io/chrome-for-testing/); the file here is for Chrome 129. In `NetHyTechSTT/listen.py`, take out the line with `--headless=old`. New Chrome versions no longer have that mode.

**3. Set your folder.** These files still hold the path of my old computer: `Alert.py`, `Time_Operations/brain.py`, `Time_Operations/throw_alert.py`, `Brain/brain.py`.

**4. Start it.**

```bash
python jarvis.py
```

The library set was checked for Windows. A full start on Windows was not part of the December check, so if something else stops you, please open an issue.

## What answers today

| Part | Today | Note |
|:--|:--|:--|
| Command rules, 175 websites, keys | ✅ | English words, matched one by one |
| The voice of Jarvis | ❌ | The free online voice now asks for a key. Answers are still written on the screen |
| Speech page | ✅ | Opens. It needs the fix in step 2 to be used |
| Alarms and reminders | ⚠️ | Need step 3. Times at 10 o'clock are ignored |
| Chat: "Jarvis, ..." | ❌ | The chat service behind it no longer answers |
| Camera: "what is this" | ❌ | The picture service now asks for a key |
| "generate image" | ❌ | The free image service has closed |
| "check weather" | ❌ | Google changed its page |

## Want to help?

The five red parts are mostly one file each. Pull requests are welcome.

| File | What it must do |
|:--|:--|
| `TextToSpeech/Fast_DF_TTS.py` | Take text, say it. The voice that is built into Windows would do |
| `Brain/brain.py` | Take text, give text. Any chat model fits, also one on your own computer |
| `Vision/Vbrain.py` | Take a picture, give text |
| `TextToImage/gen_image.py` | Take text, save a picture |
| `Weather_Check/check_weather.py` | Take a place, give the weather from a real weather service |

## Good to know

- It listens all the time while it runs. The word "Jarvis" is only needed for the chat.
- It needs internet. Speech, voice and websites all go online.
- It is made for Windows. On a Mac it stops at the start. For a Mac there is [PC-Automation](https://github.com/AnubhavChaturvedi-GitHub/PC-Automation).
- "close tab" closes the whole window (Alt+F4).
- It presses keys in the window that is in front. Save your work before you try it.

## Licence

[GNU GPL v3](LICENSE). Inspired by the assistant in the Iron Man films, not connected to Marvel.

---

<sub>The disc on top is a row of still drawings and one line of CSS. <a href="https://github.com/AnubhavChaturvedi-GitHub">See how it moves</a>. Made by Anubhav Chaturvedi in Bengaluru, India · <a href="https://www.youtube.com/@NetHyTech">YouTube</a> · <a href="https://www.linkedin.com/in/anubhav-chaturvedi-/">LinkedIn</a></sub>
