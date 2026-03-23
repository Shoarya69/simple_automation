import time
import pyperclip
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from ai_abc import gem
from mod_2 import send_reply

def process_text_message(wait, user_msg):

    print("USER:", user_msg)

    ai_reply = gem(user_msg)

    print("AI SUGGESTED:", ai_reply)

    if ai_reply.strip() == "HUMAN_REQUIRED":
        manual = input("Manual reply likho: ")
        send_reply(wait, manual)
        return

    send_reply(wait, ai_reply)


def process_media_message(wait):
    print("MEDIA MESSAGE DETECTED ❗")
    manual = input("Manual reply likho: ")
    send_reply(wait, manual)
    
