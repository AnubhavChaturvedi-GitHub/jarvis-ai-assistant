# A small message in the corner of the screen (Windows). Elsewhere it is only written.
import re
import sys


def Alert(text):
    if sys.platform != "win32":
        print("[message]", text)
        return
    text = re.sub(r"[^\w\s.,:;!?%'-]", "", str(text))         # only plain text goes into the message
    from winotify import Notification, audio
    toast = Notification(app_id="J.A.R.V.I.S.", title=text, duration="long")
    toast.set_audio(audio.Default, loop=False)
    toast.show()
