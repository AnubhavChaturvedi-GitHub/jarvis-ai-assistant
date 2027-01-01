# Sends a WhatsApp message through WhatsApp Web. You must be signed in there in your browser.
# The people are in my_files/contacts.txt, one per line:  rahul = +91 and the number
import hearing
from settings import CONTACTS
from TextToSpeech.Fast_DF_TTS import speak


def contacts():
    if not CONTACTS.exists():
        return {}
    lines = [line.split("=", 1) for line in CONTACTS.read_text(encoding="utf-8-sig").splitlines() if "=" in line]
    return {name.strip().lower(): number.replace(" ", "") for name, number in lines if name.strip()}


def send_msg_wa():
    people = contacts()
    if not people:
        return "I know nobody yet. Write your people into the file contacts dot txt in the folder my files."
    speak("Who do you want to send it to, sir?")
    answer = hearing.next_text(30)
    name = next((n for n in people if n in answer), None)
    if not name:
        return "I do not have this person in contacts dot txt."
    speak(f"What is the message for {name}?")
    message = hearing.next_text(60)
    if message.startswith("message is"):
        message = message[len("message is"):].strip()
    if not message:
        return "I heard no message, so I sent nothing."
    speak(f"I send to {name}: {message}. Say yes.")
    if not hearing.next_text(20).startswith("yes"):
        return "I sent nothing."
    import pywhatkit
    pywhatkit.sendwhatmsg_instantly(people[name], message)
    return "The message is on its way."
