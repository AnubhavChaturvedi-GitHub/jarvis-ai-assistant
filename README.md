<picture>
  <source media="(min-width: 640px) and (prefers-color-scheme: dark)" srcset=".github/readme/banner-dark.svg">
  <source media="(min-width: 640px) and (prefers-color-scheme: light)" srcset=".github/readme/banner-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/banner-dark-phone.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/readme/banner-light-phone.svg">
  <img alt="Jarvis: Talk to your PC. A voice assistant in Python for Windows. You speak, it presses the keys and answers out loud." src=".github/readme/banner-light.svg" width="100%">
</picture>

<img alt="Windows" src=".github/readme/pill-windows.svg" height="26"> <img alt="Python 3.12" src=".github/readme/pill-python-3-12.svg" height="26"> <img alt="GPL v3" src=".github/readme/pill-gpl-v3.svg" height="26"> <img alt="From 2024" src=".github/readme/pill-from-2024.svg" height="26">

> **Two ways in.** Your first Jarvis takes two minutes, in one file. The big one below is from 2024 and was repaired: now he thinks with a service that you choose, and speaks with the voice of your own PC.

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

## The big one, from 2024, repaired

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
  <img alt="How it works: 1. You speak: A small Chrome window turns your voice into text. 2. It reads: The text goes to input.txt. Simple word rules find the command. 3. It acts: It presses keys, opens apps and websites, saves alarms. 4. It answers: The voice of your own PC speaks the reply." src=".github/readme/how-light.svg" width="100%">
</picture>

<img alt="The Jarvis window from October 2024: a glowing blue orb on a dark circuit background" src=".github/readme/jarvis-2024.jpg" width="100%">

<sub>The window from `ui.py`, October 2024.</sub>

### Start it

You need Windows, Python 3.12 or 3.13 and Google Chrome.

**1. Get it.**

```bash
git clone --depth 1 https://github.com/AnubhavChaturvedi-GitHub/jarvis-ai-assistant.git
cd jarvis-ai-assistant
python setup.py
```

**2. Give him a brain.** `setup.py` made a file `settings.txt`. Write your own key into it. The file stays on your computer.

| `SERVICE =` | Key | Good to know |
|:--|:--|:--|
| `groq` | [free](https://console.groq.com/keys) | Very fast |
| `gemini` | [free](https://aistudio.google.com/apikey) | By Google |
| `openrouter` | [free](https://openrouter.ai/keys) | Many free models |
| `ollama` | none | Runs on your own computer, with [Ollama](https://ollama.com) |
| an address | yours | Any service that speaks the OpenAI format |

Free keys have a daily limit. Jarvis tells you when it is used up.

**3. Talk to him, or type.**

```bash
python jarvis.py
```

```bash
python jarvis.py --type
```

### Try these five first

| Say or type | What happens |
|:--|:--|
| "Jarvis, why is the sky blue?" | He answers out loud and remembers the last six questions |
| "open youtube" | The website opens. He knows 175 names |
| "check weather in Delhi" | Real weather from [Open-Meteo](https://open-meteo.com), no key |
| "tell me to study at 9:30 pm" | He reminds you once, at 9:30 pm |
| "generate image a red bicycle" | A picture by [Pollinations](https://pollinations.ai), no key |

### More commands

| Say | What happens |
|:--|:--|
| "open notepad", "close" | Opens a program, closes the window in front |
| "open new tab", "close tab", "go back", "zoom in", "refresh page" | The keys of your browser |
| "scroll down", "scroll to top" | Moves the page |
| "play", "pause", "seek forward 10 seconds", "next video" | Keys for YouTube |
| "play music" | Asks for the song, then opens it on YouTube |
| "search in google best python books" | Opens the search |
| "set alarm at 7 am" | One alarm, once |
| "what is this" | Takes one photo and says what it sees. Needs a model that can see |
| "send message on whatsapp" | Asks who and what, repeats it, and sends only after your "yes" |
| "check battery", "set volume level 40", "set brightness percentage 60" | Your PC |

"Jarvis" is only needed for questions. Everything else works without the name.

### What was tested

| Part | How |
|:--|:--|
| Commands | 26 December 2026: every sentence on this page and 50 more, with a recorder in place of the keyboard |
| Weather, pictures, reminders | With the real services |
| Answers | With a real service in the same format. At Groq, Gemini and OpenRouter only the message for a wrong key |
| Start on Windows | On a real Windows machine at GitHub with Python 3.12 and 3.13, on 2 January 2027: install, questions to a stand-in service, weather, reminders, the Windows voice, corner message, the Chrome window. [Runs again on every change](tests/windows_start.py) |
| Your own microphone, camera, volume and brightness on Windows | **Not yet** |

If something stops you on Windows, please open an issue with the last lines you see.

## Good to know

- He listens all the time while he runs. Close the small Chrome window to stop him.
- Chrome sends your voice to its online speech service. Your questions go to the service you chose.
- The photo of "what is this" is sent to that service too. It is not saved on your disk.
- He presses keys in the window that is in front. Save your work before you try it.
- Reminders, pictures and contacts are in the folder `my_files`. Git ignores it.
- For a Mac there is [PC-Automation](https://github.com/AnubhavChaturvedi-GitHub/PC-Automation).

## Licence

[GNU GPL v3](LICENSE). Inspired by the assistant in the Iron Man films, not connected to Marvel.

---

<sub>The disc on top is a row of still drawings and one line of CSS. <a href="https://github.com/AnubhavChaturvedi-GitHub">See how it moves</a>. Made by Anubhav Chaturvedi in Bengaluru, India · <a href="https://www.youtube.com/@NetHyTech">YouTube</a> · <a href="https://www.linkedin.com/in/anubhav-chaturvedi-/">LinkedIn</a></sub>
