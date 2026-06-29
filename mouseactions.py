
import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

#service_ob = Service('/Users/dechammacg/Documents/drivers/chromedriver-mac-arm64/chromedriver')
#driver = webdriver.Chrome(service=service_ob)
#driver.get("https://www.youtube.com")

driver = webdriver.Chrome()
#driver.get('https://qabrains.com/practice-site')
driver.get('https://www.google.com/')
time.sleep(5)

textbox = driver.find_element(By.XPATH, "//textarea[@id='APjFqb']")
textbox.send_keys('dechamma')
time.sleep(5)
mouseclick = ActionChains(driver)

#double click
mouseclick.double_click(textbox).perform()
time.sleep(3)

#right click
mouseclick.context_click(textbox).perform()
time.sleep(3)
