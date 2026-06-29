import time

import allure
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

from utility.Testbase import TestBase


class TestSampleFramework(TestBase):
    @allure.severity(allure.severity_level.BLOCKER)
    def test_login(self):
        email = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        password = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")

        email.send_keys("Admin")
        password.send_keys("admin123")

        login_button = self.driver.find_element(By.XPATH, "//button[normalize-space()='Login']")
        login_button.click()


    def verify_dashboard(self):

        homepage_title = self.driver.find_element(By.XPATH, "//div[@class='oxd-topbar-header-title']")
        assert homepage_title.is_displayed() , 'no right page title'
