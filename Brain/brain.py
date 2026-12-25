# The answers. Every service here speaks the same format, so one small function is enough.
import re
import requests
from settings import get

SERVICES = {
    "groq": ("https://api.groq.com/openai/v1", "openai/gpt-oss-120b", "qwen/qwen3.8-27b"),
    "gemini": ("https://generativelanguage.googleapis.com/v1beta/openai", "gemini-flash-latest", "gemini-flash-latest"),
    "openrouter": ("https://openrouter.ai/api/v1", "openrouter/free", "openrouter/free"),
    "ollama": ("http://localhost:11434/v1", "", ""),
}
RULES = ("You are Jarvis, a friendly voice assistant on a PC. Your answer is spoken out loud, "
         "so use one to three short sentences in plain words: no lists, no symbols, no code, no links.")
MEMORY = []                     # the last questions and answers, only while Jarvis runs


def service():
    name = get("SERVICE", "groq").lower()
    if name.startswith("http"):
        return name.rstrip("/"), "", ""
    return SERVICES.get(name, SERVICES["groq"])


def first_model(url, headers):
    """For Ollama and other addresses: take the first model that is there."""
    models = requests.get(url + "/models", headers=headers, timeout=10).json().get("data") or []
    return models[0]["id"] if models else ""


def ask(messages, picture=False):
    """Sends the messages and gives back (True, answer) or (False, what is wrong)."""
    url, words_model, picture_model = service()
    key = get("KEY")
    if not key and words_model:             # Ollama and your own address may work without a key
        return False, ("I have no key yet. Copy settings dot example dot txt to settings dot txt "
                       "and put your own free key inside.")
    headers = {"Authorization": f"Bearer {key}"} if key else {}
    try:
        model = (get("PICTURE_MODEL") or picture_model) if picture else ""
        model = model or get("MODEL") or words_model or first_model(url, headers)
        if not model:
            return False, "There is no model on this computer yet. Install one first, for example with ollama pull."
        reply = requests.post(url + "/chat/completions", headers=headers, timeout=90,
                              json={"model": model, "messages": messages})
    except requests.RequestException:
        return False, "I cannot reach the service that thinks for me."
    if reply.status_code in (401, 403) or (reply.status_code == 400 and "api key" in reply.text.lower()):
        return False, "My key was not accepted. Please check it in settings dot txt."
    if reply.status_code in (402, 429):
        return False, "The free limit is used up for now. Please ask me again a little later."
    if reply.status_code in (400, 404):
        print(reply.text[:400])
        return False, f"The model {model} did not take this. Write another model name in settings dot txt."
    try:
        text = reply.json()["choices"][0]["message"]["content"] or ""
    except (ValueError, KeyError, IndexError, TypeError):
        print("Status", reply.status_code, reply.text[:400])
        return False, "The service gave me no answer. Please try again."
    text = re.sub(r"(?s)<think>.*?</think>", "", text)      # some models think out loud
    text = re.sub(r"[*_#`]+", "", text).strip()
    return (True, text) if text else (False, "The service gave me an empty answer. Please try again.")


def Main_Brain(text):
    question = {"role": "user", "content": text}
    ok, answer = ask([{"role": "system", "content": RULES}] + MEMORY + [question])
    if ok:
        MEMORY.extend([question, {"role": "assistant", "content": answer}])
        del MEMORY[:-12]
    return answer
