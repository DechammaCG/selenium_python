from selenium import webdriver
import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://the-internet.herokuapp.com/drag_and_drop')
time.sleep(3)

source = driver.find_element(By.ID, 'column-a')
dest = driver.find_element(By.ID, 'column-b')

actions = ActionChains(driver)
actions.drag_and_drop(source, dest).perform()

time.sleep(3)

driver.quit()