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

class Login:
	def __init__(self,driver):
		self.driver=driver
		self.wait=WebDriverWait(self.driver,10)
		self.username="//input[contains(@name,'usern')]"
		self.password="//input[contains(@name,'passw')]"
		self.submit="//button[contains(@type,'su')]"
	def get_user(self,username):
		t=self.wait.until(ec.presence_of_element_located((By.XPATH,self.username)))
		t.send_keys(username)
			
	def get_password(self,password):
		t=self.wait.until(ec.presence_of_element_located((By.XPATH,self.password)))
		t.send_keys(password)
	def submi(self):
		s=self.wait.until(ec.element_to_be_clickable((By.XPATH,self.submit)))
		s.click()