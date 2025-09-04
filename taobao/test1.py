import json
import time
from utils import create_chrome_driver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


browser = create_chrome_driver()
browser.get('http://login.taobao.com')

browser.implicitly_wait(10)
username_input = browser.find_element(By.CSS_SELECTOR, '#fm-login-id')
username_input.send_keys('13873171733')
password_input = browser.find_element(By.CSS_SELECTOR, '#fm-login-password')
password_input.send_keys('tt030519')
login_button = browser.find_element(By.CSS_SELECTOR, '#login-form > div.fm-btn > button')
login_button.click()

wait_obj = WebDriverWait(browser, 10)
time.sleep(90)
with open('taobao2.json','w') as file:
    json.dump(browser.get_cookies(), file)

