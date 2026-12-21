import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from selenium import webdriver
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

def test_valid_login():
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

        dashboard_page = DashboardPage(driver)
        dashboard_text= dashboard_page.get_dashboard_heading_text()
        assert dashboard_text == "Dashboard", (
            f"Expected heading 'Dashboard', but found '{dashboard_text}'"
        )

    finally:
        #done 
        driver.quit()