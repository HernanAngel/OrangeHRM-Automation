import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from selenium import webdriver
from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#set up chrome driver
driver = webdriver.Chrome()
try:  
    driver.get("https://opensource-demo.orangehrmlive.com/")
    driver.maximize_window()  
    wait = WebDriverWait(driver, 10)

    #Page Object 
    login_page = LoginPage(driver)
    login_page.enter_username("Admin")
    login_page.enter_password("admin123")
    login_page.click_login() 

    dashboard_locator = (
            By.CSS_SELECTOR, "h6.oxd-topbar-header-breadcrumb-module"
        )
    
    #wait for the dashoard heading and validate successful login
    dashboard_heading = wait.until(EC.visibility_of_element_located(dashboard_locator))
    assert dashboard_heading.text == "Dashboard", (
        f"Expected heading 'Dashboard', but found '{dashboard_heading.text}'"
    )
finally:
    #done 
    driver.quit()