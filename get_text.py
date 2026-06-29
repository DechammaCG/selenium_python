import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

#service_ob = Service('/Users/dechammacg/Documents/drivers/chromedriver-mac-arm64/chromedriver')
#driver = webdriver.Chrome(service=service_ob)
#driver.get("https://www.youtube.com")

driver = webdriver.Chrome()
#driver.get('https://qabrains.com/practice-site')
driver.get('https://demowebshop.tricentis.com/books')
time.sleep(5)
sortby_dropdown = driver.find_element(By.ID, 'products-orderby')
select_values = Select(sortby_dropdown)
#select_values.select_by_value('https://demowebshop.tricentis.com/books?orderby=5')
#time.sleep(5)
all_values = select_values.options
for i in all_values:
    print(i.text)

driver.quit()