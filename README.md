<picture>
  <source media="(min-width: 640px) and (prefers-color-scheme: dark)" srcset=".github/readme/banner-dark.svg">
  <source media="(min-width: 640px) and (prefers-color-scheme: light)" srcset=".github/readme/banner-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/banner-dark-phone.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/readme/banner-light-phone.svg">
  <img alt="Jarvis: Talk to your PC. A voice assistant in Python for Windows. You speak, it presses the keys and answers out loud." src=".github/readme/banner-light.svg" width="100%">
</picture>

<img alt="Windows" src=".github/readme/pill-windows.svg" height="26"> <img alt="Python 3.12" src=".github/readme/pill-python-3-12.svg" height="26"> <img alt="GPL v3" src=".github/readme/pill-gpl-v3.svg" height="26"> <img alt="From 2024" src=".github/readme/pill-from-2024.svg" height="26">

> **Two ways in.** Your first Jarvis takes two minutes and works today. The big one below is from 2024 and needs a few small repairs before it runs again. The exact list is there, checked part by part on 26 December 2026.

## Your first Jarvis, in two minutes

One file, nothing to install. You need Google Chrome on a computer, and a microphone.

**1. Make the file.** Open a text editor (Notepad is fine), paste this, and save it as `jarvis.html`. In Notepad choose "All files" when you save.

```html
<!doctype html>
<meta charset="utf-8">
<title>My first Jarvis</title>
<body style="background:#16110D; color:#FFF7E6; font:28px sans-serif; text-align:center; padding-top:20vh">
<button style="font-size:40px; padding:24px 60px; border-radius:99px">Start</button>
<p>Press Start and say: Hey Jarvis, what time is it?</p>

<script>
// What Jarvis can do. Left: a word you say. Right: what it answers.
const skills = {
  time:    () => 'It is ' + new Date().toLocaleTimeString('en', { timeStyle: 'short' }),
  battery: async () => 'Your battery is at ' + Math.round((await navigator.getBattery()).level * 100) + ' percent',
  light:   () => { Object.assign(document.body.style, { background: '#FFB700', color: '#16110D' }); return 'The light is on' },
  joke:    () => 'Why do Java programmers wear glasses? Because they do not see sharp',
}

// The ears: Chrome turns your voice into text.
const ears = new webkitSpeechRecognition()
ears.lang = 'en-IN'
ears.continuous = true

ears.onresult = async event => {
  const heard = event.results[event.results.length - 1][0].transcript.toLowerCase()
  if (!heard.includes('jarvis')) return
  const word = Object.keys(skills).find(w => heard.includes(w))
  say(word ? await skills[word]() : 'I heard you, but I have not learned that yet')
}

// The voice: your computer reads the answer out loud.
function say(answer) {
  document.querySelector('p').textContent = answer
  speechSynthesis.speak(new SpeechSynthesisUtterance(answer))
}

document.querySelector('button').onclick = () => ears.start()
</script>
```

**2. Open it.** Double-click the file. If another browser opens, right-click it and choose "Open with", then Chrome.

**3. Talk to it.** Press Start, allow the microphone, and say:

| Say | It answers |
|:--|:--|
| "Hey Jarvis, what time is it?" | The time |
| "Hey Jarvis, kitni battery hai?" | How full your battery is |
| "Hey Jarvis, turn on the light" | The page turns yellow |
| "Hey Jarvis, tell me a joke" | A joke about Java |

**4. Teach it something new.** Add one line under `joke`, save, and load the page again. Now ask: "Hey Jarvis, where is my tea?"

```js
  tea:     () => 'Your tea is ready in five minutes',
```

Good to know: Chrome sends your voice to Google to turn it into text. When nobody speaks for a while it stops listening. Then press Start again.

<sub>Checked on 26 December 2026 in Chrome 159 on a Mac: all these sentences, put in as text, and the spoken answers. Not checked: Windows, and your own voice. If Chrome does not catch your "Hey Jarvis", please open an issue.</sub>

**Next:** [Build a Real-Life JARVIS AI, Full Project Tutorial](https://www.youtube.com/watch?v=vcLatoXB_Ug) (70 minutes, in Hindi). It adds a face, a brain by Groq, a voice, and a browser that Jarvis can use.

## The big one, from 2024

A whole assistant for Windows, in Python: it opens apps and 175 websites, presses keys and keeps your alarms.

### Say it, and it happens

<picture>
  <source media="(min-width: 640px)" srcset=".github/readme/say.svg">
  <img alt="Terminal: You: open website youtube github / opens youtube.com and github.com / You: scroll down / presses the down key / You: zoom in / presses Ctrl and + / You: go back / presses Alt and the left arrow / You: tell me to study at 9:30 pm / saves a reminder for 9:30 pm" src=".github/readme/say-phone.svg" width="100%">
</picture>

<sub>These are the real answers of the command rules in this repository, tested without pressing any key.</sub>

### How it works

<picture>
  <source media="(min-width: 640px) and (prefers-color-scheme: dark)" srcset=".github/readme/how-dark.svg">
  <source media="(min-width: 640px) and (prefers-color-scheme: light)" srcset=".github/readme/how-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/how-dark-phone.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/readme/how-light-phone.svg">
  <img alt="How it works: 1. You speak: A hidden Chrome window turns your voice into text. 2. It reads: The text goes to input.txt. Simple word rules find the command. 3. It acts: It presses keys, opens apps and websites, saves alarms. 4. It answers: The reply is spoken by an online voice." src=".github/readme/how-light.svg" width="100%">
</picture>

<img alt="The Jarvis window from October 2024: a glowing blue orb on a dark circuit background" src=".github/readme/jarvis-2024.jpg" width="100%">

<sub>The window from `ui.py`, October 2024.</sub>

### Bring it back to life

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

### What answers today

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

### Want to help?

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
