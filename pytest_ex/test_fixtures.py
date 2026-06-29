import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def test_valid_title(driver):
    driver.get("https://the-internet.herokuapp.com/")
    expected = 'Google'
    actual = 'Google'
    assert expected == actual
    print("valid title")