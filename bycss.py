from selenium import webdriver
import time

from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://demowebshop.tricentis.com/')

time.sleep(5)

search_bar = driver.find_element(By.CSS_SELECTOR, '')