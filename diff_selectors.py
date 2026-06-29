import time

from selenium import webdriver
#from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

#service_ob = Service('/Users/dechammacg/Documents/drivers/chromedriver-mac-arm64/chromedriver')
#driver = webdriver.Chrome(service=service_ob)
#driver.get("https://www.youtube.com")

driver = webdriver.Chrome()
driver.get('https://qabrains.com/practice-site')
#driver.get('https://www.google.com/')
time.sleep(5)
driver.maximize_window()


search = driver.find_element(by=By.XPATH,value="//a[@role='button']")
search.click()
time.sleep(5)
search_field = driver.find_element(by=By.XPATH,value="//input[@placeholder='Search ...']")
search_field.send_keys('qa')
time.sleep(2)
search_field.clear()
#email = driver.find_element(by=By.XPATH,value='email[3]')
#email.send_keys('dechamma')
#email.clear()

time.sleep(5)


#driver.minimize_window()
#time.sleep(5)

driver.quit()