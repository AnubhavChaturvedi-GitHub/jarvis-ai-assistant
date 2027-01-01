# Commands that press keys, open websites and open programs.
import threading
import time
import webbrowser
from urllib.parse import quote_plus
import hearing
from Automation.Battery import check_percentage
from Automation.Web_Open import find_websites, openweb
from Automation.open_App import open_App
from Automation.scrool_system import perform_scroll_action
from Automation.tab_automation import perform_browser_action
from Automation.Youtube_play_back import perform_media_action
from TextToSpeech.Fast_DF_TTS import speak


def together(sentence, action, *args):
    """Speaks and acts at the same time."""
    voice = threading.Thread(target=speak, args=(sentence,))
    voice.start()
    action(*args)
    voice.join()


def play_music_on_youtube(song):
    import pywhatkit
    pywhatkit.playonyt(song)


def search_here(text):
    """Writes into the search field of the page in front ("/" works on YouTube, GitHub and others)."""
    import pyautogui as gui
    gui.press("/")
    time.sleep(0.3)
    gui.write(text, interval=0.02)
    gui.press("enter")


def Open_Brain(text):
    name = text.replace("open website named", "").replace("open", "", 1).replace("website", "").strip(" .")
    if not name:
        speak("What should I open, sir?")
    elif find_websites(name) and not text.endswith((" app", " application")):
        together(f"Opening {name}.", openweb, name)
    elif "website" in text:
        speak(f"I do not know the website {name}. Say: search in google {name}.")
    else:
        name = name.removesuffix(" app").removesuffix(" application")
        together(f"Opening {name}.", open_App, name)


def Auto_main_brain(text):
    """Does the command. Gives back False when the sentence is no command."""
    if perform_browser_action(text):                    # first, because "open new tab" also starts with open
        return True
    if text.startswith("open"):
        Open_Brain(text)
    elif text.startswith("close"):
        import pyautogui
        pyautogui.hotkey("alt", "f4")
    elif "play music on spotify" in text or "play some music" in text:
        from Automation.playmusic_Sfy import play_music_on_spotify
        speak("Which song do you want to play, sir?")
        song = hearing.next_text(30)
        if song:
            play_music_on_spotify(song)
    elif "play music" in text:
        speak("Which song do you want to play, sir?")
        song = hearing.next_text(30)
        if song:
            together(f"Playing {song}.", play_music_on_youtube, song)
    elif "check battery" in text:
        check_percentage()
    elif "search in google" in text or "search on google" in text:
        what = text.replace("search in google", "").replace("search on google", "").strip(" .")
        together(f"Searching for {what}.", webbrowser.open, "https://www.google.com/search?q=" + quote_plus(what))
    elif text.startswith("search"):
        what = text.replace("search", "", 1).strip(" .")
        together(f"Searching for {what}.", search_here, what)
    elif perform_media_action(text) or perform_scroll_action(text):
        pass
    elif text.startswith(("play", "stop", "pause")) and len(text.split()) < 4:      # "pause the video"
        import pyautogui
        pyautogui.press("space")
    else:
        return False
    return True
