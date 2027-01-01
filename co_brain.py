# Decides what a sentence means and who does it.
import re
import hearing
from Automation.Automation_Brain import Auto_main_brain
from Brain.brain import Main_Brain
from Features.create_file import create_file
from TextToSpeech.Fast_DF_TTS import speak
from TextToImage.gen_image import generate_image
from Time_Operations.brain import find_time, input_manage, input_manage_Alam
from Vision.Vbrain import vision_brain
from Weather_Check.check_weather import get_weather_by_address
from Whatsapp_automation.wa import send_msg_wa

# After "Jarvis, ..." only sentences that begin like this are commands, the rest is a question.
COMMANDS = ("open", "close", "search", "play", "pause", "stop", "scroll", "zoom", "go back", "go forward", "refresh",
            "switch to", "volume", "seek", "check", "set", "create", "generate image", "send message", "tell me",
            "remind me", "what is this", "what can you see")


def number(text):
    found = re.search(r"\d+", text)
    return max(0, min(100, int(found[0]))) if found else None


def command(text):
    """Does the command. Gives back False when the sentence is no command."""
    if text.startswith(("tell me", "remind me")):
        if not find_time(text)[0] and text.startswith("tell me"):
            return False                                # "tell me a joke" is a question
        speak(input_manage(text))
    elif text.startswith("set alarm"):
        speak(input_manage_Alam(text))
    elif text.startswith("create") and "file" in text:
        create_file(text)
        speak("The file is there.")
    elif "mobile camera" in text or "phone camera" in text:
        speak(vision_brain(phone=True))
    elif text.startswith(("what is this", "what can you see")):
        speak(vision_brain())
    elif "weather in " in text or text.startswith("check weather"):
        speak(get_weather_by_address(text.partition("weather in ")[2]))
    elif "message on whatsapp" in text:
        speak(send_msg_wa())
    elif text.startswith("generate image"):
        speak("One moment, sir.")
        speak(generate_image(text.replace("generate image", "", 1)))
    elif "check mike" in text or "check mic" in text:
        from Features.mike_health import mike_health
        mike_health()
    elif "check speaker" in text:
        speak("If you can hear this, your speaker works, sir.")
    elif "check brightness" in text:
        from Features.br_persentage import check_br_persentage
        check_br_persentage()
    elif "set brightness" in text and number(text) is not None:
        from Features.set_br import set_brightness_windows
        set_brightness_windows(number(text))
    elif "check volume" in text:
        from Features.set_get_volume import get_volume_windows
        get_volume_windows()
    elif "set volume" in text and number(text) is not None:
        from Features.set_get_volume import set_volume_windows
        set_volume_windows(number(text))
    elif "check running app" in text:
        from Features.check_running_app import check_running_app
        check_running_app()
    else:
        return Auto_main_brain(text)
    return True


def handle(text):
    """One sentence in, one action or answer out."""
    text = " ".join(text.lower().split())
    called = re.search(r"\bjarvis\b", text)
    rest = re.sub(r"^(hey |ok |okay )?jarvis\b[ ,.!]*", "", text)
    try:
        if called:
            if not rest:
                speak("Yes, sir?")
            elif not ((rest.startswith(COMMANDS) or "weather in " in rest) and command(rest)):
                speak(Main_Brain(rest))
            return True
        return command(text)
    except ImportError as e:
        speak(f"For this I need one more library: {e.name}. On Windows, setup dot py installs it.")
    except Exception as e:                              # one broken command must not stop Jarvis
        print("Error:", type(e).__name__, e)
        speak("That did not work, sir.")
    return True


def check_inputs():
    hearing.clear_file()
    while True:
        handle(hearing.next_text())
