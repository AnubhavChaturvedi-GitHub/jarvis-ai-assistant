from pycaw.pycaw import AudioUtilities
from TextToSpeech.Fast_DF_TTS import speak


def get_volume_windows():
    speak(f"The volume is at {round(AudioUtilities.GetSpeakers().volume_percent)} percent.")


def set_volume_windows(percentage):
    AudioUtilities.GetSpeakers().volume_percent = percentage
    speak(f"Volume set to {percentage} percent.")
