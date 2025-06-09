import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.chrome.service import Service 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
import time 

#set up chrome driver
service = Service("chromedriver.exe") 
driver = webdriver.Chrome(service=service)

#Open site
driver.get("http://opensource-demo.orangehrmlive.com/")
driver.maximize_window()

wait = WebDriverWait(driver, 10)
username_input = wait.until(EC.visibility_of_element_located((By.NAME, "username")))


#Page Object 
login_page = LoginPage(driver)
login_page.enter_username("Admin")
login_page.enter_password("admin123")
login_page.click_login() 

#wait and check title (basic validation)
time.sleep(3)
assert "OrangeHRM" in driver.title

#done 
driver.quit()