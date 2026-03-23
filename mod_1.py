import time
import pyperclip
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

def wait_loader(driver):

    try:
        driver.execute_script("""
            return new Promise(resolve => {
                const interval = setInterval(() => {
                    const loader = document.querySelector('.navigation-loader-backdrop');
                    if (!loader) {
                        clearInterval(interval);
                        resolve();
                    }
                }, 300);
            });
        """)
    except:
        pass


def get_top_chat(wait):

     return wait.until(
        EC.presence_of_element_located(
            (By.XPATH,
             '(//span[contains(@class,"bg-unread")]/ancestor::a)[1]')
        )
    )


def get_last_message(driver):
    messages = driver.find_elements(
        By.XPATH,
        '//div[contains(@class,"conversation-list")]'
    )
    return messages[-1]


def is_own_message(msg):
    msg_class = msg.find_element(
        By.XPATH, './ancestor::li'
    ).get_attribute("class")

    return "right" in msg_class