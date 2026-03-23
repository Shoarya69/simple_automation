import time
import pyperclip
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC


def detect_message_type(msg):

    text = msg.find_elements(
        By.XPATH,
        './/span[contains(@class,"font-size-13")]'
    )

    image = msg.find_elements(By.XPATH, './/img')
    pdf = msg.find_elements(By.XPATH, './/a[contains(@href,".pdf")]')
    video = msg.find_elements(By.XPATH, './/video')

    if image or pdf or video:
        return "media", None

    if text:
        return "text", text[0].text

    return "unknown", None


def send_reply(wait, reply):

    textarea = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, '//textarea[@formcontrolname="message"]')
        )
    )

    textarea.clear()

    pyperclip.copy(reply)

    textarea.click()
    textarea.send_keys(Keys.CONTROL, 'v')

    confirm = input("Send reply? (Enter=yes / edit=text / skip=s / p= 🙏): ")

    if confirm == "s":
        print("Skipped sending")
        return
    if confirm == "p":
        confirm = "🙏"

    if confirm.strip() != "":
        reply = confirm
        pyperclip.copy(reply)
        textarea.clear()
        textarea.click()
        textarea.send_keys(Keys.CONTROL, 'v')

    send_btn = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH,
             '//button[contains(@class,"btn-send")]')
        )
    )

    send_btn.click()

    print("Reply sent ✅")