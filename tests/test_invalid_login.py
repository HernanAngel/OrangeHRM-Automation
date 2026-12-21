import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from selenium import webdriver
from pages.login_page import LoginPage

def test_invalid_login():
    #set up chrome driver
    driver = webdriver.Chrome()
    try:
        driver.get("https://opensource-demo.orangehrmlive.com/")
        driver.maximize_window() 
        
        #Page Object 
        login_page = LoginPage(driver)
        login_page.enter_username("Admin")
        login_page.enter_password("wrongpassword")
        login_page.click_login()     

        error_message = login_page.get_error_message()
        assert error_message == "Invalid credentials", (
            f"Expected error message 'Invalid credentials', but found '{error_message}'"
        )
    finally:
        driver.quit()