import time
import psutil
from Alert import Alert
from TextToSpeech.Fast_DF_TTS import speak


def say(text):
    Alert(text)
    speak(text)


def check_plug():
    """Tells when the charger goes in or out, and once when the battery gets low."""
    battery = psutil.sensors_battery()
    if battery is None:             # a PC without a battery
        return
    plugged, warned = battery.power_plugged, 101
    while True:
        time.sleep(3)
        battery = psutil.sensors_battery()
        if battery is None:
            continue
        if battery.power_plugged != plugged:
            plugged, warned = battery.power_plugged, 101
            say("Charging started." if plugged else "Charging stopped.")
        for level in (5, 10, 20):
            if not plugged and battery.percent <= level < warned:
                warned = level
                say(f"Sir, only {int(battery.percent)} percent battery is left. Please charge.")
                break


def check_percentage():
    battery = psutil.sensors_battery()
    speak("This PC has no battery." if battery is None else f"The battery is at {int(battery.percent)} percent.")
