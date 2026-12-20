import selenium.webdriver.support.expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By

class DashboardPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.dashboard_heading = (By.CSS_SELECTOR, "h6.oxd-topbar-header-breadcrumb-module")

    def get_dashboard_heading_text(self):
        heading_element = self.wait.until(EC.visibility_of_element_located(self.dashboard_heading))
        return heading_element.text