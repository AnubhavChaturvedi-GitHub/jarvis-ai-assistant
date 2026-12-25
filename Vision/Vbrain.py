# The eyes: one photo from the camera, one question about it. The photo is never saved to disk.
import base64
from Brain.brain import ask
from settings import get

QUESTION = "Say in one or two short spoken sentences what you see. If there is text in the picture, read it out."


def take_picture(source=0):
    import cv2
    camera = cv2.VideoCapture(source)
    try:
        frame = None
        for _ in range(8):              # the first pictures of a camera are often black
            ok, picture = camera.read()
            if ok:
                frame = picture
        if frame is None:
            return None
        ok, jpg = cv2.imencode(".jpg", frame)
        return base64.b64encode(jpg.tobytes()).decode() if ok else None
    finally:
        camera.release()


def vision_brain(phone=False):
    source = get("PHONE_CAMERA") if phone else 0
    if source == "":
        return "I do not know your phone camera yet. Write its address into settings dot txt."
    picture = take_picture(source)
    if not picture:
        return "I cannot get a picture from the camera."
    ok, answer = ask([{"role": "user", "content": [
        {"type": "text", "text": QUESTION},
        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{picture}"}}]}], picture=True)
    return answer
