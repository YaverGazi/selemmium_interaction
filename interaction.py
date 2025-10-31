from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
services= Service(ChromeDriverManager().install())
driver=webdriver.Chrome(service=services)
driver.get("https://www.n11.com/")

searchinput=driver.find_element(By.ID,'searchData')
searchinput.send_keys('handy')

while True:
    time.sleep(1)