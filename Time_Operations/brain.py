# Reminders: "tell me to study at 9:30 pm", "set alarm at 7 am". One line per reminder: 21:30 = study
import re
from settings import REMINDERS

TIME = re.compile(r"\b(\d{1,2})(?:[:.](\d{2}))?\s*([ap])\.?\s?m\b\.?|\b(\d{1,2}):(\d{2})\b", re.I)


def find_time(text):
    """("21:30", text without the time) or (None, text)"""
    m = TIME.search(text)
    if not m:
        return None, text
    if m[3]:
        hour, minute = int(m[1]), int(m[2] or 0)
        if not 1 <= hour <= 12:
            return None, text
        hour = hour % 12 + (12 if m[3].lower() == "p" else 0)
    else:
        hour, minute = int(m[4]), int(m[5])
    if hour > 23 or minute > 59:
        return None, text
    return f"{hour:02d}:{minute:02d}", (text[:m.start()] + text[m.end():]).strip()


def spoken(clock):
    hour, minute = map(int, clock.split(":"))
    return f"{hour % 12 or 12}{f':{minute:02d}' if minute else ''} {'pm' if hour > 11 else 'am'}"


def save(clock, what):
    with open(REMINDERS, "a", encoding="utf-8") as file:
        file.write(f"{clock} = {what}\n")


def input_manage(text):
    clock, rest = find_time(text)
    if not clock:
        return "At what time? Say for example: tell me to study at 9:30 pm."
    what = re.sub(r"^(tell me|remind me)\s*(to|about|that)?\s*", "", rest)
    what = re.sub(r"\s*\bat\s*$", "", what).strip() or "your reminder"
    save(clock, what)
    return f"I will tell you at {spoken(clock)}: {what}."


def input_manage_Alam(text):
    clock, _ = find_time(text)
    if not clock:
        return "At what time? Say for example: set alarm at 7 am."
    save(clock, "ALARM")
    return f"The alarm is set for {spoken(clock)}."
