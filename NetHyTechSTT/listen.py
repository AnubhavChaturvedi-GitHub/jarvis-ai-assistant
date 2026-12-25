# The ears: a small Chrome window turns your voice into text (Web Speech API of Chrome).
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time
import hearing
from TextToSpeech.Fast_DF_TTS import LAST, LOCK

PAGE = "https://allorizenproject1.netlify.app/"


def listen():
    options = webdriver.ChromeOptions()
    options.add_argument("--use-fake-ui-for-media-stream")      # allows the microphone without a question
    options.add_argument("--window-size=420,320")
    driver = webdriver.Chrome(options=options)                  # Selenium fetches the driver that fits your Chrome
    try:
        driver.get(PAGE)
        WebDriverWait(driver, 20).until(EC.element_to_be_clickable((By.ID, "startButton"))).click()
        output = driver.find_element(By.ID, "output")
        print("Listening... leave the small Chrome window open. (NetHyTech on YouTube)")
        while True:
            text = output.text.strip()
            if text:
                driver.execute_script("arguments[0].textContent = ''", output)   # so the same words count again
                if not LOCK.locked() and time.time() - LAST[0] > 1:     # Jarvis does not listen to himself
                    print("You:", text)
                    hearing.write(text)
            time.sleep(0.2)
    except WebDriverException as e:
        print("The ears stopped:", str(e).splitlines()[0])
        print("You can still type:  python jarvis.py --type")
    finally:
        driver.quit()
