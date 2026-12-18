import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from selenium import webdriver
from pages.login_page import LoginPage
import time 

#set up chrome driver
driver = webdriver.Chrome()
try:  
    driver.get("https://opensource-demo.orangehrmlive.com/")
    driver.maximize_window()  

    #Page Object 
    login_page = LoginPage(driver)
    login_page.enter_username("Admin")
    login_page.enter_password("admin123")
    login_page.click_login() 

    #wait and check title (basic validation)
    time.sleep(3)
    assert "OrangeHRM" in driver.title
finally:
    #done 
    driver.quit()