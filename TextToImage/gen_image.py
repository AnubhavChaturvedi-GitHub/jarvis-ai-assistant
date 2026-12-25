# A picture from words, by pollinations.ai: free, no key.
import re
import time
import webbrowser
from urllib.parse import quote
import requests
from settings import DATA


def generate_image(text):
    text = text.strip(" .?!")
    if not text:
        return "What should be in the picture? Say for example: generate image a red bicycle."
    try:
        reply = requests.get("https://image.pollinations.ai/prompt/" + quote(text, safe=""), timeout=120)
    except requests.RequestException:
        return "I cannot reach the picture service right now."
    if reply.status_code != 200 or not reply.headers.get("content-type", "").startswith("image/"):
        print("Status", reply.status_code)
        return "The picture service did not answer. Please try again later."
    name = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:40] or "picture"
    file = DATA / f"{name}-{int(time.time())}.jpg"
    file.write_bytes(reply.content)
    webbrowser.open(file.as_uri())
    return "Your picture is ready, sir."
