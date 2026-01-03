from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
import pytest
from base.Base import Base
from pages.pages import Login
import time
class Test_class(Base):
    def test_execute_step(self):
        self.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        t=Login(self.driver)
        time.sleep(3)
        t.get_user("Admin")
        t.get_password("admin123")
        t.submi()
	