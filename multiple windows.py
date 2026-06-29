from selenium import webdriver
import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://the-internet.herokuapp.com/windows')
time.sleep(3)

current_window = driver.current_window_handle

clickhere = driver.find_element(By.LINK_TEXT,'Click Here')
clickhere .click()
time.sleep(3)

all_windows = driver.window_handles
print('current window ',current_window)
print('all windows ',all_windows)
for window in all_windows:
    if window != current_window:
        driver.switch_to.window(window)
        print('switch to child window ',window)
        time.sleep(3)

time.sleep(3)

