# python jarvis.py                  speak to Jarvis (Windows, Chrome, a microphone)
# python jarvis.py --type           type instead of speaking
# python jarvis.py --type --quiet   type, and Jarvis only writes
import random
import sys
import threading
from Alert import Alert
from Data.DLG_Data import offline_dlg, online_dlg
from internet_check import is_Online
from TextToSpeech import Fast_DF_TTS as voice


def type_loop():
    import hearing
    from co_brain import handle
    hearing.typed = True
    print("Type a command, for example: open youtube   check weather in Delhi   Jarvis, who are you?")
    print("Type exit to stop.")
    while True:
        try:
            text = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            return
        if text.lower() in ("exit", "quit"):
            return
        if text and not handle(text):
            print("(No command. Say \"Jarvis, ...\" for a question.)")


def main(typing=False):
    if not is_Online():
        Alert(random.choice(offline_dlg))
        return
    from Automation.Battery import check_plug
    from Time_Operations.throw_alert import check_schedule
    voice.speak(random.choice(online_dlg))
    for job in (check_plug, check_schedule):
        threading.Thread(target=job, daemon=True).start()
    if typing:
        type_loop()
        return
    from co_brain import check_inputs
    from NetHyTechSTT.listen import listen
    threading.Thread(target=check_inputs, daemon=True).start()
    try:
        listen()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    voice.QUIET = "--quiet" in sys.argv
    main("--type" in sys.argv)
