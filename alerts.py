
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

#service_ob = Service('/Users/dechammacg/Documents/drivers/chromedriver-mac-arm64/chromedriver')
#driver = webdriver.Chrome(service=service_ob)
#driver.get("https://www.youtube.com")

driver = webdriver.Chrome()
#driver.get('https://qabrains.com/practice-site')
driver.get('https://the-internet.herokuapp.com/javascript_alerts')
time.sleep(5)

alert1= driver.find_element(By.XPATH, "//button[normalize-space()='Click for JS Prompt']")
alert1.click()
time.sleep(5)
alert_box= driver.switch_to.alert
name='dechamma'
alert_box.send_keys(name)
time.sleep(5)
alert_box.accept()


message= driver.find_element(By.XPATH, "//p[@id='result']")
print(message.text)
assert message.text == 'You entered: fdffgf' , 'wrong message'
