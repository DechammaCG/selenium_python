from selenium import webdriver
import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://the-internet.herokuapp.com/iframe')
time.sleep(3)

iframe1_element = driver.find_element(By.XPATH, "//iframe[@id='mce_0_ifr']")
driver.switch_to.frame(iframe1_element)

textfield = driver.find_element(By.XPATH, "//p[text()= 'Your content goes here.']")
textfield.send_keys('hi dechamma')
time.sleep(3)