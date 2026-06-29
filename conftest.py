import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from urllib3 import request


@pytest.fixture(scope="class")
def set_up(request):
    driver = webdriver.Chrome()
    driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
    driver.implicitly_wait(15)
    request.cls.driver = driver
    yield
    driver.quit()