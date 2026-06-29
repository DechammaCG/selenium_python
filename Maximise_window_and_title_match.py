import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

#service_ob = Service('/Users/dechammacg/Documents/drivers/chromedriver-mac-arm64/chromedriver')
#driver = webdriver.Chrome(service=service_ob)
#driver.get("https://www.youtube.com")

driver = webdriver.Safari()
#driver.get('https://qabrains.com/practice-site')
driver.get('https://www.google.com/')
#time.sleep(10)
#driver.maximize_window()
print(driver.title)
#assert driver.title == 'Automation Testing Practice Website for QA | QA Brains' ,'title does not match'

search = driver.find_element(by=By.NAME,value='q')
search.send_keys('qa')
time.sleep(5)

#driver.minimize_window()
#time.sleep(5)

driver.quit()