from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys
import pyperclip
import time
from dotenv import load_dotenv
import os


from mod_1 import get_top_chat,get_last_message,is_own_message,wait_loader
from mod_2 import detect_message_type ,send_reply
from mod_3 import process_text_message , process_media_message

from ai_abc import gem

load_dotenv()

USERNAME = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
wait = WebDriverWait(driver, 30)

# open login page
driver.get("https://bot.greentickapi.com")

# wait username field
username_box = wait.until(
    EC.presence_of_element_located(
        (By.XPATH, '//input[@formcontrolname="username"]')
    )
)

username_box.send_keys(USERNAME)

# password field
password_box = driver.find_element(
    By.XPATH, '//input[@formcontrolname="password"]'
)

password_box.send_keys(PASSWORD)

# login button click
login_btn = driver.find_element(
    By.XPATH, '//input[@value="Sign In"]'
)

login_btn.click()

print("Login successful...")

# wait dashboard load
time.sleep(5)

# open chat directly
driver.get(
    "https://bot.greentickapi.com/team-inbox/chat?id=6131777328"
)

print("Chat page opened...")

wait.until(
    EC.invisibility_of_element_located(
        (By.CLASS_NAME, "navigation-loader-backdrop")
    )
)

unread_tab = wait.until(
    EC.element_to_be_clickable(
        (By.XPATH, '//strong[contains(text(),"Unread")]/ancestor::a')
    )
)

unread_tab.click()

time.sleep(10)
last_seen_message = None


while True:

    try:
        wait_loader(driver)
        top_chat = get_top_chat(wait)

        top_chat.click()

        print("Opened top unread chat")

        time.sleep(3)

        last_message = get_last_message(driver)

        if is_own_message(last_message):
            print("Own message detected — skipping")
            time.sleep(2)
            continue

        msg_type, content = detect_message_type(last_message)

        if msg_type == "media":
            process_media_message(wait)
            continue

        if msg_type == "text":
            process_text_message(wait, content)
            continue

        print("Unknown message format")
        manual = input("Manual reply likho: ")
        send_reply(wait, manual)

        time.sleep(3)

    except Exception as e:

        print("No unread chats left ✅", e)

        break


# while True:
#     try:

#         # open top chat
#         top_chat = wait.until(
#             EC.element_to_be_clickable(
#                 (By.XPATH,
#                  '(//ul[contains(@class,"chat-list")]//a[contains(@class,"selected-chat")])[1]')
#             )
#         )

#         top_chat.click()
#         print("Opened top unread chat")

#         time.sleep(3)

#         messages = driver.find_elements(
#             By.XPATH,
#             '//div[contains(@class,"conversation-list")]'
#         )

#         # only last message check karo
#         last_message = messages[-1]

#         # detect LEFT or RIGHT message
#         msg_class = last_message.find_element(
#             By.XPATH, './ancestor::li'
#         ).get_attribute("class")


#         # agar RIGHT message hai → ignore
#         if "right" in msg_class:
#             print("Own message detected — skipping")
#             time.sleep(2)
#             continue


#         # ab ye USER message hai
#         text = last_message.find_elements(
#             By.XPATH,
#             './/span[contains(@class,"font-size-13")]'
#         )
#         print(text)
#         image = last_message.find_elements(By.XPATH, './/img')

#         pdf = last_message.find_elements(
#             By.XPATH,
#             './/a[contains(@href,".pdf")]'
#         )

#         video = last_message.find_elements(By.XPATH, './/video')


#         # USER ne media bheja
#         if image or pdf or video:
#             print("USER MEDIA DETECTED ❗ Manual reply required")
#             input("Manual reply bhejo phir Enter dabao...")
#             continue


#         # USER ne text bheja
#         if text:

#             user_msg = text[0].text
#             print("USER:", user_msg)

#             reply = gem(user_msg)
#             print(reply)
#             if reply.strip() == "HUMAN_REQUIRED":
#                 print("AI unsure ❗ Manual reply required")
#                 input("Manual reply bhejo phir Enter dabao...")
#                 continue


#             textarea = wait.until(
#                 EC.presence_of_element_located(
#                     (By.XPATH,
#                      '//textarea[@formcontrolname="message"]')
#                 )
#             )

#             textarea.clear()
#             pyperclip.copy(reply)
#             textarea.click()
#             textarea.send_keys(Keys.CONTROL, 'v')
#             input("Enter Click karo fir reply jayaga...")
#             send_btn = wait.until(
#                 EC.element_to_be_clickable(
#                     (By.XPATH,
#                      '//button[contains(@class,"btn-send")]')
#                 )
#             )

#             send_btn.click()

#             print("Reply sent ✅")


#         else:
#             print("Unknown format — manual check needed")
#             pyperclip.copy(a)
#             textarea = wait.until(
#                 EC.presence_of_element_located(
#                     (By.XPATH,
#                      '//textarea[@formcontrolname="message"]')
#                 )
#             )
#             a = input("reply lik yaha pe bhai:- ")
#             textarea.clear()
#             textarea.click()
#             pyperclip.copy(a)
#             textarea.send_keys(Keys.CONTROL, 'v')
#             input("Enter Click karo fir reply jayaga...")
#             send_btn = wait.until(
#                 EC.element_to_be_clickable(
#                     (By.XPATH,
#                      '//button[contains(@class,"btn-send")]')
#                 )
#             )
            


#         time.sleep(3)

#     except Exception as e:
#         print("No unread chats left ✅", e)
#         break
# while True:
#     try:
#         # chat = wait.until(
#         #     EC.element_to_be_clickable(
#         #         (By.XPATH, '//a[contains(@class,"selected-chat")]')
#         #     )
#         # )

#         # chat.click()

#         contact_name = "Shyam Shringar"

#         chat = wait.until(
#             EC.element_to_be_clickable(
#                 (By.XPATH, f'contains(text(),"{contact_name}")]/ancestor::a')
#             )
#         )

#         chat.click()
#         textarea = wait.until(
#             EC.presence_of_element_located(
#                 (By.XPATH, '//textarea[@formcontrolname="message"]')
#             )
#         )

#         textarea.clear()
#         textarea.send_keys("Automated message from AI agent 🚀")

#         send_btn = wait.until(
#             EC.element_to_be_clickable(
#                 (By.XPATH, '//button[contains(@class,"btn-send")]')
#             )
#         )

#         send_btn.click()

#         print("Message sent successfully ✅")

#         time.sleep(60)

#     except Exception as e:
#         print("Retrying:", e)
#         time.sleep(5)