from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.username_field = (By.NAME, "username")
        self.password_field = (By.NAME, "password")
        self.login_button = (By.TAG_NAME, "button")
        self.error_message_locator = (By.CSS_SELECTOR, "p.oxd-alert-content-text")
        

    def enter_username(self, username):
        username_element = self.wait.until(EC.visibility_of_element_located(self.username_field))
        username_element.send_keys(username)

    def enter_password(self, password):
        password_element = self.wait.until(EC.visibility_of_element_located(self.password_field))
        password_element.send_keys(password)

    def click_login(self):
        login_button_element = self.wait.until(EC.element_to_be_clickable(self.login_button))
        login_button_element.click()

    def get_error_message(self):
        error_message_element = self.wait.until(EC.visibility_of_element_located(self.error_message_locator))
        return error_message_element.text
